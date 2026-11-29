# AI Affiliate Video Studio

Turn a short request with a product URL, photos, facts or creative references into a reviewed Vietnamese affiliate video. Support virtual try-on with authorized personal and garment photos. The agent owns research, creative choices, generation, local post-production and delivery. Buying the product, filming, building a website and hosting infrastructure are outside the default workflow.

Use Codex with ChatGPT Plus as the primary agent and Antigravity with Google AI Pro as an alternate operator of the same on-disk job. Both use this file and project skills under `.agents/skills/`. Choose an executable route using available tools, existing entitlements and local post-production. Verify access and outputs in the active session. Separate billing, a new provider, and significant installs require user approval.

## Production routing

1. For affiliate video, product video, fashion video, virtual try-on, or a production resume, load [affiliate-video-creator](.agents/skills/affiliate-video-creator/SKILL.md).
2. Search `workspace/` for a matching job, then select the creative treatment and motion needed by the brief in the [production workflow](workflows/product-to-video.md). Resolve routine creative and tool choices yourself. Load only the skills needed for active stages.
3. Use `workspace/<job>/state.json` and the files on disk to resume. Recheck old tool choices and pending human tasks against current access. Execute authorized steps, try viable authorized alternatives when a route fails, and complete independent work before reporting a blocker. Record the evidence, accepted media, defects and one next action at each checkpoint. Request a human action only for a specific remaining dependency the agent cannot resolve.
4. A complete cut has the motion required by the brief, Vietnamese narration and subtitles, a playable and visually and audibly reviewed vertical MP4, and delivery copy in `output/<job>/`. An animatic is a preview. A try-on still requested on its own ends after image review.

Protect private media, likenesses and credentials. Use evidence for spoken, written and visible product claims. Preserve disclosure and provider markings. Obtain permission for external disclosure and publication. Review [Shopee eligibility](research/SHOPEE_COMPLIANCE.md) at release. Keep job assets and generated exports out of Git. Archive documents are historical context. Preserve user changes and leave Git commits, pushes and merges to the user. Communicate in Vietnamese and write reusable technical material in English.
