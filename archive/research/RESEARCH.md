# Phase 1 Research and Discovery

Evidence checked on 2026-11-29. Start with the [research plan](../docs/RESEARCH_PLAN.md).

## Decision summary

| Question | Verified finding | Recommendation |
| --- | --- | --- |
| Can we make a credible affiliate video from a link alone? | Shopee's Affiliate terms restrict marketplace collection. Shopee Video terms restrict scripts for automated collection, interaction, and upload. Its quality guide asks for the real product to appear. | Treat a URL as a SKU reference. Start with a seller or manufacturer evidence packet and footage of the exact product. Keep image-only experiments internal pending clarification. [Affiliate terms](https://help.shopee.vn/portal/10/article/122944) · [Video terms](https://help.shopee.vn/portal/4/article/125582) · [Quality guide](https://help.shopee.vn/portal/10/article/177021) |
| Where can AI add value first? | Shopee provides an AI disclosure control and separately moderates misleading AI content, including synthetic personal experience. | Use agents for sourced research, Vietnamese script variants, and shot planning. Compare real phone footage against a hybrid edit with one clearly identified AI insert. [AI guidance](https://help.shopee.vn/portal/10/article/202687) · [Moderation rules](https://help.shopee.vn/portal/10/article/185893-) |
| Is photo try-on feasible? | FASHN ships still-image inference and Apache-2.0 main weights, with a default human parser under a noncommercial NVIDIA license. Reviewed IDM-VTON and CatVTON releases also use noncommercial terms. | Keep fashion as a separate track. Use a real on-body control. Evaluate local try-on only within permitted research use, and obtain a commercially cleared pipeline before monetizing any generated fashion assets. [FASHN pipeline](https://github.com/fashn-AI/fashn-vton-1.5/blob/7c0f10af3f91ad4048fe9729c470a13ef905d25a/src/fashn_vton/pipeline.py) · [Parser license](https://github.com/NVlabs/SegFormer/blob/master/LICENSE) · [IDM-VTON](https://github.com/yisol/IDM-VTON#license) · [CatVTON](https://huggingface.co/zhengchong/CatVTON#license) |
| Do we need a renderer or agent framework? | FFmpeg supports the required media operations. Shotcut provides a desktop timeline. Remotion and HyperFrames add programmable presentation layers. | Use an available desktop editor for the control and evaluate a local FFmpeg export when the cut repeats. Delay the rendering framework, orchestration service, and provider selection. [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) · [Shotcut](https://github.com/mltframework/shotcut) · [Remotion](https://www.remotion.dev/docs/) · [HyperFrames](https://github.com/heygen-com/hyperframes) |

## Evidence for product research

**Recommendation.** Ask the seller or operator for the exact variant identifiers, current size or specification sheet, product and packaging photographs with permission, and footage or a sample. Assign evidence IDs. Prefer physical observations for visible design and actions captured on camera, and manuals or written seller and manufacturer data for specifications. Record source date, scope, unit, variant, and the precise supported statement. A contradiction stays unresolved until the exact variant is confirmed. Store prices, stock, vouchers, and commission terms with an observation date and omit them from evergreen narration by default.

For review analysis, start from permitted and anonymized excerpts or a seller-supplied summary with use permission. Record sampling method, sample size, date range, variants, and positive and negative themes. Treat themes as questions the video can answer with independent evidence. For example, a repeated “does it fold flat?” question suggests shooting a side profile and a fold action. Review frequency does not establish a product specification, a population rate, or a personal experience. Use the rights and access rules in [Shopee compliance](../../research/SHOPEE_COMPLIANCE.md).

**Recommendation for reference research.** Record the creative problem each example solves and abstract its choices into an original treatment. Capture the timing of the hook, product reveal and proof, shot size, motion, light, caption rhythm, audio changes, and CTA for any reference available to play. Restrict storage and reuse to assets with permission. Reference observations and open questions are in the [creative guide](../references/CREATIVE_STYLE_GUIDE.md).

## Evidence scope

- **Verified** means an upstream file, primary document, or direct environment observation supports the statement. A vendor-described feature verifies what the vendor documents. Quality claims still need testing on the project inputs.
- **Assumptions.** One adult fashion subject, one physical SKU and one garment SKU, permitted source materials, Vietnamese editorial review, and an offline comparison without publication. A 15–25 second vertical edit is a proposed test target.
- **Limitations.** No Shopee account entitlements or permissions were tested. The rendering, generation, commercial clearance of specific assets, Vietnamese quality, conversion lift, latency, and retry rates remain unmeasured. Public source review is selective and does not certify third-party scripts.

## Deliverables

| Area | Document |
| --- | --- |
| Skills, directories, and executable integrations | [SKILL_AUDIT.md](SKILL_AUDIT.md) |
| Models, hardware, rights, and evaluation | [MODEL_COMPARISON.md](MODEL_COMPARISON.md) |
| Shopee policy, publishing, and data access | [SHOPEE_COMPLIANCE.md](../../research/SHOPEE_COMPLIANCE.md) |
| Subscription, API, and accepted-shot economics | [COST_ANALYSIS.md](COST_ANALYSIS.md) |
| Decision rationale and alternatives | [TECHNOLOGY_DECISIONS.md](../docs/TECHNOLOGY_DECISIONS.md) |
| Workflow and file contracts | [ARCHITECTURE.md](../docs/ARCHITECTURE.md) |
| Vietnamese short-form production guidance | [CREATIVE_STYLE_GUIDE.md](../references/CREATIVE_STYLE_GUIDE.md) |
| Inspection and acceptance scoring | [VIDEO_QUALITY_RUBRIC.md](../references/VIDEO_QUALITY_RUBRIC.md) |
| Two proof-of-concept protocols and review gates | [ROADMAP.md](../docs/ROADMAP.md) |
| Repository operating instructions, reviewed for this phase | [AGENTS.md](../../AGENTS.md) |
