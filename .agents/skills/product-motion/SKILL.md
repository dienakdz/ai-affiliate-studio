---
name: product-motion
description: Build product and character reference packs, plan matching start frames, and specify realistic AI product motion or consented fashion virtual try-on.
---

# Product Motion

## Reference pack and shot plan

1. Mark one primary view of the exact SKU, a detail view and a second angle if available. Label what each image governs. Record features by region and allowed changes. For a sweater this might be base brown, exact stripe order, placket and three visible buttons, solid ribbed hem, fixed garment, and changeable trousers. Keep unobserved surfaces out of close-up. Use consented references and record permitted use.
2. For a recurring person, choose one approved neutral portrait and one body or pose reference. Write a short identity and wardrobe note. In related shots, carry forward the accepted still or its unaltered reference roles. Keep lens height, light direction, face, grooming, and unchanged clothes consistent. A crop can omit the face in an outfit detail. Annotate each intentional change.
3. Plan a start pose, action and end or hold per shot. For continuity-sensitive sequences, sketch the start and end beside each other and reuse the prior accepted view as a reference, if the provider supports it. Check that the product, hands and watermark fit the target 9:16 composition. Design a separate still for each cut when a shared seed would require the model to invent hidden geometry.
4. Generate or edit the most diagnostic still first. Compare the feature that is easiest for the model to change, including label spelling, stripe count, or hardware geometry. Use a reference-conditioned edit when permitted. Correct one changed feature at a time and preserve the original take. Public catalog images used as evidence may require permission before use as generation inputs. Keep keyframes with material drift on hold before animation.

## Write a motion brief

Use the start frame as source of composition, a single physical action, one camera instruction, an ending, and the highest-value invariants. Request real time and natural contact with stable exposure. In a detail view, a small physical sidestep gives parallax while avoiding speculative rotations. For a handling shot, establish contact in the start frame and show the action from an informative angle. Do not rely on prompts alone to fix type, proportions or pattern geometry. If exact marks stay unreliable, select an authorized source-accurate cutaway and keep it out of the count of generated motion shots.

Example for a striped polo detail.

```text
Start on the approved front three-quarter frame. Hold the hanger and garment still.
The phone slides a few centimeters right once, then settles. Keep the entire collar,
short placket, sleeve ends and hem visible. Preserve every white row and each
blue/red/white stripe group through the take. Keep the same window light.
No speech, new marks, hands or cuts.
```

If fidelity fails, reduce motion amplitude, hide unsupported angles, edit the keyframe, or use a different shot. Retry only the failed take. Save prompt and input revision, provider settings, model, requested duration, expected output and an acceptance criterion.

For model-backed motion, choose a provider by supported control, clip length, identity fidelity and measurable availability. Follow the [Mode B execution and ComfyUI preflight](../affiliate-video-creator/references/media-execution.md). This incorporates graph inventory and one-shot diagnostics from Open Higgsfield and the explicit graph-output contract in OpenMontage. Preserve the start asset and review criteria when retrying with another provider. Use [agent-video-composition](../agent-video-composition/SKILL.md) for animation of layout layers.

## Personal-photo try-on

1. Confirm adult likeness consent, intended destination and allowed processing. Use a clear frontal or slight three-quarter photo with hands clear of the torso and soft light. Use a separate front or flat-lay garment image of the exact variant. Keep original and derivative personal media local by default.
2. Generate one still using the person image for identity, figure, pose and scene, and the garment image for cut, collar, graphic placement, fasteners, sleeves and hem. Limit the change to the requested clothing and natural local shadows. Compare head and hands at full resolution and check texture and edges at phone size.
3. For a video add a short weight transfer or minimal torso turn from that accepted still. Avoid full rotations or hand occlusion when the reference lacks a back view. Compare start, midpoint and end and watch the transition through cloth and hands.
4. Label the visualization as AI styling where appropriate. Keep dimensions, size, comfort and physical fit claims grounded in separate verified measurements. If a safe and authorized processing route is unavailable, save the prepared brief and ask only for the missing permission or input.

Adapted for local, provider-independent production from VargHQ and SuperCMO methods. See the [upstream sources, changes and licenses](../../../docs/INTEGRATION.md).
