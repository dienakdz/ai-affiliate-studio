"""Inspect, narrate and assemble a local affiliate video job."""

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
WIDTH, HEIGHT, FPS = 720, 1280, 24
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")


def load_state(path):
    state = json.loads(path.read_text(encoding="utf-8-sig"))
    if state["schema_version"] != 1 or not ID.fullmatch(state["job_id"]):
        raise ValueError("Expected schema version 1 and a lowercase job ID.")
    scenes = state["scenes"]
    ids = [scene["id"] for scene in scenes]
    if len(ids) < 2 or len(set(ids)) != len(ids) or any(not ID.fullmatch(i) for i in ids):
        raise ValueError("Provide at least two scenes with unique scene IDs.")
    for scene in scenes:
        seconds = scene["seconds"]
        trim = scene.get("trim_in", 0)
        if not math.isfinite(seconds) or seconds <= 0 or not math.isclose(seconds * FPS, round(seconds * FPS)):
            raise ValueError(f"{scene['id']}: duration must be a positive multiple of 1/{FPS}s.")
        if not math.isfinite(trim) or trim < 0:
            raise ValueError(f"{scene['id']}: trim_in must be zero or positive.")
    if not 15 <= sum(scene["seconds"] for scene in scenes) <= 30:
        raise ValueError("Storyboard duration must be between 15 and 30 seconds.")
    return state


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
    for scene in state["scenes"]:
        image = asset(path, scene["keyframe"]).is_file()
        clip = asset(path, scene["clip"]).is_file()
        kind = (scene.get("motion_source") or {}).get("kind", "unverified")
        print(f"{scene['id']}: keyframe={'present' if image else 'missing'}  "
              f"clip={kind if clip else 'missing'}")
    print("Narration:", "present" if asset(path, state["audio"]["path"]).is_file() else "missing")
    for action in state.get("manual_actions", []):
        if action["status"] == "pending":
            print("Pending:", action["action"])


def narrate(path, state, model_dir, voice):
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


def render(path, state, args):
    from video_frames import render_frames

    scene_cues = check_cues(state)
    narration = asset(path, state["audio"]["path"])
    if not narration.is_file() or not state["audio"].get("source"):
        raise ValueError("Provide narration and record its source before rendering.")
    inputs = []
    kinds = set()
    for scene, _ in scene_cues:
        if args.animatic:
            candidate = asset(path, scene["keyframe"])
        else:
            source = scene.get("motion_source") or {}
            kind = source.get("kind")
            if kind not in {"ai_video", "live_video"} or not source.get("tool"):
                raise ValueError(f"{scene['id']}: verified scene provenance is missing. Check the handoff.")
            kinds.add(kind)
            candidate = asset(path, scene["clip"])
        if not candidate.is_file():
            raise ValueError(f"Missing asset: {candidate}")
        inputs.append(candidate)
    if not args.animatic and "ai_video" not in kinds:
        raise ValueError("The final prototype requires at least one actual AI-generated motion scene.")

    duration = sum(scene["seconds"] for scene, _ in scene_cues)
    out = ROOT / "output" / state["job_id"]
    out.mkdir(parents=True, exist_ok=True)
    label = "animatic" if args.animatic else "affiliate-video"
    result = out / (label + ".mp4")
    captions = out / (label + ".srt")
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        intermediate = Path(scratch) / "frames.mp4"
        encoded = Path(scratch) / "encoded.mp4"
        srt = Path(scratch) / "captions.srt"
        disclosure = "BẢN NHÁP · ẢNH TĨNH" if args.animatic else "HÌNH ẢNH MINH HỌA BẰNG AI"
        render_frames(intermediate, scene_cues, inputs, args.font, disclosure, args.animatic, (WIDTH, HEIGHT), FPS)
        run([
            args.ffmpeg, "-v", "error", "-nostdin", "-i", str(intermediate), "-i", str(narration),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-preset", "fast", "-crf", "18", "-threads", "4",
            "-af", "loudnorm=I=-16:LRA=7:TP=-1.5,apad", "-c:a", "aac", "-ar", "48000",
            "-t", str(duration), "-movflags", "+faststart", str(encoded),
        ])
        probe = verify_file(encoded, args.ffmpeg, args.ffprobe, duration)
        write_srt(srt, scene_cues)
        encoded.replace(result)
        srt.replace(captions)
    with result.open("rb") as handle:
        checksum = hashlib.file_digest(handle, "sha256").hexdigest()
    state.setdefault("exports", {})[label] = {
        "path": result.relative_to(ROOT).as_posix(),
        "captions": captions.relative_to(ROOT).as_posix(),
        "duration_seconds": probe,
        "sha256": checksum,
        "review": "pending_visual_audio_review",
    }
    if not args.animatic:
        state["stages"]["edit"] = "rendered"
        state["stages"]["review"] = "pending"
    save_state(path, state)
    print(result)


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
    commands.add_parser("status").add_argument("state", type=Path)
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
    path = args.state.resolve()
    try:
        state = load_state(path)
        if args.command == "status":
            status(path, state)
        elif args.command == "narrate":
            narrate(path, state, args.model_dir, args.voice)
        else:
            render(path, state, args)
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
