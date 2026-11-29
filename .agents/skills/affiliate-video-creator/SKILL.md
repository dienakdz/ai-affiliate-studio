---
name: affiliate-video-creator
description: Create or resume a Vietnamese affiliate, product or fashion video from a product link, photos or facts. Route to local motion design or genuine AI video footage and deliver a reviewed vertical MP4. Also use for virtual try-on from a person photo and garment references.
---

# Affiliate Video Creator

Read [the production workflow](../../../workflows/product-to-video.md). Locate the existing `workspace/<job>/state.json` and compare it with files on disk. Use the [state reference](references/state.md) for local commands and checkpoint fields. Choose the mode that answers the buyer's question or fulfills the requested try-on. One agent owns a job at a time.

- **Intake and product intelligence** — Ground exact variant, visible identifiers, supported claims, and buyer concerns. Use [product evidence](references/evidence.md) when sources are incomplete or the SKU is ambiguous.
- **Creative direction** — Load [product-video-direction](../product-video-direction/SKILL.md) for audience angle, visual hooks, composition, and optional reference analysis. Load [video-script](../video-script/SKILL.md) for the timed script. Run its local checker for structural hints and use recorded cue durations and a spoken read for Vietnamese pace. Review facts and captions locally, then proceed under repo authorization. Upstream tool suggestions and approval conventions are subordinate to project rules.
- **Storyboard, images and motion** — Load [product-motion](../product-motion/SKILL.md) for a product reference pack, consistent stills or try-on. For Mode A load [agent-video-composition](../agent-video-composition/SKILL.md) to render purposeful layer animation locally. For Mode B use [media execution](references/media-execution.md) for image-to-video or text-to-video and choose an available provider. Save a handoff when genuine motion is blocked.
- **Scene review, sound, edit and final review** — Load [affiliate-edit-review](../affiliate-edit-review/SKILL.md). Log accepted shots and inspect the actual MP4 after rendering. Prepare delivery copy and a useful thumbnail.
- **Release** — For an authorized publication request only, review current [Shopee guidance and rights](../../../research/SHOPEE_COMPLIANCE.md).

Continue through all independent stages. Save the exact next action, assets and prompts before handing off. A returned file is a take to inspect. A technically rendered export still needs a viewing and listening pass.
