# Mode A local composition

Set `production_mode` to `agent_rendered` and use the same storyboard, audio and cue timing as the master workflow. Make a distinct layout for each visual job. Use a separate manifest for a requested variant of an existing cut so its review and blockers stay independent.

The standard canvas is 720×1280 at 24 fps. Each scene gets `layout.background` and `layout.layers` ordered back to front. `rect` and optional `clip` take integer `[x, y, width, height]` values in canvas pixels. The clip stays fixed while the layer moves. `keyframes` are `[seconds, dx, dy, scale, opacity]`, relative to the scene and to its layer rectangle. Interpolation eases between keys and holds outside the given times. A layer without keys holds its base position. A usable cut includes image evidence and purposeful animated graphics, such as an arriving detail window or label.

| Layer type | Data |
| --- | --- |
| `image` | A job-relative `path` and `source_kind` of `ai_image`, `product_photo`, `original_artwork` or `licensed_image`. Optional `crop` is normalized source edges `[left, top, right, bottom]`. `fit` is `cover` (default) or `contain`. Select a crop that preserves required marks. |
| `text` | `text`, `font_size` and `color`, with optional `align` and `line_spacing`. Use explicit line breaks for headlines. The shared render font must cover Vietnamese. |
| `panel` | A rectangle with a `color`. Use it for matte, label strip, a swatch, or a small graphic reveal. |

A 4-second scene might use the following image and reveal. Add the same cue or caption fields used by the master renderer.

```json
{
  "background": "#181413",
  "layers": [
    {
      "type": "image",
      "path": "frames/hero.jpg",
      "source_kind": "product_photo",
      "rect": [24, 130, 672, 800],
      "fit": "contain"
    },
    {
      "type": "text",
      "text": "Chi tiết khóa",
      "font_size": 42,
      "color": "#fff6ed",
      "rect": [52, 948, 530, 54],
      "keyframes": [[0, 0, 16, 1, 0], [0.7, 0, 16, 1, 0], [1.2, 0, 0, 1, 1]]
    }
  ]
}
```

Render with `python tools/studio.py render <state.json>`. Use FFmpeg and ffprobe from the [local runtime](../../../../docs/PROTOTYPE_CAPABILITIES.md). Mode A writes `agent-rendered.mp4` and its SRT and records `motion_kinds: ["programmatic_animation"]`. For a requested clean review cut, use `hide_composition_label: true` with `intent: internal_prototype` to omit the studio's composition label. Keep AI use in the delivery notes, preserve source markings and follow release requirements for any later publication.

For an A/B comparison, hold script, audio and duration constant. Record any change in source stills separately from the animation. Compare opening comprehension, product visibility, progressive detail and pacing in the actual encoded files.
