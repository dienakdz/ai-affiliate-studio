# Job state and local commands

Copy [state.template.json](state.template.json) to `workspace/<job>/state.json` and replace the example details. A second agent should need only this file, the repository and the referenced media.

| Key | Contract |
| --- | --- |
| `product` | Name, URL or local input references, exact variant or uncertainty, source records, supported claims and omitted claims. Cite only supported claim IDs in scene copy. |
| `concept` | Hook, audience, one visual promise and treatment. |
| `scenes` | Ordered storyboard with unique IDs, durations, spoken line and caption phrases, still and motion prompts, relative keyframe and clip paths, optional trim start, and `motion_source` once a clip is accepted. If the caption covers a key detail, set `caption_bottom` as a fraction of frame height. |
| `motion_source` | Object with `kind` of `ai_video` or `live_video`, an actual tool or origin, and any provider markings or issues. A playable file alone does not establish provenance. |
| `audio` | Local narration path and optional speech cue intervals under `cues`, keyed by shot ID. Cue offsets are relative to the shot. Without recorded timings, review imported narration and set cues manually. |
| `stages`, `issues`, `manual_actions` | Current outcomes, findings, and the exact next action. Update these after observation. Keep timecodes and attempt counts when they explain a change. |
| `exports` | Technical results and content-review status. An animatic is for reviewing timing with stills. Render success does not finalize human review. |

Run from the repository root. The path is relative here for portability.

```powershell
python tools/studio.py status workspace/<job>/state.json
python tools/studio.py narrate workspace/<job>/state.json --model-dir <local-model-dir>
python tools/studio.py render workspace/<job>/state.json --ffmpeg <ffmpeg> --ffprobe <ffprobe>
```

Use `render --animatic` to test timing while waiting for motion clips. The default export requires actual footage paths with source records and at least one genuine AI video scene. Use `--font <font-file>` if the default Arial on Windows or DejaVu Sans on Linux is unavailable. FFmpeg and ffprobe can also be specified through `AFFILIATE_FFMPEG` and `AFFILIATE_FFPROBE` or found on PATH.

The narrator uses already available ZeroTTS weights at the supplied directory, with a preset voice. Run it again after changing the storyboard timing or order. Alternatively, import an approved voice WAV, replace `audio.source` and `audio.cues`, and remove `audio.shot_seconds` and `audio.shot_order`. The renderer uses OpenCV and Pillow for frame layout and burned-in Unicode captions and FFmpeg for final packaging. Providers stay outside the render tool.
