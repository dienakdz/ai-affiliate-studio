# AI Affiliate Video Studio

Open this repository in Codex or Antigravity and say `Tạo video affiliate tiếng Việt cho sản phẩm này: [URL]`. Product photos, facts or creative references also work. The agent handles the edit and returns a playable vertical MP4 with Vietnamese voice and captions in `output/<job>/`.

The [production workflow](workflows/product-to-video.md) starts with local editing and the smallest set of skills needed for the requested video. It supports direct use of approved images and clips. Say `Tiếp tục job jack-lane-essence` to reopen the current pilot using `workspace/jack-lane-essence/state.json`.

See [local commands](.agents/skills/affiliate-video-creator/references/state.md) for rendering and [skill sources](docs/INTEGRATION.md) for adapted open-source methods.
