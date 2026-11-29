---
name: affiliate-edit-review
description: Review product and fashion takes against source references, produce timed Vietnamese narration and captions, edit locally, and check an actual vertical affiliate export.
license: MIT
---

# Affiliate Edit Review

## Review and rank takes

For Mode A, review the animated layout and its rendered beats. Check whether the composited movement reveals product information, keeps the visual claim grounded and leaves time to read. Follow the clip-provenance steps below for Mode B and for supplementary live takes.

1. Check original local files and provenance. Probe codec, dimensions and orientation, duration and available audio. Confirm that the chosen trim yields enough real frames. Watch the action at normal speed, then check first, middle, last and any contact or occlusion frames against the approved still and exact SKU. Adjacent clips should agree in feature geometry, color, character, light and direction of movement.
2. Judge the facts first. Reject a materially changed item, drifting text, extra buttons, invented effects, a facial change, broken hands or an appearance that contradicts the spoken line. Review shadows and fabric during motion at the contact area. A visually attractive wrong SKU still fails. Log a concrete timestamp, expected feature, observed issue and smallest repair.
3. Compare remaining takes for buyer clarity, natural phone-shot feel and continuity with adjacent clips. Keep the stronger usable trim, record the file hash and accepted trim, and preserve originals. Eye and ear checks determine quality. Local probes confirm only technical properties.

Use a record like `s02 / 02.4 s / top blue row doubles at the placket / reject / reduce camera travel, same reference`. For subtle pattern mismatch, compare the reference, a still and two video frames at the same scale. Keep tentative internal diagnostic renders marked as previews until the intended fit and SKU checks pass.

## Make the cut

- Record or use a permitted Vietnamese voice that fits the audience. Read aloud once and budget by actual duration. Check tone marks, imported punctuation, brand and product name, and any numbers before locking. Leave breathing room and reduce repeated wording when the image already answers the question. When using recorded audio, fill exact cue start and end per scene.
- Keep captions to one idea and one or two phone-readable lines. Break at phrases, preserve diacritics, and move the text away from key details and app controls. Check the first caption in the actual export and any disclosure against the source's watermark placement. Keep captions available as UTF-8 SRT.
- Make a silent cut first when pacing is unclear. Start on the product or action, let the useful movement complete, and cut dead time without padding or looping a failed take. Prefer cuts that follow changes in scale, meaning or completed movement. Use a restrained source-cleared room tone, music or effects bed only if it serves the beat. Keep voice above it and leave silence where natural.
- Use the [local renderer and state contract](../affiliate-video-creator/references/state.md). The default uses voice, caption overlays and a continuous 9:16 export. The optional sound bed is a prepared, timed track under voice. Hard cuts preserve the planned scene timing and the full source picture. Check that labels and edges of the product remain visible.

## Review the finished file

Watch at normal speed once with sound and once muted. Spot check the opening, middle, close and every cut. Verify the title or thumbnail premise is fulfilled, the product remains consistent with references, and CTA, narration, captions, clip motion and disclosure all appear at the intended times. Use phone-size viewing as a check for diacritics and covering controls or product detail. Listen on speakers for pronunciation, level, gaps and unintended generated speech. Compare against the claim IDs and record the verdict for the SHA-256 of the current MP4. Recheck after fixes.

Save suggested Vietnamese post copy and relevant hashtags under `output/<job>/`. Choose a sharp existing frame for a thumbnail when useful. If visual or listening review cannot run, record the checks performed and keep approval pending. Mark delivery complete when the current export passes both reviews and the delivery files exist.

See the [upstream sources and changes](../../../docs/INTEGRATION.md).
