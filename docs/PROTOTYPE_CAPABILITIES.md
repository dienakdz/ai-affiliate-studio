# Workstation capability snapshot

Checked on 2026-11-29. Tool availability is specific to the active agent and account. Run only the route needed by the current job.

[Video execution choices](VIDEO_EXECUTION.md) records the later Mode A render, the local Remotion smoke test, the ComfyUI graph preflight and the optional Mode B routes.

| Capability | Verified here |
| --- | --- |
| Product evidence and reference images | Local inspection of the exact Jack Lane listing photos and existing assets. The built-in Codex ImageGen tool produced corrected, versioned pilot keyframes from synthetic inputs. No separate API key was used. |
| Motion generation | The Codex tool inventory exposed neither a native image-to-video tool nor a Flow connector. The signed-in Chrome session opened Flow and showed 50 Google Flow credits. Windows Computer Use then stopped because it could not confidently resolve the tab URL before submission. Account access and displayed credits were observed. Generation, model entitlement and downloads were not exercised. [Flow video guide](https://support.google.com/flow/answer/16353334?hl=en) · [Credit guide](https://support.google.com/flow/answer/16526234) |
| Vietnamese narration | Existing ZeroTTS and its cached ONNX model generated a short Vietnamese fixture offline on CPU through `studio.py narrate`. The pilot's existing 15-second WAV and caption timing remain in the job. |
| Local editing | Existing OpenCV, NumPy, Pillow and FFmpeg/ffprobe 7.1 assembled and fully decoded a motion-input fixture with Vietnamese captions, both with and without a sound bed. Provenance and stale-review rejection were tested. The fixture was generated locally for testing. It establishes renderer behavior. |
| Job portability | A fresh Python process outside the repo read the pilot manifest and generated the shot handoff. The local Codex `debug prompt-input` showed the project rules and all five repository skills. Antigravity documents the same repository layout and the app is installed. Actual skill discovery and job execution in a fresh Antigravity chat were not exercised. [Codex rules](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Antigravity discovery](https://antigravity.google/docs/customization-discovery/) |

The existing FFmpeg executables on this workstation are under `~/.codex/skills/video-shotcraft/template/node_modules/@remotion/compositor-win32-x64-msvc/`. The current build has no FFmpeg subtitle filter. The local compositor supplies Vietnamese caption overlays. An FFmpeg/ffprobe pair on PATH also works when it supplies the encode, decode and audio filters used by the renderer. The cached ZeroTTS snapshot is `~/.cache/huggingface/hub/models--zeroweight-ai--ZeroTTS/snapshots/18d6681518a4becaed3c125ceb3c7db59905fe86/`. See the [tool and state reference](../.agents/skills/affiliate-video-creator/references/state.md) for commands.
