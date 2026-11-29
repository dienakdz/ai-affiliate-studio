# Verified studio capabilities

Audit date 2026-11-29. The Jack Lane Essence pilot exercises part of the production workflow. The target is a short request that the agent carries through a reviewed delivery, including model-generated footage when the brief needs it.

| Stage | Evidence on this workstation |
| --- | --- |
| Product research and stills | The pilot contains an evidence ledger for the exact variant and versioned keyframes made with Codex ImageGen from synthetic inputs. Some sleeve stripes in the styling illustrations remain approximate. |
| Vietnamese narration | The pilot has recorded speech and six timed subtitle cues. An existing ZeroTTS ONNX snapshot produced a separate offline Vietnamese CPU fixture through `studio.py narrate`. |
| Local composition and edit | `agent-rendered.mp4` and `animatic.mp4` both probe and fully decode at 15 seconds, 720×1280, 24 fps, H.264/AAC. The agent-rendered cut has an SRT and uses programmatic layer animation. An isolated rerender confirmed this path using the prepared pilot assets. Both files serve as internal evidence. |
| Model-generated footage | S01, S02 and S03 are missing. The current Codex session exposes ImageGen for stills and has no directly callable video generator. In the historical Flow check the browser reached the account and displayed credits, then UI control stopped before upload or generation. The ComfyUI test only inspected a graph. [Execution candidates](VIDEO_EXECUTION.md) |
| Final quality and delivery | The local cut still has `pending_visual_audio_review`. Its baseline animatic has technical and frame checks. The pilot has draft Vietnamese post copy in `workspace/`. An approved final export with its delivery copy in `output/` is still pending. |
| Portability | A fresh Codex context listed the updated project rule and all six project skills. Antigravity documents discovery of `AGENTS.md` and `.agents/skills/` and is installed here. Fresh Antigravity discovery and job execution on this machine still need a test. [Antigravity discovery](https://antigravity.google/docs/customization-discovery/) |

## Gaps to close

1. **Finish the local proof.** Run a straightforward product request from a fresh session through the asset, render, visual and listening checks. Save the approved MP4, SRT and Vietnamese delivery copy. The prepared-pilot rerender proves the renderer stage.
2. **Prove agent-operated footage.** Verify an authorized route that can submit a short image-to-video job and bring back a playable original MP4. The first pilot diagnostic is Jack Lane S02 using `frames/s02-v3.png`. Check garment fidelity and usable duration, then use reviewed clips for the full pilot cut and delivery. The prior Flow transfer permission applies to that destination and those synthetic inputs. Other destinations need their own transfer check.
3. **Prove cross-agent resume.** In a fresh Antigravity session, confirm rule and skill discovery and execute an authorized checkpoint from the same job directory. Verify paths, status and output from disk.
4. **Before publishing or measuring affiliate results**, check current [Shopee policy and asset rights](../research/SHOPEE_COMPLIANCE.md) for the specific cut and account. Until then, record throughput and quality using internal runs.

## Existing local runtime

The machine already has Python, OpenCV, NumPy and Pillow. The FFmpeg/ffprobe pair is available under `~/.codex/skills/video-shotcraft/template/node_modules/@remotion/compositor-win32-x64-msvc/`. Supply its location with `--ffmpeg` and `--ffprobe` when the tools are outside PATH. The local compositor draws Vietnamese captions with its own overlays. The cached ZeroTTS snapshot is under `~/.cache/huggingface/hub/models--zeroweight-ai--ZeroTTS/snapshots/18d6681518a4becaed3c125ceb3c7db59905fe86/`. Use the [local commands](../.agents/skills/affiliate-video-creator/references/state.md).
