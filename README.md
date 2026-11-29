# AI Affiliate Video Studio

A local agent workspace for creating natural, useful Vietnamese affiliate videos from a product link, product images, or product information.

```text
Product input → research → concept → script and storyboard
→ AI keyframes and motion clips → narration, captions and edit → MP4
```

## Run the prototype

Open the repository in Codex or Antigravity and invoke [affiliate-video-creator](.agents/skills/affiliate-video-creator/SKILL.md) with one product link or asset. It creates or resumes `workspace/<job>/state.json`, uses the tools the agent can access, and gives a minimal subscription handoff when a generation step requires the operator. Supply any returned clips to either agent in the same workspace. The intended deliverable is a 15–30 second vertical Vietnamese MP4 in `output/<job>/`.

The [prototype brief](docs/RESEARCH_BRIEF.md), [architecture](docs/ARCHITECTURE.md), and [roadmap](docs/ROADMAP.md) define the current direction. The [Phase 1 findings](research/RESEARCH.md) and [Phase 2 independent review](research/INDEPENDENT_REVIEW.md) preserve prior research and publication questions. Follow [AGENTS.md](AGENTS.md) for current permissions and operating rules.
