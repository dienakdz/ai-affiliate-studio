# AI Affiliate Video Studio

A local production workspace for Codex and Antigravity. Give the agent a product URL, images, or facts to make a Vietnamese 9:16 affiliate video. The same workflow supports fashion lookbooks, product demos, and consented virtual try-on.

## Run a job

Open the repository root in either agent. [Codex discovers project skills](https://learn.chatgpt.com/docs/build-skills) and [Antigravity discovers the same project rules and skills](https://antigravity.google/docs/customization-discovery/). If discovery is unavailable, ask the agent to read [AGENTS.md](AGENTS.md) and [the master skill](.agents/skills/affiliate-video-creator/SKILL.md) from disk.

- New video — `Tạo video affiliate tiếng Việt cho sản phẩm này: [URL]`
- Resume in either agent — `Tiếp tục job jack-lane-essence từ workspace/jack-lane-essence/state.json.`
- Try-on — `Tạo video thử đồ ảo từ ảnh người và ảnh áo này, giữ nguyên gương mặt và họa tiết áo.`

The agent follows the [production workflow](workflows/product-to-video.md), selects the relevant skills, and saves portable job state in `workspace/<job>/state.json`. Keep the ignored `workspace/` directory on the shared disk when switching agents. Before switching machines, transfer the job and its authorized media through an approved channel. Git tracks the operating materials only.

```powershell
python tools/studio.py init my-product --url 'https://example.com/product'
python tools/studio.py status workspace/my-product/state.json
# After approving start frames
python tools/studio.py handoff workspace/my-product/state.json
```

For rendering, audio and resume fields, follow the [state and tool reference](.agents/skills/affiliate-video-creator/references/state.md). See the [capability snapshot](docs/PROTOTYPE_CAPABILITIES.md) for this workstation and the [skill provenance and cleanup record](docs/INTEGRATION.md) for maintenance.

A complete delivery contains a watched and approved vertical MP4, subtitle file, suggested Vietnamese caption and relevant hashtags, plus a thumbnail where useful. Output files go to `output/<job>/`. Motion or access that still needs action appears in job state and its handoff. Internal delivery and platform release have their own checks.
