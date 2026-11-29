# AI Affiliate Video Studio

A filesystem-based studio for making Vietnamese vertical affiliate videos with Codex or Antigravity. Start with a product link, photos, facts or creative references. The agent researches the product and buyer, chooses the treatment, makes the required assets, edits and reviews the final MP4. Production can use existing product media and AI assets.

## Start a job

Open this repository in either agent and give it a short request.

- `Tạo video affiliate tiếng Việt cho sản phẩm này: [URL]`
- `Tạo video affiliate từ các ảnh này, có cảnh thấy rõ thao tác mở khóa.`
- `Tạo video thử đồ ảo từ ảnh người và ảnh áo này, giữ đúng gương mặt và họa tiết.`
- `Tiếp tục job jack-lane-essence.`

[AGENTS.md](AGENTS.md) routes the request to the [production skill](.agents/skills/affiliate-video-creator/SKILL.md) and [workflow](workflows/product-to-video.md). The agent chooses local motion graphics for jobs about visible details, styling or comparisons. If the brief depends on realistic action or moving fabric, it obtains footage through a video model it can actually run. The agent saves progress in `workspace/<job>/state.json`. Keep that directory and its authorized media available when switching agents.

## Delivery and current status

Look in `output/<job>/` for the reviewed 9:16 MP4, Vietnamese SRT and suggested post copy. The delivery milestone includes visual and listening review of the exact export. Publication and platform eligibility are a separate milestone.

The Jack Lane pilot has a locally rendered 15-second cut pending visual and audio approval. Autonomous generation of realistic footage and a fresh Antigravity run still need end-to-end proof. See the [verified results and blockers](docs/PROTOTYPE_CAPABILITIES.md), [execution options](docs/VIDEO_EXECUTION.md), and [adopted upstream skills](docs/INTEGRATION.md).
