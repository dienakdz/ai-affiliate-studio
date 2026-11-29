# AI Affiliate Video Studio

Turn a product URL, images, or facts into a Vietnamese affiliate video through evidence, creative strategy, script and storyboard, reference images, AI motion, editing, and review. Support virtual try-on with authorized personal and garment photos. Real footage is optional for internal production.

Codex with ChatGPT Plus is the primary agent. Antigravity with Google AI Pro can independently continue the same local jobs. Both use this file and project skills under `.agents/skills/`. Keep the studio filesystem-based. Prefer available native capabilities, supported integrations, existing subscriptions, and local post-production. Confirm actual access and outputs. Separate billing, a new provider, and significant installs require user approval.

## Production routing

1. For affiliate video, product video, fashion video, virtual try-on, or a production resume, load [affiliate-video-creator](.agents/skills/affiliate-video-creator/SKILL.md).
2. Select the creative treatment and either agent-rendered or generative video in the [production workflow](workflows/product-to-video.md). Load only the specialists for the active stages. Search `workspace/` for the matching job before initializing one.
3. Execute the next work from `workspace/<job>/state.json`, check the artifacts on disk, and persist decisions, accepted media, defects, and one next action at each checkpoint. Finish independent stages before returning a specific blocker or handoff. Resolve routine creative choices with sensible defaults.
4. A complete cut has approved motion of the required kind, Vietnamese audio and subtitles, a playable and reviewed vertical MP4, and delivery copy in `output/<job>/`. An animatic is a preview. A try-on still requested on its own ends after image review.

Protect private media, likenesses and credentials. Use evidence for spoken, written and visible product claims. Preserve disclosure and provider markings. Obtain permission for external disclosure and publication. Review [Shopee eligibility](research/SHOPEE_COMPLIANCE.md) at release. Keep job assets and generated exports out of Git. Archive documents are historical context. Preserve user changes and leave Git commits, pushes and merges to the user. Communicate in Vietnamese and write reusable technical material in English.
