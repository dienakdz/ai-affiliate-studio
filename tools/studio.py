"""Inspect, narrate and assemble a local affiliate video job."""

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / ".agents/skills/affiliate-video-creator/references/state.template.json"
WIDTH, HEIGHT, FPS = 720, 1280, 24
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")
PRODUCTION_MODES = ("agent_rendered", "generative")


def load_state(path):
    state = json.loads(path.read_text(encoding="utf-8-sig"))
    if state["schema_version"] != 1 or not ID.fullmatch(state["job_id"]):
        raise ValueError("Expected schema version 1 and a lowercase job ID.")
    return state


def mode_for(state):
    mode = state.get("production_mode")
    if mode is not None and mode not in PRODUCTION_MODES:
        raise ValueError("Use agent_rendered or generative for production_mode.")
    return mode or "generative"


def init_job(job_id, url, production_mode=None):
    if not ID.fullmatch(job_id):
        raise ValueError("Use a lowercase job ID with letters, digits and hyphens.")
    workspace = ROOT / "workspace"
    job = workspace / job_id
    if job.resolve() != job:
        raise ValueError("The job must be a local directory inside workspace.")
    job.mkdir(parents=True, exist_ok=True)
    path = job / "state.json"
    state = load_state(TEMPLATE)
    state["job_id"] = job_id
    state["production_mode"] = production_mode
    state["requires_ai_motion"] = production_mode != "agent_rendered"
    if url:
        state["inputs"]["url"] = url
        state["product"]["url"] = url
    with path.open("x", encoding="utf-8") as handle:
        json.dump(state, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(path)


def check_timeline(state):
    scenes = state["scenes"]
    ids = [scene["id"] for scene in scenes]
    if not ids or len(set(ids)) != len(ids) or any(not ID.fullmatch(i) for i in ids):
        raise ValueError("Provide one or more scenes with unique scene IDs.")
    for scene in scenes:
        seconds = scene["seconds"]
        trim = scene.get("trim_in", 0)
        if not math.isfinite(seconds) or seconds <= 0 or not math.isclose(seconds * FPS, round(seconds * FPS)):
            raise ValueError(f"{scene['id']}: duration must be a positive multiple of 1/{FPS}s.")
        if not math.isfinite(trim) or trim < 0:
            raise ValueError(f"{scene['id']}: trim_in must be zero or positive.")


def asset(path, relative):
    job = path.parent.resolve()
    relative = Path(relative)
    resolved = (job / relative).resolve()
    if relative.anchor or resolved == job or not resolved.is_relative_to(job):
        raise ValueError(f"Asset path must stay inside the job: {relative}")
    return resolved


def save_state(path, state):
    # Use a unique temporary name so an aborted write leaves a readable state.
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        json.dump(state, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def status(path, state):
    intent = state.get("intent", "internal_prototype")
    mode = mode_for(state)
    print(f"Job: {state['job_id']} ({intent}, {state.get('mode') or 'creative mode pending'}, "
          f"{state.get('production_mode') or 'legacy clip workflow'})")
    for stage, result in state.get("stages", {}).items():
        print(f"{stage}: {result}")
    for scene in state["scenes"]:
        if mode == "agent_rendered":
            layers = scene.get("layout", {}).get("layers", [])
            missing = sum(not asset(path, layer["path"]).is_file() for layer in layers if layer["type"] == "image")
            print(f"{scene['id']}: {len(layers)} composition layers, {missing} missing images")
            continue
        image = bool(scene.get("keyframe")) and asset(path, scene["keyframe"]).is_file()
        image_status = "present" if image else "missing"
        if scene.get("motion_input") == "text_to_video" and not scene.get("keyframe"):
            image_status = "optional"
        clip_path = asset(path, scene["clip"])
        clip = clip_path.is_file()
        kind = (scene.get("motion_source") or {}).get("kind", "unverified")
        recorded = scene.get("motion_review") or {}
        review = recorded.get("status", "pending")
        if clip and review == "accepted" and recorded.get("sha256") != sha256(clip_path):
            review = "stale"
        print(f"{scene['id']}: keyframe={image_status}  "
              f"clip={kind if clip else 'missing'}  review={review}")
    print("Narration:", "present" if asset(path, state["audio"]["path"]).is_file() else "missing")
    for label, export in state.get("exports", {}).items():
        export_path = (ROOT / export["path"]).resolve()
        present = export_path.is_relative_to(ROOT / "output") and export_path.is_file()
        review = export.get("review", "pending")
        if isinstance(review, dict):
            review = review.get("status", "pending")
        if present and export.get("sha256") and export["sha256"] != sha256(export_path):
            review = "stale"
        print(f"{label}: {export['path']} ({'present' if present else 'missing'}, {review})")
    for blocker in state.get("blockers", []):
        print("Blocker:", blocker)
    if state.get("next_action"):
        print("Next:", state["next_action"])
    for action in state.get("manual_actions", []):
        if action["status"] == "pending":
            print("Pending:", action["action"])


def handoff(path, state):
    if mode_for(state) == "agent_rendered":
        print("This job renders its layouts locally. No video generation handoff is needed.")
        return
    check_timeline(state)
    blocks = [f"# Motion handoff for {state['job_id']}"]
    provider = (state.get("motion_handoff") or {}).get("provider")
    holds = []
    for scene in state["scenes"]:
        clip = asset(path, scene["clip"])
        if clip.is_file():
            continue
        motion_input = scene.get("motion_input", "image_to_video")
        if motion_input not in {"image_to_video", "text_to_video"}:
            raise ValueError(f"{scene['id']}: use image_to_video or text_to_video for motion_input.")
        if not scene.get("motion_prompt"):
            holds.append(f"- {scene['id']} needs a motion prompt.")
            continue
        if motion_input == "image_to_video":
            keyframe = asset(path, scene["keyframe"]) if scene.get("keyframe") else None
            if keyframe is None or not keyframe.is_file():
                holds.append(f"- {scene['id']} needs a start frame.")
                continue
            if "keyframe_review" in scene and (scene["keyframe_review"] or {}).get("status") != "accepted":
                holds.append(f"- {scene['id']} needs an accepted start frame.")
                continue
            source = f"- Start frame `{keyframe.relative_to(path.parent).as_posix()}`"
        else:
            source = "- Text-to-video from the scene prompt"
        minimum = scene["seconds"] + scene.get("trim_in", 0)
        duration = scene.get("generation_seconds")
        if duration is not None and (not math.isfinite(duration) or duration < minimum):
            raise ValueError(f"{scene['id']}: generation duration cannot cover the edit.")
        duration = f"{duration:g} s requested, at least {minimum:g} s usable" if duration else f"at least {minimum:g} s usable"
        blocks.append(
            f"## {scene['id']} — {scene['title']}\n\n"
            f"{source}\n"
            f"- Output `{clip.relative_to(path.parent).as_posix()}` · 9:16 · {duration}\n\n"
            f"```text\n{scene['motion_prompt']}\n```"
        )
    if len(blocks) == 1 and not holds:
        blocks.append("All expected clip files are present. Review each take and record its source before rendering.")
    else:
        blocks.insert(1, "Resolve paths from the directory containing this job's state file. "
                      "Use one output per shot and retain provider markings. Report the model and take for each clip.")
        if provider:
            blocks.insert(2, f"Selected route: {provider}. Confirm its model and quota before submitting.")
    if holds:
        blocks.append("## Held shots\n\n" + "\n".join(holds))
    print("\n\n".join(blocks))


def narrate(path, state, model_dir, voice):
    check_timeline(state)
    import numpy as np
    from zerotts import ZeroTTS

    if not (model_dir / "config.json").is_file():
        raise ValueError("Point --model-dir to an existing local ZeroTTS snapshot.")
    model = ZeroTTS.from_pretrained(model_dir, local_files_only=True, warmup=False)
    rate = model.sample_rate
    total = sum(scene["seconds"] for scene in state["scenes"])
    audio = np.zeros(round(total * rate), dtype=np.float32)
    offset = 0
    cues = {}
    for scene in state["scenes"]:
        phrases = scene["captions"]
        if not phrases or " ".join(phrases) != scene["line"]:
            raise ValueError(f"{scene['id']}: caption phrases must reproduce the spoken line.")
        position = round(rate * 0.18)
        limit = round(scene["seconds"] * rate)
        scene_cues = []
        for phrase in phrases:
            speech = model.synthesize(phrase, voice=voice, max_frames=100).reshape(-1)
            end = position + len(speech)
            if not len(speech) or not np.isfinite(speech).all() or np.max(np.abs(speech)) < 0.005:
                raise ValueError(f"{scene['id']}: silent or invalid narration.")
            if end > limit:
                raise ValueError(f"{scene['id']}: narration exceeds its shot. Shorten the line or extend the shot.")
            audio[offset + position:offset + end] = speech
            scene_cues.append({"text": phrase, "start": position / rate, "end": end / rate})
            position = end + round(rate * 0.12)
        cues[scene["id"]] = scene_cues
        print(f"{scene['id']}: last caption ends at {scene_cues[-1]['end']:.2f}s", flush=True)
        offset += limit
    output = asset(path, state["audio"]["path"])
    if output.suffix.lower() != ".wav":
        raise ValueError("Generated narration requires a .wav path.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as scratch:
        temporary = Path(scratch) / "narration.wav"
        model.save_audio(audio, str(temporary))
        temporary.replace(output)
    state["audio"].update(
        cues=cues,
        shot_seconds={scene["id"]: scene["seconds"] for scene in state["scenes"]},
        shot_order=[scene["id"] for scene in state["scenes"]],
        source={"tool": "ZeroTTS", "voice": voice, "snapshot": model_dir.name},
    )
    state["stages"]["narration"] = "complete"
    save_state(path, state)
    print(output)


def run(command):
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(f"{Path(command[0]).name}: {result.stderr.strip() or 'command failed'}")
    return result.stdout


def timecode(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60_000)
    hours, minutes = divmod(minutes, 60)
    sec, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{sec:02},{ms:03}"


def write_srt(path, scene_cues):
    lines = []
    offset = 0
    for scene, cues in scene_cues:
        for cue in cues:
            start = timecode(offset + cue["start"])
            end = timecode(offset + cue["end"])
            lines.append(f"{len(lines) + 1}\n{start} --> {end}\n{cue['text']}\n")
        offset += scene["seconds"]
    path.write_text("\n".join(lines), encoding="utf-8")


def check_cues(state):
    recorded = state["audio"].get("shot_seconds")
    current = {scene["id"]: scene["seconds"] for scene in state["scenes"]}
    recorded_order = state["audio"].get("shot_order")
    if (recorded is not None and recorded != current) or (
        recorded_order is not None and recorded_order != list(current)
    ):
        raise ValueError("Shot timing changed after narration was written. Regenerate the narration.")
    scene_cues = []
    for scene in state["scenes"]:
        cues = state["audio"].get("cues", {}).get(scene["id"])
        if not cues or [cue["text"] for cue in cues] != scene["captions"]:
            raise ValueError(f"{scene['id']}: missing or outdated narration cues.")
        previous = 0
        for cue in cues:
            if not previous <= cue["start"] < cue["end"] <= scene["seconds"]:
                raise ValueError(f"{scene['id']}: cues must be ordered and fit within the shot.")
            previous = cue["end"]
        scene_cues.append((scene, cues))
    return scene_cues


def clip_inputs(path, scenes):
    inputs = []
    kinds = set()
    for scene in scenes:
        source = scene.get("motion_source") or {}
        kind = source.get("kind")
        if kind not in {"ai_video", "live_video"} or not source.get("tool"):
            raise ValueError(f"{scene['id']}: verified scene provenance is missing. Check the handoff.")
        kinds.add(kind)
        candidate = asset(path, scene["clip"])
        if not candidate.is_file():
            raise ValueError(f"Missing asset: {candidate}")
        if "motion_review" in scene:
            review = scene["motion_review"] or {}
            if review.get("status") != "accepted" or review.get("sha256") != sha256(candidate):
                raise ValueError(f"{scene['id']}: review the current clip before rendering.")
        inputs.append(candidate)
    return inputs, kinds


def render(path, state, args):
    from video_frames import caption_font, render_frames

    check_timeline(state)
    scene_cues = check_cues(state)
    scenes = state["scenes"]
    narration = asset(path, state["audio"]["path"])
    if not narration.is_file() or not state["audio"].get("source"):
        raise ValueError("Provide narration and record its source before rendering.")

    mode = "animatic" if args.animatic else mode_for(state)
    if mode == "agent_rendered":
        from agent_composition import prepare_compositions

        inputs, image_sources = prepare_compositions(
            scenes, (WIDTH, HEIGHT), caption_font(args.font), lambda name: asset(path, name)
        )
        label = "agent-rendered"
        disclosure = "ẢNH AI · DỰNG TỪ ẢNH" if "ai_image" in image_sources else "DỰNG TỪ ẢNH"
        if state.get("intent") == "internal_prototype" and state.get("hide_composition_label") is True:
            disclosure = None
        kinds = {"programmatic_animation"}
    elif mode == "animatic":
        inputs = [asset(path, scene["keyframe"]) for scene in scenes]
        label, disclosure, kinds = "animatic", "BẢN NHÁP · ẢNH TĨNH", {"static_preview"}
    else:
        inputs, kinds = clip_inputs(path, scenes)
        needs_ai = state.get("production_mode") == "generative" or state.get("requires_ai_motion", True)
        if needs_ai and "ai_video" not in kinds:
            raise ValueError("The generative workflow requires at least one actual AI-generated motion scene.")
        label = "affiliate-video"
        disclosure = "HÌNH ẢNH MINH HỌA BẰNG AI" if "ai_video" in kinds else None

    bed = state["audio"].get("sound_bed")
    audio_input = ["-i", str(narration)]
    audio_mix = ["-map", "1:a:0", "-af", "loudnorm=I=-16:LRA=7:TP=-1.5,apad"]
    if bed:
        bed_path = asset(path, bed["path"])
        gain = bed.get("gain_db", -20)
        if not bed_path.is_file() or not bed.get("source") or not math.isfinite(gain) or gain > 0:
            raise ValueError("Provide a documented sound bed with a finite, nonpositive gain in dB.")
        audio_input += ["-i", str(bed_path)]
        audio_mix = [
            "-filter_complex",
            f"[1:a]loudnorm=I=-16:LRA=7:TP=-1.5,aresample=48000,apad[vo];"
            f"[2:a]volume={gain}dB[bed];"
            "[vo][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:LRA=7:TP=-1.5[mix]",
            "-map", "[mix]",
        ]
    duration = sum(scene["seconds"] for scene, _ in scene_cues)
    out = ROOT / "output" / state["job_id"]
    out.mkdir(parents=True, exist_ok=True)
    result = out / (label + ".mp4")
    captions = out / (label + ".srt")
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        intermediate = Path(scratch) / "frames.mp4"
        encoded = Path(scratch) / "encoded.mp4"
        srt = Path(scratch) / "captions.srt"
        render_frames(intermediate, scene_cues, inputs, args.font, disclosure, mode, (WIDTH, HEIGHT), FPS)
        run([
            args.ffmpeg, "-v", "error", "-nostdin", "-i", str(intermediate), *audio_input,
            "-map", "0:v:0", *audio_mix, "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-preset", "fast", "-crf", "18", "-threads", "4",
            "-c:a", "aac", "-ar", "48000",
            "-t", str(duration), "-movflags", "+faststart", str(encoded),
        ])
        probe = verify_file(encoded, args.ffmpeg, args.ffprobe, duration)
        write_srt(srt, scene_cues)
        encoded.replace(result)
        srt.replace(captions)
    state.setdefault("exports", {})[label] = {
        "path": result.relative_to(ROOT).as_posix(),
        "captions": captions.relative_to(ROOT).as_posix(),
        "duration_seconds": probe,
        "sha256": sha256(result),
        "motion_kinds": sorted(kinds),
        "review": "pending_visual_audio_review",
    }
    if not args.animatic:
        state["stages"]["edit"] = "rendered"
        if mode == "agent_rendered":
            state["stages"]["motion"] = "programmatic_rendered"
        state["stages"]["review"] = "pending"
        if "delivery" in state["stages"]:
            state["stages"]["delivery"] = "pending"
        state["next_action"] = "Watch the current export and record the final video and audio review."
    save_state(path, state)
    print(result)


def sha256(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def verify_file(path, ffmpeg, ffprobe, duration):
    data = json.loads(run([ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
    streams = {stream["codec_type"]: stream for stream in data["streams"]}
    video, audio = streams.get("video", {}), streams.get("audio", {})
    actual = float(data["format"]["duration"])
    if (video.get("width"), video.get("height"), video.get("codec_name"), audio.get("codec_name")) != (
        WIDTH, HEIGHT, "h264", "aac"
    ) or abs(actual - duration) > 0.10:
        raise ValueError(f"Export did not match the requested profile. Duration: {actual:.3f}s.")
    run([ffmpeg, "-v", "error", "-xerror", "-i", str(path), "-c:v", "rawvideo", "-c:a", "pcm_s16le",
         "-f", "null", "-"])
    return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init")
    init.add_argument("job_id")
    init.add_argument("--url")
    init.add_argument("--production-mode", choices=PRODUCTION_MODES)
    commands.add_parser("status").add_argument("state", type=Path)
    commands.add_parser("handoff").add_argument("state", type=Path)
    voice = commands.add_parser("narrate")
    voice.add_argument("state", type=Path)
    voice.add_argument("--model-dir", required=True, type=Path)
    voice.add_argument("--voice", default="maichi")
    edit = commands.add_parser("render")
    edit.add_argument("state", type=Path)
    edit.add_argument("--animatic", action="store_true")
    edit.add_argument("--ffmpeg", default=os.environ.get("AFFILIATE_FFMPEG", "ffmpeg"))
    edit.add_argument("--ffprobe", default=os.environ.get("AFFILIATE_FFPROBE", "ffprobe"))
    edit.add_argument("--font", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "init":
            init_job(args.job_id, args.url, args.production_mode)
            return
        path = args.state.resolve()
        state = load_state(path)
        if args.command == "status":
            status(path, state)
        elif args.command == "narrate":
            narrate(path, state, args.model_dir, args.voice)
        elif args.command == "handoff":
            handoff(path, state)
        else:
            render(path, state, args)
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    main()
