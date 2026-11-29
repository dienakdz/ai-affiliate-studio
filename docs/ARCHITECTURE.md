# Proposed Proof-of-Concept Architecture

**Recommendation.** Use one private folder per job and an operator-driven workflow. The workflow starts with evidence for the exact product and ends with a reviewed export package. Each stage accepts portable files so that generation, render and review tools can change independently. This is a proposed design and has no running service.

```mermaid
flowchart LR
    A[Authorized evidence and source media] --> B[Confirm SKU, rights and claims]
    B --> C[Approve Vietnamese script and shot list]
    C --> D[Capture real footage]
    C --> E[Optional approved AI shot]
    D --> F[Assemble edit and captions]
    E --> F
    F --> G[Local media checks and human QA]
    G -->|Revise shot or claim| C
    G -->|Internal pass| H[Export, evidence and disclosure handoff]
    H -->|After explicit approval| I[Operator uploads and labels in Shopee]
```

## File contracts

File names and fields are proposals. Use Markdown and CSV for the manual run. Move frequently validated fields to JSON only if a wrapper is earned.

| Record | Minimum fields |
| --- | --- |
| Product evidence | Product and variant ID, product URL as identifier if supplied, SKU attributes, evidence ID, source owner/location, observation date, verbatim specification or description as allowed, and permitted scope. For conflicts, record both sources and the resolution. |
| Claim ledger | Claim ID, exact statement or visual assertion, variant, evidence IDs, evidence type, status (`proposed`, `verified`, `rejected`), reviewer and timestamp. Review themes are tagged as themes with sampling notes and stay outside the verified specification field. |
| Media and consent | Asset ID and local relative path, source, asset role, permitted uses and expiry, original or derived status, parent asset IDs, AI tool/version and processing scope if any, relevant approval reference and retention or deletion date. Keep sensitive consent details in a private record. |
| Script and shot list | Version, timed beats, shot IDs and in/out durations, spoken and on-screen copy, claim IDs, planned footage versus generated insert, aspect and framing, audio and label cues, acceptance checks for each shot. |
| Attempt and QA log | Input revision, tool/model/version, settings and seed when exposed, provider job ID if used, timing, review rejection reason, authorized versus actual charge, score, gate status, reviewer and output file hash. |
| Handoff | Final MP4, editable SRT or equivalent caption file, brief or cover description, actual SKU and tag task, AI disclosure instructions, current release-check record and rights references. When QA fails, retain a versioned internal draft and its defect notes. |

## Execution options

| Approach | Best use | Cost and constraint |
| --- | --- | --- |
| Operator with portable files and an available desktop editor | First control and hybrid cuts, evidence review, original photography, visual trim and final phone review. | Manual work is observable. A desktop timeline makes it easy to rearrange shots and fix caption positions. Shotcut is a source-reviewed option built with Qt and MLT and supports timeline exports and subtitles. [Source and manifest](https://github.com/mltframework/shotcut/tree/4bff50ebcf7830053934ecf4544253b45c7fd134) · [Editor features](https://shotcut.org/features/) |
| Local deterministic batch | Repeated trim/scale/concat, captions, narration, audio mix, probe and export. | FFmpeg and ffprobe are executable programs. The reviewed subtitle filter uses libass. Normalize input orientation, timebase, pixel format and audio. Pin the build and chosen font. Use the existing language runtime for orchestration if one is needed. [FFmpeg manual](https://ffmpeg.org/ffmpeg.html) · [Probe manual](https://ffmpeg.org/ffprobe.html) · [Subtitle filter source](https://github.com/FFmpeg/FFmpeg/blob/fd87ea0c4c26f2fa6d178c2c9654440a135019ac/libavfilter/vf_subtitles.c) |
| Reference analysis tools | Suggest shot boundaries or transcribe authorized local media for a human reviewer. | PySceneDetect's content detector scores inter-frame differences with OpenCV, which can miss fades and produce false positives under motion or flashes. Splitting can use FFmpeg or mkvmerge. Whisper timestamps and text require manual review. [PySceneDetect code and manifest](https://github.com/Breakthrough/PySceneDetect/tree/e4cbc3a6dfcb1c251231927981e898f293b44e78) · [Whisper transcription](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/transcribe.py) |
| Programmable composition | Larger templates, recurring overlays, browser previews, or reusable animated treatments. | HyperFrames adds HTML/CSS/JS with a Chrome-based render path and FFmpeg. Remotion adds React/Node and its renderer with separate license terms. Compare with the simpler export path on the same finished composition before adoption. [HyperFrames source and examples](https://github.com/heygen-com/hyperframes/tree/09f8f06277172107ca400c21bf4c5128fed81397) · [Remotion renderer reference](https://www.remotion.dev/docs/renderer) |
| Local visual-generation graph | Reusable GPU experiments for image conditioning or inpainting. | ComfyUI is an executable GPL-3.0 node engine with local API and optional paid nodes. The reviewed launcher can load extensions, so treat custom nodes as code. Test only if a compatible GPU and an approved graph materially improve the workflow. [Source and dependencies](https://github.com/Comfy-Org/ComfyUI/tree/026ed501e0acf92f3066cfe5075ca3b85629e31e) · [Local API examples](https://docs.comfy.org/development/comfyui-server/api-examples) |
| Later service orchestration | Asynchronous approved vendor calls, human approval queues or multi-job operations after the local run is repeatable. | A thin local runner is sufficient for early reproducibility. n8n adds a server, credential management, external workflows and license terms, including commercial limits on external workflow editing. Compare its auditability, recovery and hosting cost only when the manual evidence shows a need. [n8n source and license](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) · [License application examples](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) |

## Runtime behavior for a later wrapper

1. Keep immutable input revisions and store changed drafts under new output versions. A run uses the accepted revision of the evidence and manifest. Reuse output only if the input hashes, tool version and settings match.
2. Run file checks with explicit local input paths and an output directory. Preview audio, captions, dimensions and metadata. Use temporary complete files and atomic promotion so a partial export cannot advance to QA.
3. Record request intents and any returned provider job IDs before retrying a later approved API route. Poll or reconcile an uncertain job rather than resubmitting it blindly. Stop at the approved attempt and cost ceiling. Defaults favor returning to real footage on failed review.
4. Store media under ignored `workspace/` and `output/` paths, with research-only copies confined to the local job. Avoid secrets in files or logs. An explicit per-asset decision governs any permitted external upload. No direct Shopee publishing component is part of the proposed workflow.

**Assumption.** One operator can make the initial cuts. **Limitation.** Exact encode timing, file sizes, device behaviour, agent interoperability and reliability remain to be tested. The [roadmap](ROADMAP.md) defines when to move beyond manual operation.
