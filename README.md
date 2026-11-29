# AI Affiliate Video Studio

A local production workspace for Codex and Antigravity. Give the agent a product URL, images, or facts to make a Vietnamese 9:16 affiliate video. Mode A creates editorial motion graphics with local assets and rendering. Mode B uses an available video model when the brief needs realistic subject or product action. Google Flow is an optional Mode B provider.

## Run a job

Open the repository root in either agent. [Codex discovers project skills](https://learn.chatgpt.com/docs/build-skills) and [Antigravity discovers the same project rules and skills](https://antigravity.google/docs/customization-discovery/). If discovery is unavailable, ask the agent to read [AGENTS.md](AGENTS.md) and [the master skill](.agents/skills/affiliate-video-creator/SKILL.md) from disk.

- New video — `Tạo video affiliate tiếng Việt cho sản phẩm này: [URL]`
- Local motion design — `Dựng video affiliate Mode A từ ảnh sản phẩm này, có zoom chi tiết và so sánh hai góc nhìn.`
- Generative footage — `Tạo video Mode B cho sản phẩm này, có cảnh sử dụng chân thực. Chọn công cụ có sẵn theo tài khoản.`
- Resume in either agent — `Tiếp tục job jack-lane-essence từ workspace/jack-lane-essence/state.json.`
- Try-on — `Tạo video thử đồ ảo từ ảnh người và ảnh áo này, giữ nguyên gương mặt và họa tiết áo.`

The agent follows the [production workflow](workflows/product-to-video.md), selects the relevant skills, and saves portable job state in `workspace/<job>/state.json`. Keep the ignored `workspace/` directory on the shared disk when switching agents. Before switching machines, transfer the job and its authorized media through an approved channel. Git tracks the operating materials only.

```powershell
python tools/studio.py init my-product --production-mode agent_rendered --url 'https://example.com/product'
python tools/studio.py status workspace/my-product/state.json
# After preparing the layout and timed narration
python tools/studio.py render workspace/my-product/state.json
```

For rendering, audio and resume fields, follow the [state and tool reference](.agents/skills/affiliate-video-creator/references/state.md). Mode B can prepare a provider-neutral handoff with `studio.py handoff`. See the [execution comparison](docs/VIDEO_EXECUTION.md) for model, rendering and hardware routes and the [capability snapshot](docs/PROTOTYPE_CAPABILITIES.md) for this workstation.

A complete delivery contains a watched and approved vertical MP4, subtitle file, suggested Vietnamese caption and relevant hashtags, plus a thumbnail where useful. Output files go to `output/<job>/`. Motion or access that still needs action appears in job state and its handoff. Internal delivery and platform release have their own checks.
