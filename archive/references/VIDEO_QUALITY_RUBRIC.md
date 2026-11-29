# Video Quality and Acceptance Rubric

Use for each shot and final edit. **Recommendation.** Treat the score and time criteria as proof-of-concept thresholds. Platform criteria are linked separately in the [Shopee compliance document](../../research/SHOPEE_COMPLIANCE.md).

## Hard gates

| Gate | Evidence required |
| --- | --- |
| Product identity | Exact variant corroborated by the product packet. Preserve material appearance, color, geometry, counts, logo and readable marks. Publication-oriented cuts include real-product footage and a matching product tag handoff. |
| Claim accuracy | All material narration, captions, text and visual assertions link to verified evidence for that SKU. Reject fabricated reviews, experience, unsupported comparisons and invented performance, safety or fit. |
| Rights and privacy | Asset permission, voice and adult likeness consent, edit and commercial-use terms, data handling and license constraints documented. Research-only material stays in internal outputs. Keep vendor watermarks intact and review whether a visible watermark precludes release. |
| Disclosure and release | Record AI provenance, visible contextual wording where needed, native AI label requirement, commercial disclosure review and manual product tagging. Review the AI guidance and campaign scope. An internal pass is separate from release authorization. |
| Technical and viewing quality | Full decode with intended audio and readable captions, no misleading glitches, no clipped critical visuals. Review on a phone and check the footprint of app controls. Confirm static duration, repeated material, and other Shopee quality provisions. |

## Score out of 24

Assign 0–3 per row. A 0 is unusable, a 1 needs major rework, a 2 is acceptable with minor issues, and a 3 is clear and effective. Score the cut as seen by a viewer. Critical wrong claims, serious artifacts or rights issues also fail the corresponding hard gate.

| Dimension | 2 — Acceptable | 3 — Strong |
| --- | --- | --- |
| Product fidelity | Key features match real reference frames. Minor rendering or lighting differences leave the product clearly accurate. | The exact visible shape, parts, packaging/graphic details, surface texture and color stay consistent across relevant shots. |
| Human, character and garment continuity | Face, proportions and garment details are generally consistent across the sequence. Genuine footage and generated inserts are clearly identifiable when needed. | Hair, face, body, pattern, material and garment closures stay consistent through poses and cuts, where applicable. For a no-person demo, use continuity of hands, props, light and set instead. |
| Motion and contact | Movement is comprehensible and the main action remains physically plausible. | Hands, knit, objects, gravity and contact remain natural from entry to exit with no visible drift or morph. |
| Image quality and smartphone feel | Product is legible in a clear, real-looking vertical frame. | Lighting, scale, perspective, focus and camera motion feel natural and support the buyer's task at phone size. |
| Factual and visual clarity | The viewer can identify the product and the supported claim. | The video shows the exact evidence at the right moment and qualifiers stay easy to understand. |
| Pacing and buyer usefulness | Opening and ending are coherent with at least one useful detail. | Early hook leads directly to a visually proven detail, and the concise close gives a relevant in-app action. |
| Vietnamese speech and captions | Key words, numbers and subtitles are intelligible. | Natural speech, correct brand and SKU pronunciation, clear levels, precise timing and captions that never cover the evidence. |
| Platform presentation | Vertical composition and required disclosure remain visible. | Polished mobile framing, clean CTA and caption placement, and timely, easily readable disclosure where applicable. |

## Inspection procedure

1. For every clip, compare the first, middle and final frames to the SKU references. Look at motion once at normal speed, then scrub occlusions, hands, packaging text, and transitions. Log defects with timestamps and claim or asset IDs.
2. Compare speech and captions to the approved script. Check tones and diacritics, size and unit claims, pricing if present, numbers, font glyphs, audio clipping, noise and readability. Check once muted and once with phone speakers.
3. **Proposed export profile.** Use 1080×1920 MP4, H.264 video with a common 4:2:0 pixel format and AAC audio, a consistent frame rate chosen from the source footage (start at 30 fps when appropriate), and editable UTF-8 captions alongside burned-in captions if needed. Verify coded dimensions, rotation metadata, duration, stream properties and A/V alignment. A published bitrate and resolution threshold for priority eligibility is listed in [Shopee Affiliate Video guidance](https://help.shopee.vn/portal/10/article/141537).
4. Use a phone playback pass and manually classify static, moving and repeated footage by time. Add the AI and rights checks. Record a reviewer, date, file version, score per dimension, hard-gate failures, fix, and a pass or hold result. Compare full-cut outcomes against the control and log effort, costs and attempts.

**Assumption.** Initial pass threshold is at least 20/24, all dimensions at least 2 and all hard gates passed. Use two independent reviewers where practical. Show anonymous file IDs during first-pass scoring, then show source evidence and disclosure records for the hard gates.

**Limitation.** File validation, similarity metrics and model-assisted visual review can flag suspect clips. Actual SKU evidence, reviewer inspection and current platform guidance establish the release decision. General research benchmark categories informed the motion and continuity checks. [VBench-2.0](https://arxiv.org/abs/2503.21755)
