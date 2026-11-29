# AI Affiliate Video Studio — Agent Instructions

## Mission

Turn a product URL, product images, or product information into a Vietnamese affiliate video using an agent. The core path is product research → concept → script and storyboard → AI images and video scenes → editing and review → vertical MP4. Existing footage can supplement a cut when supplied.

## Current Phase

Agent-first prototype for internal use. Codex is the primary agent. Antigravity can resume and run the same workflow independently. Start at [.agents/skills/affiliate-video-creator/SKILL.md](.agents/skills/affiliate-video-creator/SKILL.md). Store the job and next steps in `workspace/<job>/state.json`.

## Working Rules

- Use local files and supported tools in the current agent or existing subscriptions. Verify actual access, limits and file outputs. Treat separately billed APIs, significant installations and additional providers as approval decisions.
- Use the smallest working set of skills and local tools. Keep the prototype filesystem-based. Defer application frameworks, services, credentials, deployment and orchestration infrastructure until a measured requirement justifies them.
- Review third-party skill instructions and code before execution. Adapt useful creative methods under their licenses. Keep research findings in `research/`, reusable playbooks and tools in the repo, private files in `workspace/` and exports in `output/`.
- Favor natural smartphone-style scenes and an early visual hook. Preserve the exact product variant, identify uncertainty, and ground spoken, written and visible claims. Never invent reviews, personal experience or real-world results.
- Verify license, consent and intended use of inputs and outputs. Keep real likenesses and private media local by default. Preserve required labels and watermarks. Follow authorization and access restrictions. Publication and external disclosure require approval. Review Shopee eligibility before any release.
- Communicate with the user in Vietnamese. Write technical documentation and code in English. Ask only for missing input or decisions that block execution. Do not push or merge Git changes automatically.
