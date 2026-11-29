# Agent-First Architecture

The active Codex or Antigravity session is the interface and orchestrator. It reads and writes one project state and selects a supported research, generation or rendering tool as needed. Either agent can run the project independently.

| Stage | Input and output | Execution |
| --- | --- | --- |
| Research | Product URL, description or images → exact variant, sources and supported claims | Agent web research, image inspection or supplied evidence |
| Creative | Evidence → one concept, Vietnamese lines, timed shots and prompts | Agent using the local skill and production playbook |
| Images | A shot prompt and available product reference → checked keyframe | Native or existing subscription surface |
| Motion | Keyframes and motion briefs → shot MP4s | Supported native tool when present or existing-subscription handoff |
| Edit | Accepted shot clips and Vietnamese audio → captioned MP4 and SRT | Local tools |
| Review | Final file and reference → timecoded defects and decision | Agent and operator playback as needed |

The job lives in `workspace/<job>/state.json` with relative asset paths. The [state contract](../../.agents/skills/affiliate-video-creator/references/state.md) specifies the storyboard and resume semantics. `output/<job>/` contains reviewed exports and explicitly identified previews. Both directories are ignored by Git. The [capability inventory](../../docs/PROTOTYPE_CAPABILITIES.md) records the actual current workstation paths and gaps.

A missing external shot stays a pending action in the state. On resumption, inspect the files and provenance already present, verify returned assets and continue from the first incomplete stage. The local editor handles real clips. A preview made from keyframes stays an animatic. Keep permission and publishing decisions separate from internal technical tests.
