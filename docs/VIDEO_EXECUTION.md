# Video execution options

Use the [production workflow](../workflows/product-to-video.md) to decide what motion the brief needs. The [capability snapshot](PROTOTYPE_CAPABILITIES.md) records the proof on this workstation. The [upstream skills and licenses](INTEGRATION.md) document adopted creative, scripting and review methods.

## Runtimes and access

| Route | Verified level and conditions |
| --- | --- |
| **Studio compositor and FFmpeg** | Local composition verified on the 15-second pilot. Python renders layer motion and captions from approved stills. FFmpeg encodes and validates the MP4. Codex ImageGen can supply stills when available. [Local layout contract](../.agents/skills/affiliate-video-creator/references/agent-render.md) |
| **Remotion or HyperFrames** | An installed Remotion CLI passed a 12-frame test. HyperFrames' frame-seekable timeline guidance informed the composition skill and its runtime was inspected in source. Use a richer runtime when the brief needs the additional control. [Remotion skills](https://github.com/remotion-dev/skills/tree/a3f4098a2afd0e13f6a6f8c8760e275f75457ea9/skills) · [Remotion license](https://www.remotion.dev/docs/license) · [HyperFrames source](https://github.com/heygen-com/hyperframes/tree/bbd229f02ec1967b8b65d1d672815a08602cdfb5) |
| **Existing Google subscription** | Gemini Apps and Google Flow document video generation. Check the active account's input controls, aspect ratio, length, quota and download. The historical Flow check reached account access only. Gemini Apps submission and MP4 export remain unverified here. The paid Veo Developer API has separate access and billing. [Gemini Apps](https://support.google.com/gemini/answer/16126339?hl=en) · [Flow](https://support.google.com/flow/answer/16353334?hl=en) · [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| **ComfyUI with open-weight models** | This computer has Intel integrated graphics and no detected CUDA GPU. A pinned LTX graph inventory passed. Model inference and export remain unverified. Official Wan workflows are candidates on a compatible, approved target. Confirm the actual graph, hardware, weights, required nodes and model terms. [Wan 2.2 workflow](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [Wan upstream](https://github.com/Wan-Video/Wan2.2) |

## Upstream patterns retained

- **Open Higgsfield Skills** contributes graph preflight, a single diagnostic take, continuity and shot-level quality checks. Its MIT workflow code and each model's weights have separate terms. [Pinned sources](https://github.com/mojomast/open-higgsfield-skills/tree/5a1a2d492540d349a2d84d413e4b71f88aa94519/skills)
- **OpenMontage** informed separating shot generation from editing and identifying the exact graph output to import. This was a source review. [Pinned router](https://github.com/OpenMontageInc/OpenMontage/blob/2e003e65fa99a0f329478a2c1cdcf26bc481933a/tools/video/comfyui_video.py)
- **video-agent / OpenVideo** supplies ComfyUI graphs for H3. Its pinned graph was inspected, and its documented NVIDIA runtime remains a research option for a compatible machine. [Pinned CLI and skill](https://github.com/agent-next/video-agent/tree/d8bb6386932eb88c6698c23376431d8d40054735)

The [execution procedure](../.agents/skills/affiliate-video-creator/references/media-execution.md) covers route selection, a diagnostic clip and recovery. The editor consumes approved files, trims and provenance from disk so a job can use another eligible generator for unfinished shots.
