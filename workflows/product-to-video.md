# Product to video

Use `workspace/<job>/state.json` as the production record. Default to an internal Vietnamese 9:16 cut, roughly 15–30 seconds, a single buyer question and a single CTA. Use requested length and platform where feasible. Record creative choices that affect the cut.

## Choose the motion the brief needs

| Motion | Use when | Load |
| --- | --- | --- |
| Local composition (`agent_rendered`, Mode A) | Layer animation can fully deliver the buyer promise, for example in a detail reveal, styling comparison or infographic. | [Agent Video Composition](../.agents/skills/agent-video-composition/SKILL.md). Render locally from approved assets. |
| Generated footage (`generative`, Mode B) | The brief needs subject action, product interaction, moving fabric or a viewpoint change through a generated scene. | [Product Motion](../.agents/skills/product-motion/SKILL.md) and [media execution](../.agents/skills/affiliate-video-creator/references/media-execution.md). Verify a generation and export route early. |

Choose on behalf of the user unless they supplied an explicit motion requirement. Record the selection when initializing the job. If a required generation route fails, retain the original requirement and check other viable routes. A separately scoped local cut can share approved evidence and assets. Keep its files and review status separate from the original cut.

## Choose a creative treatment

| Mode | Select when | Show first and then prove |
| --- | --- | --- |
| Physical product showcase | Appearance, parts or construction drive the decision | Reveal the actual silhouette, then isolate the feature the viewer needs to see. |
| Demonstration | A verified action tells more than a beauty shot | Start on the useful result, then show one physical interaction with clear contact. |
| Problem–solution | The problem is recognizable and the mechanism is supported | Show the specific situation and one grounded change. Keep any simulated result illustrative. |
| Lifestyle | Context is the main selling point | Reveal the product in an ordinary setting, then show scale or use without unsupported performance. |
| Lookbook or outfit check | The decision is styling, silhouette or color | Show the garment immediately. Use a visible detail and contrasting original styling or angle. |
| Personal-photo try-on | A consenting adult wants to see a garment on their image | Follow the still and likeness checks in [product-motion](../.agents/skills/product-motion/SKILL.md). Animate only for a video request. |
| AI UGC-style introduction | A fictional presenter or phone-shot delivery suits the brief | Open with a useful observation and show the item. Use third-person or product-directed speech and label as appropriate. |

## Production stages

| Stage | Input and work | Output and check |
| --- | --- | --- |
| 1. Intake | Find the existing job by ID, exact URL or product. Inspect files and re-evaluate any cached provider or human task. For a new job, save original inputs and initialize with the chosen `production_mode`. | Job ID, intent, mode and permissions. Ask only for evidence or consent needed for work the agent cannot resolve. |
| 2. Product intelligence | Research the exact variant in permitted public sources or supplied material. Use documented customer questions and reviews where available. Treat buyer concerns inferred from the listing as hypotheses. | Source and claim IDs, visual anchors and excluded claims. [Evidence procedure](../.agents/skills/affiliate-video-creator/references/evidence.md) |
| 3. Creative strategy | Use buyer question, hook candidates and a reference study when it can resolve a visual choice. | Chosen promise, first frame and CTA. [Product Video Direction](../.agents/skills/product-video-direction/SKILL.md) |
| 4. Script and storyboard | Time the Vietnamese speech and captions. For each shot record purpose, duration, composition, shot type, action, camera, lighting, environment, product invariants, asset references and prompts. | Timed script and storyboard. Check claims, voice fit and a legible first beat by 2–3 seconds. [Video Script](../.agents/skills/video-script/SKILL.md) · [State fields](../.agents/skills/affiliate-video-creator/references/state.md) |
| 5. Images | Make or obtain first frames or try-on stills from approved references. | Versioned keyframes compared with the exact variant, character and mobile crop. [Product Motion](../.agents/skills/product-motion/SKILL.md) |
| 6. Motion | Compose image, graphics and type layers locally, or run a diagnostic with an available video model and download the clip. Preserve provider markings. | Timed layouts or actual clips with provenance and, after review, usable trims. [Local layouts](../.agents/skills/affiliate-video-creator/references/agent-render.md) · [Model execution](../.agents/skills/affiliate-video-creator/references/media-execution.md) |
| 7. Scene review | Check A's reveals, crops and mobile layout, or play B's takes at speed and compare risky contact and continuity frames. | Versioned judgments with defect timecodes. B records fingerprints of accepted clips. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 8. Audio | Produce or import Vietnamese speech, time captions, and add an authorized sound bed only when it has a purpose. Can start after the script locks. | Recorded source, cue times, natural pronunciation and intelligibility. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 9. Edit | Render A's compositions or trim B's approved clips. Align narration and captions and export locally. | H.264/AAC vertical MP4 and UTF-8 SRT with verified duration, decode and motion category. [Render commands](../.agents/skills/affiliate-video-creator/references/state.md) |
| 10. Final review | Watch the rendered file with sound and muted. Compare product, motion, cuts, caption timing, CTA, music levels and watermark visibility. | Decision tied to the current export hash, plus repairs and a fresh check if edited. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 11. Delivery | Save the reviewed MP4, SRT and Vietnamese post copy with relevant hashtags in `output/<job>/`. Include a thumbnail if useful. | Final paths and status. Check release eligibility when the user requests release. |

Advance through the stages until delivery and checkpoint the next action. For a still-only try-on, deliver the approved image after stage 5. On resume, inspect any new output before requesting another take. If a requirement stays blocked after checking alternatives, complete all independent work and report the exact missing capability, asset or permission. Escalate only the action that needs the user.
