# State and local tools

One writer owns each job. Open the same workspace directory in Codex or Antigravity and inspect `workspace/<job>/state.json` plus the files it names. Start a new job with `init` only when no matching state exists. Schema version 1 accepts legacy jobs. Add fields at the next useful checkpoint and preserve existing keys and originals.

| Field | Record |
| --- | --- |
| `inputs`, `intent`, `mode` | Original URL, description and job-relative attachments, desired output and platform, consent and allowed destinations. Use `requires_ai_motion: false` only for an explicitly requested live-footage edit or a still-only deliverable. |
| `product` | Exact variant, source IDs and observations, evidence-linked claim IDs, unknowns and visual anchors. |
| `concept` | Buyer question, selected opening and alternatives, audience, treatment and CTA. Add the job-relative `script` and any reference notes when saved separately. |
| `scenes` | Ordered timed storyboard and media contract. Durations use 24 fps frame boundaries and `trim_in` counts seconds. Choose the simplest framing and action that deliver each beat. |
| `audio` | Job-relative narration `path`, documented `source`, exact `cues` keyed by scene ID, `shot_seconds` and `shot_order`. Cues are ordered and relative to each scene. `sound_bed` is optional, with its job-relative `path`, `source`, and `gain_db` (default −20). The bed is a finished timeline of cleared music, room tone or effects starting at zero. |
| `stages`, `issues`, `blockers`, `manual_actions`, `next_action` | Stage status and quality observations, active blocker and any pending human task. Use one specific next action. Mark accepted stages `complete` and leave unfinished work `pending`, `blocked` or `manual_handoff`. |
| `exports`, `delivery` | Repo-relative MP4/SRT paths and current file hash, a dated review with verdict and defect checks, delivery text and thumbnail paths. Set review and delivery complete only after watching the current export and delivering the requested files. |

Scene example (replace the illustrative fields with actual job values).

```json
{
  "id": "s01",
  "title": "Open on the buckle",
  "purpose": "Show what the viewer will learn",
  "seconds": 4.5,
  "trim_in": 0,
  "composition": "Medium overhead detail with buckle centered",
  "shot_type": "medium detail",
  "action": "Hand opens the buckle once",
  "camera": "Static overhead phone at table height",
  "lighting": "Soft window light from left",
  "environment": "Neutral table by a window",
  "invariants": ["Two black tabs", "Original rectangular shape"],
  "references": ["inputs/front.jpg"],
  "claim_ids": ["c01"],
  "line": "Nhìn cách mở khóa này nhé.",
  "captions": ["Nhìn cách mở khóa này nhé."],
  "image_prompt": "Describe the verified starting composition.",
  "keyframe": "frames/s01.png",
  "keyframe_source": null,
  "keyframe_review": null,
  "motion_prompt": "Describe one action, camera behavior and the locked details.",
  "generation_seconds": 6,
  "clip": "shots/s01.mp4",
  "motion_source": null,
  "motion_review": null
}
```

For new scenes record `keyframe_review.status: accepted` after comparing the still. For accepted motion, set `motion_source.kind` to `ai_video` or `live_video`, record tool, model or creator, input revision and take, and record `motion_review.status: accepted` and lowercase `motion_review.sha256`. Keep `motion_review` null or record a rejection until you have checked actual frames, motion and usable trim. The renderer validates review and current file hash when the field exists, including null. Legacy scenes without the field can render with their recorded provenance. Add the fields on review for resumed work. Ordinary stills, animatics and pans over stills belong outside the AI motion count.

## Commands

Run with Python 3.11+ from the repository root. `status` and `handoff` work with the standard library. Install optional dependencies only when authorized and unavailable. Use stdout or incorporate the handoff command output into a job-local file. The command only lists missing files. Clips already received go to scene review.

```powershell
python tools/studio.py init my-product --url 'https://example.com/product'
python tools/studio.py status workspace/my-product/state.json
python tools/studio.py handoff workspace/my-product/state.json
(Get-FileHash -Algorithm SHA256 -LiteralPath 'workspace/my-product/shots/s01.mp4').Hash.ToLowerInvariant()
python tools/studio.py render workspace/my-product/state.json
```

Use `--animatic` with a still storyboard for a separate labeled preview. Default video is 720×1280, 24 fps, H.264/AAC with embedded caption graphics and an SRT sidecar. Frame composition uses existing Pillow, NumPy and OpenCV. Use FFmpeg and ffprobe on PATH or set `AFFILIATE_FFMPEG` and `AFFILIATE_FFPROBE`, or pass `--ffmpeg` and `--ffprobe`. Use `--font` if needed for Vietnamese. The command decodes the final file before saving it and leaves the visual and audio review pending. Follow the [edit skill](../../affiliate-edit-review/SKILL.md) for final acceptance.

For optional local synthesis use the installed ZeroTTS package and an already cached model snapshot. `narrate` assembles the clip-sized voice cues from phrases and fails when voice exceeds its shot. Imported narration works with the same cue fields. If the line or timeline changes, align the cues and update the recording together.

```powershell
python tools/studio.py narrate workspace/my-product/state.json --model-dir '<existing-ZeroTTS-snapshot>' --voice maichi
```

If tooling or assets are missing, continue with the stage that can run and record the missing dependency. When moving between agents, share the same local working directory or an authorized file transfer. The previous chat is optional.
