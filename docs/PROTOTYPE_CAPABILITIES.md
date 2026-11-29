# Local runtime and pilot

Python, OpenCV, NumPy and Pillow are installed. FFmpeg and ffprobe are available under `~/.codex/skills/video-shotcraft/template/node_modules/@remotion/compositor-win32-x64-msvc/`. Pass their paths with `--ffmpeg` and `--ffprobe` when needed. The local compositor draws Vietnamese captions. Optional offline Vietnamese voice uses the cached ZeroTTS snapshot under `~/.cache/huggingface/hub/models--zeroweight-ai--ZeroTTS/snapshots/18d6681518a4becaed3c125ceb3c7db59905fe86/`. See the [local commands](../.agents/skills/affiliate-video-creator/references/state.md).

The active Jack Lane job renders from `workspace/jack-lane-essence/state.json`. Its review cut is `output/jack-lane-essence/agent-rendered.mp4`, 15 seconds at 720×1280 and 24 fps, with Vietnamese AAC narration and six subtitle cues. Rendering and full decode passed. The job records which review checks were performed and the garment details that remain illustrative.

Codex discovery of the shared rules and six skills was verified. A fresh Antigravity production run and local video-model inference remain untested. See [execution research](VIDEO_EXECUTION.md) for optional runtimes and previous experiments.
