# Product to video

Use `workspace/<job>/state.json` as the production record. Default to an internal Vietnamese 9:16 cut, roughly 15–30 seconds, a single buyer question and a single CTA. Use requested length and platform where feasible. Record creative choices that affect the cut.

## Choose the production mode

| Mode | Use when | Load |
| --- | --- | --- |
| A · Agent-rendered | An editorial arrangement, product detail, infographic, or styling comparison answers the buyer question using stills, graphics and intentional frame animation. | [Agent Video Composition](../.agents/skills/agent-video-composition/SKILL.md). Render locally from approved assets and keep the type of motion explicit. |
| B · Generative AI video | The brief needs believable subject action, product interaction, moving fabric, or a generated change of viewpoint. | [Product Motion](../.agents/skills/product-motion/SKILL.md) and [media execution](../.agents/skills/affiliate-video-creator/references/media-execution.md). Choose the available image-to-video or text-to-video route. |

Honor an explicit mode request. Choose A when composition can fulfill the brief without depicting a real result. Choose B when observed action is the point. A separate Mode A cut can run while a B cut is blocked. Both can use the same recorded product evidence.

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
| 1. Intake | Find the existing job by ID, exact URL or product. Otherwise initialize it. Save original link, supplied facts, photos, optional references and preferences. | Job ID, intent, mode and permissions. Ask only for missing evidence or consent that blocks execution. |
| 2. Product intelligence | Compare the exact SKU against permitted public sources or supplied photos. Separate observed features, seller wording and actual reviews. | Source IDs, claim IDs, visible lock features and excluded claims. [Evidence procedure](../.agents/skills/affiliate-video-creator/references/evidence.md) |
| 3. Creative strategy | Use buyer question, hook candidates and a reference study when it can resolve a visual choice. | Chosen promise, first frame and CTA. [Product Video Direction](../.agents/skills/product-video-direction/SKILL.md) |
| 4. Script and storyboard | Time the Vietnamese speech and captions. For each shot record purpose, duration, composition, shot type, action, camera, lighting, environment, product invariants, asset references and prompts. | Timed script and storyboard. Check claims, voice fit and a legible first beat by 2–3 seconds. [Video Script](../.agents/skills/video-script/SKILL.md) · [State fields](../.agents/skills/affiliate-video-creator/references/state.md) |
| 5. Images | Make or obtain first frames or try-on stills from approved references. | Versioned keyframes compared with the exact variant, character and mobile crop. [Product Motion](../.agents/skills/product-motion/SKILL.md) |
| 6. Motion | A animates image, graphics and type layers. B obtains generated clips from a supported model and preserves provider markings. | A has a timed layout per scene. B has clips, usable trims and provenance, or a precise handoff. [Local layouts](../.agents/skills/affiliate-video-creator/references/agent-render.md) · [Model routes](../.agents/skills/affiliate-video-creator/references/media-execution.md) |
| 7. Scene review | Check A's reveals, crops and mobile layout, or play B's takes at speed and compare risky contact and continuity frames. | Versioned judgments with defect timecodes. B records fingerprints of accepted clips. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 8. Audio | Produce or import Vietnamese speech, time captions, and add an authorized sound bed only when it has a purpose. Can start after the script locks. | Recorded source, cue times, natural pronunciation and intelligibility. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 9. Edit | Render A's compositions or trim B's approved clips. Align narration and captions and export locally. | H.264/AAC vertical MP4 and UTF-8 SRT with verified duration, decode and motion category. [Render commands](../.agents/skills/affiliate-video-creator/references/state.md) |
| 10. Final review | Watch the rendered file with sound and muted. Compare product, motion, cuts, caption timing, CTA, music levels and watermark visibility. | Decision tied to the current export hash, plus repairs and a fresh check if edited. [Affiliate Edit Review](../.agents/skills/affiliate-edit-review/SKILL.md) |
| 11. Delivery | Save reviewed export, suggested Vietnamese caption, hashtags and a thumbnail if it serves the cut. | Final paths and status. Keep the release check pending unless publication was requested and authorized. |

After each checkpoint record the next action and unresolved work. For a still-only try-on, deliver the approved image after stage 5. For an interrupted job, inspect returned files before requesting generation again. Stop at the first genuinely blocked dependency after completing independent work.
