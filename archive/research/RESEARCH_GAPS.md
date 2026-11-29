# Research Gaps and Unresolved Questions

**Audit Date:** 2026-11-29  
**Purpose:** Catalog every critical omission, unverified assumption, policy ambiguity, and technical gap left unresolved in Phase 1 before any tooling, paid API, or implementation decision is approved.

---

## Summary Matrix

| ID | Gap Area | Severity | Confidence | Blocking Phase 2? |
| :--- | :--- | :--- | :--- | :--- |
| G1 | Shopee Vietnam acceptance of Google Flow visible watermark | **Critical** | High | Yes (for any Flow-generated release) |
| G2 | Shopee Affiliate Open API (`productOfferV2`) & `v2.video.*` account scope | **High** | High | Partial (for link/metadata automation) |
| G3 | Unit economics vs. Shopee Vietnam affiliate commission payouts | **Critical** | High | Yes (for paid AI video budgeting) |
| G4 | Local workstation has no CUDA GPU (Intel Iris Plus CPU only) | **Critical** | High | Yes (blocks local Wan2.2 / FASHN / Hunyuan) |
| G5 | Missing evaluation of generalist multi-reference image models for VTON | **High** | High | No (unlocks zero-extra-cost test path) |
| G6 | Unverified parser replacement for `fashn-vton-1.5` | **High** | High | Yes (for commercial local FASHN use) |
| G7 | Shopee Video Vietnam native benchmark set (0 real VN Shopee references) | **High** | High | No (impacts conversion quality) |
| G8 | Vietnamese TTS alternatives (`VieNeu-TTS`, `F5-TTS-VN`, Azure free tier) | **Medium** | High | No (improves MVP speed/cost) |
| G9 | Google AI Pro creative surfaces (`Whisk`, `Google Vids`, `Nano Banana 2.1`) | **Medium** | High | No (unlocks zero-cost creative workflows) |
| G10 | Shopee Video mobile UI safe-zone pixel specification | **Medium** | Medium | No (prevents occluded captions/CTAs) |
| G11 | `remotion-dev/skills` missing root license & CapCut commercial audio risk | **Medium** | High | No (compliance hygiene) |
| G12 | Shopee Affiliate eligibility of synthetic-only VTON or fully AI product videos | **High** | Medium | Yes (for Track B & AI-only Track A) |

---

## Detailed Gap Analysis

### G1 — Shopee Vietnam Treatment of Google Flow Visible Watermarks
- **Severity:** Critical
- **Original Claim (`MODEL_COMPARISON.md`, `SHOPEE_COMPLIANCE.md`):** Notes Vietnam accounts below Google AI Ultra receive a visible watermark in Flow (`answer/16353333`) and keeps Flow outputs internal "pending clarification."
- **Independent Finding:** Phase 1 leaves the central contradiction unresolved: Flow is the **only** zero-extra-cost AI video generator available under the user's current subscriptions, yet Shopee's Moderation and Quality guides explicitly penalize third-party platform/app watermarks. No test or Shopee Support confirmation was obtained on whether Google Flow's visible watermark triggers Shopee's watermark filter, and cropping the watermark risks provider ToS violation while leaving SynthID/C2PA intact. Additionally, `Omni 1.1`, `Veo 3.1 Fast`, and `Veo 3.1 Quality` retire from Flow on **2026-12-05**, shrinking Flow to `Omni 1.2` and `Veo 3.1 Lite`.
- **Supporting Source:** Google Flow Help (`support.google.com/flow/answer/16353333`, `answer/16526234`); Shopee Video Quality Guide & Moderation Rules (`help.shopee.vn`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Blocks using Google AI Pro's Flow credits for any publishable Shopee Video asset; forces either real footage only, still-image edits without visible Flow watermarks, or separately billed non-watermarked video APIs.
- **Recommended Action:** Before relying on Flow for production, either verify directly with Shopee Vietnam Creator Support / controlled unlisted/live policy check whether a Flow-branded AI insert is permitted when the "Video tạo bởi AI" toggle is enabled, or exclude Flow video clips from publishable cuts entirely.

### G2 — Actual Capabilities and Eligibility of Official Shopee APIs
- **Severity:** High
- **Original Claim (`SHOPEE_COMPLIANCE.md`):** Concludes Shopee Open Platform returned HTTP 403 and Affiliate API Explorer only indexed a `product-offer` query; assumes all product ingestion and upload remain manual.
- **Independent Finding:**
  1. `https://open-api.affiliate.shopee.vn/graphql` provides `productOfferV2`, `generateShortLink`, and `conversionReport` via HMAC-SHA256 keys issued in the Shopee Affiliate dashboard (`affiliate.shopee.vn/open_api/list`). However, `productOfferV2` exposes only title, price, thumbnail `imageUrl`, `soldCount`, `ratingStar`, `commissionRate`, and links—**not** detailed SKU specs, variant matrices, or customer review text.
  2. Shopee Open Platform v2 exposes `v2.media.init_video_upload` / `upload_video_part` / `complete_video_upload` and `v2.video.edit_video_info` / `post_video` accepting `user_id` or `shop_id`, but individual Vietnamese affiliate creator eligibility to register a Partner App on `open.shopee.com` (which often requires business/ISV vetting) was not verified.
- **Supporting Source:** Shopee Affiliate Open API GraphQL docs (`open-api.affiliate.shopee.vn/graphql`); Shopee Open Platform v2 (`v2.media.*`, `v2.video.*`).
- **Confidence Level:** High (API existence); Medium (individual affiliate OAuth eligibility for `v2.video.*`).
- **Business or Technical Impact:** Missing out on legal `productOfferV2` / `generateShortLink` / `conversionReport` automation wastes manual effort and prevents closed-loop ROI tracking (`conversionReport` vs. production cost). Conversely, assuming `v2.video.*` works for solo affiliates without checking OAuth access would derail automation design.
- **Recommended Action:** Log into the operator's `affiliate.shopee.vn` portal to verify Open API key issuance (`productOfferV2`, `conversionReport`) and check whether `open.shopee.com` allows individual affiliate OAuth for `v2.video.*`.

### G3 — Unit Economics vs. Shopee Vietnam Affiliate Commission Reality
- **Severity:** Critical
- **Original Claim (`COST_ANALYSIS.md`):** Models per-shot API cost ($0.56–$0.96 per attempt; $0.84–$4.80 per accepted 8 s clip) without comparing against expected affiliate revenue per video.
- **Independent Finding:** Phase 1 performs a cost-only sensitivity model without revenue grounding. In Vietnam e-commerce, typical Shopee affiliate base commissions on mass-market items (50,000–250,000 VND) often yield only ~$0.20–$1.50 per converted order (unless backed by high-commission XTRA / seller campaigns). A 20-second video built from 3 AI video shots via paid APIs ($5–$15 in generation retries + editing time) requires **5–50+ incremental orders per video** just to break even on generation API fees—making API-heavy AI video uneconomical for low-AOV SKUs.
- **Supporting Source:** `COST_ANALYSIS.md` rate cards; Shopee Affiliate commission structure (`commissionRate`, XTRA campaigns).
- **Confidence Level:** High.
- **Business or Technical Impact:** Without an AOV/commission threshold filter, scaling paid AI video generation will lose money on every low-margin video.
- **Recommended Action:** Define a minimum commission-per-order / expected GMV threshold before approving any paid video API spend; restrict paid AI video generation to high-commission/high-AOV hero SKUs or reusable brand templates.

### G4 — Hardware Gap for Local Open-Weight Video & VTON Execution
- **Severity:** Critical
- **Original Claim (`MODEL_COMPARISON.md`):** Lists `Wan2.2 TI2V-5B` (24 GB VRAM), `HunyuanVideo 1.5` (14 GB VRAM), `LTX-2.5`, and local `FASHN VTON v1.5` as candidate comparators despite noting Intel Iris Plus Graphics.
- **Independent Finding:** Hardware audit confirms `Intel(R) Core(TM) i7-1065G7 CPU @ 1.30GHz` and `Intel(R) Iris(R) Plus Graphics` (no NVIDIA GPU). None of the local CUDA video or VTON models can run locally. Testing them requires cloud GPU instances (e.g., A100/L40S/H100 rentals at ~$1.50–$2.50+/hr or serverless inference on fal.ai/WaveSpeed), which introduces setup friction and paid compute billing.
- **Supporting Source:** Local system WMI check (`Win32_VideoController`, `Win32_Processor`); upstream repo hardware requirements.
- **Confidence Level:** High.
- **Business or Technical Impact:** Treats impossible local paths as near-term comparators in `TECHNOLOGY_DECISIONS.md` (D5).
- **Recommended Action:** Explicitly drop local CUDA video/VTON models from the zero-budget Phase 2 scope unless external GPU hardware is provisioned.

### G5 — Omission of General-Purpose Multi-Reference Image Models for VTON & Product Scenes
- **Severity:** High
- **Original Claim (`MODEL_COMPARISON.md`):** Evaluates only specialized VTON pipelines (`FASHN`, `IDM-VTON`, `CatVTON`, `Bria`, `Google Cloud virtual-try-on-001`) for fashion try-on, and mentions `Nano Banana 2.1` / `Images 2.6` only briefly for general product stills.
- **Independent Finding:** `Nano Banana 2.1` supports up to **14 simultaneous reference images** with explicit character consistency (up to 4 characters) and garment/texture draping, while `GPT Image 2.6` (`gpt-image-2.6-sunburst` / `flare`) supports multi-image instruction-guided editing—and **both are interactively accessible inside the user's existing Google AI Pro and ChatGPT Plus plans**. Neither was benchmarked or even slated in `ROADMAP.md` as a zero-extra-cost VTON / styling comparator against specialized VTON.
- **Supporting Source:** Google `Nano Banana 2.1` docs (`ai.google.dev`); OpenAI `Images 2.6` docs (`openai.com`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Misses the fastest, zero-API-cost path to test whether AI try-on stills achieve acceptable garment fidelity for Vietnamese fashion before paying for `FASHN v1.6` or `Bria`.
- **Recommended Action:** Add `Nano Banana 2.1` (via Gemini App / Google AI Pro) and `GPT Image 2.6` (via ChatGPT Plus) to POC Track B as zero-cost still-try-on comparators, strictly judged on pattern/logo/cut fidelity against the real garment.

### G6 — Unverified `fashn-vton-1.5` Parser Replacement
- **Severity:** High
- **Original Claim (`MODEL_COMPARISON.md`):** Recommends validating a "genuinely replaceable, rights-cleared parser" for `fashn-vton-1.5` to avoid the NVIDIA SegFormer noncommercial restriction on `fashn-human-parser`, while leaving pose weight licensing unstated.
- **Independent Finding:** Independent verification confirms **DWPose + YOLOX** inside `fashn-vton-1.5` are **Apache-2.0** (commercially safe). However, `TryOnPipeline` initializes `fashn-human-parser` even in `segmentation_free=True` mode, and **no commercially permissive 18-class fashion parser drop-in replacement** (e.g., adapting `BiRefNet` MIT or `SAM 2` Apache-2.0) has been tested for mask compatibility or quality retention.
- **Supporting Source:** `fashn-AI/fashn-vton-1.5` (`pipeline.py`, `DWPose` Apache-2.0); `fashn-AI/fashn-human-parser` (SegFormer NVIDIA license).
- **Confidence Level:** High.
- **Business or Technical Impact:** Open-source local `FASHN VTON v1.5` is **not** turnkey commercially cleared out of the box.
- **Recommended Action:** For commercial fashion tests, prefer hosted `FASHN v1.6` ($0.075/credit, explicit commercial rights) or `Nano Banana 2.1` / `Bria` rather than spending engineering time refactoring `fashn-human-parser` on non-existent local GPU hardware.

### G7 — Zero Vietnamese Shopee Video Benchmarks in Creative Style Guide
- **Severity:** High
- **Original Claim (`CREATIVE_STYLE_GUIDE.md`):** Relies on 3 English Varg demo clips (one of which failed product-shape preservation) and 2 global TikTok Business case studies.
- **Independent Finding:** No native Vietnamese Shopee Video affiliate videos (e.g., beauty/skincare demos, household gadget problem-solution clips, Vietnamese fashion lookbooks) were sampled or analyzed for hook structure, speech cadence (words per minute), price/voucher callouts, or Shopee-specific viewer behavior.
- **Supporting Source:** `references/CREATIVE_STYLE_GUIDE.md`.
- **Confidence Level:** High.
- **Business or Technical Impact:** Applying US/English TikTok DTC ad pacing directly to Shopee Vietnam often produces unnatural phrasing, overly aggressive ad tone, and missed native trust signals (closeup texture, real room lighting, clear Vietnamese price/size context).
- **Recommended Action:** Manually log 10 high-performing Vietnamese Shopee Video affiliate clips across 2–3 target categories (structural timings only; no scraping or copying) before finalizing script templates.

### G8 — Missing Practical Vietnamese TTS & Audio Options
- **Severity:** Medium
- **Original Claim (`MODEL_COMPARISON.md`, `COST_ANALYSIS.md`):** Evaluates only human narration + local `Whisper` vs. `Google Cloud TTS (Chirp 3 HD)` at $30/1M characters.
- **Independent Finding:** Misses three highly relevant options for Vietnamese affiliate production:
  1. **`VieNeu-TTS` (v3 Turbo, Apache-2.0):** Runs on CPU or GPU locally, supports 48 kHz audio, instant voice cloning from 3–5 s consented audio, emotion tags, and **English–Vietnamese code-switching** (critical for reading English brand names, model codes, and Shopee terms naturally).
  2. **`F5-TTS` Vietnamese fine-tunes (`Vi-F5-TTS` / `F5-TTS-Vietnamese`):** Open-source natural Vietnamese prosody (requires checking specific fine-tune weights license).
  3. **Microsoft Azure Neural TTS Free Tier (`F0`):** 500,000 characters/month free for standard/neural voices (`vi-VN-HoaiMyNeural`, `vi-VN-NamMinhNeural`), covering ~1,000 short scripts/month at zero cost.
- **Supporting Source:** `pnnbao97/VieNeu-TTS` (GitHub/PyPI, Apache-2.0); `F5-TTS` Vietnamese repos; Azure AI Speech pricing & Vietnamese neural voices.
- **Confidence Level:** High.
- **Business or Technical Impact:** Gives the solo operator a free, repeatable, script-to-audio pipeline for testing multiple hooks without recording every take manually (noting Shopee AI audio disclosure rules still apply when synthetic voices are used).
- **Recommended Action:** Benchmark `VieNeu-TTS` (CPU local) and Azure `vi-VN` voices alongside human recording in Phase 2 Track A, verifying pronunciation of Vietnamese tones, prices, and English brand names.

### G9 — Under-Explored Google AI Pro Surfaces (`Whisk`, `Google Vids`, `Nano Banana 2.1`)
- **Severity:** Medium
- **Original Claim (`COST_ANALYSIS.md`, `MODEL_COMPARISON.md`):** Focuses Google AI Pro analysis almost exclusively on Flow credits and Antigravity quotas.
- **Independent Finding:** Google AI Pro also includes `Google Whisk` (subject/scene/style mixing for consistent visual keyframes), `Google Vids`, and expanded interactive `Nano Banana 2.1` usage inside Gemini—none of which consume the 1,000 monthly Flow video credits when generating still reference frames or concept boards.
- **Supporting Source:** Google AI Pro subscription documentation (`google.com`); Google Whisk & Nano Banana 2.1 documentation.
- **Confidence Level:** High.
- **Business or Technical Impact:** Using `Whisk` / `Nano Banana 2.1` to lock character + product keyframes *before* generating video reduces wasted Flow video credits.
- **Recommended Action:** Incorporate interactive `Nano Banana 2.1` / `Whisk` keyframe preparation ahead of any Flow I2V attempt.

### G10 — Unspecified Shopee Video Mobile Safe-Zone Geometry & CapCut Trade-offs
- **Severity:** Medium
- **Original Claim (`CREATIVE_STYLE_GUIDE.md`, `VIDEO_QUALITY_RUBRIC.md`):** Advises checking "Shopee UI safe areas" on a phone, and recommends Shotcut or FFmpeg.
- **Independent Finding:** No concrete 1080×1920 pixel bounding box (top status/search area, right-edge like/comment/share column, bottom caption + anchored orange shopping-cart widget) is defined for automated `libass` / FFmpeg subtitle placement. Additionally, Phase 1 ignores **CapCut**, which is widely used by Vietnamese affiliate creators for fast Vietnamese auto-captions—though CapCut's built-in trending music library carries commercial licensing restrictions for e-commerce/business use unless cleared.
- **Supporting Source:** `CREATIVE_STYLE_GUIDE.md`; CapCut commercial audio licensing terms; Shopee Video mobile UI overlay behavior.
- **Confidence Level:** Medium (exact Shopee UI overlay pixel offsets vary slightly by device aspect ratio and app version and must be measured on the target phone).
- **Business or Technical Impact:** Without explicit safe margins in FFmpeg/Shotcut templates, burned-in captions collide with the Shopee product cart button.
- **Recommended Action:** Capture one reference screenshot on the operator's actual Shopee Vietnam mobile app to measure exact safe-zone coordinates before encoding `libass` subtitle templates.

### G11 — Unverified Eligibility of Synthetic-Only AI Videos & `remotion-dev/skills` License Gap
- **Severity:** High (Policy) / Medium (Licensing)
- **Original Claim (`SHOPEE_COMPLIANCE.md`, `SKILL_AUDIT.md`):** Notes `remotion-dev/skills` has no verified root license grant; notes Shopee AI labeling and quality rules do not explicitly settle mixed-media try-on or synthetic-only edge cases.
- **Independent Finding:** Confirmed that `remotion-dev/skills` indeed lacks a root `LICENSE` file on GitHub. On the policy side, while Shopee explicitly permits labeled AI videos in general, the **Affiliate commission / cart-eligibility boundary** for a 100% AI-generated video (zero physical product footage) vs. a hybrid video (real physical footage + AI scene) remains an interpretation gap rather than an explicit written whitelist—though Quality Guide `177021` ("the real item must appear") strongly disfavors 100% synthetic product videos.
- **Supporting Source:** `github.com/remotion-dev/skills`; Shopee Quality Guide & AI Content Rules (`help.shopee.vn`).
- **Confidence Level:** High (missing license); Medium (untested moderation edge cases).
- **Recommended Action:** Keep `remotion-dev/skills` deferred; treat physical real-product footage as mandatory in all commercial cuts until Shopee explicitly clarifies synthetic-only affiliate eligibility.
