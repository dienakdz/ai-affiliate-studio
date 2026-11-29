# Go / No-Go Assessment and Validation Gates

**Assessment Date:** 2026-11-29  
**Decision:** **CONDITIONAL GO** (with track-level differentiation)

---

## Overall Recommendation

**Proceed with a Conditional Go**—**DO NOT** approve full application development, paid video/VTON API budgets, or local GPU dependencies yet. Instead, authorize a **lean, zero-incremental-spend Proof of Concept** focused on **Real-Footage + Automated Editing/Vietnamese Scripting**, while holding **AI-Generated Video Release** and **Commercial Virtual Try-On** behind explicit validation gates.

| Track / Scope | Verdict | Rationale |
| :--- | :--- | :--- |
| **Track 1: Real Physical Product + AI Scripting + Automated Local Assembly (FFmpeg / Shotcut)** | **GO (Lean POC)** | 100% Shopee VN compliant, runs on existing Intel Iris Plus CPU workstation + smartphone, \$0 API spend, zero AI watermark risk, unit-economically positive even on low-AOV SKUs. |
| **Track 2: Hybrid Physical Product + Short AI Video Insert (Google Flow)** | **CONDITIONAL GO (Internal Only)** | Google Flow adds a **visible watermark in Vietnam** (below Ultra) and retires `Omni 1.1` / `Veo 3.1 Fast` / `Veo 3.1 Quality` on **2026-12-05**. Useful only for internal motion/conversion R&D until watermark acceptability on Shopee or a paid non-watermarked API is cleared. |
| **Track 3: Fashion Virtual Try-On (Track B)** | **CONDITIONAL GO (Benchmark First)** | Local `FASHN VTON v1.5` is blocked by **zero NVIDIA GPU** + **noncommercial `fashn-human-parser` (SegFormer)**. Must first benchmark zero-cost `Nano Banana 2.1` / `Whisk` / `GPT Image 2.6` against real garments, then evaluate a capped \$7.50 `FASHN v1.6` or `Bria` trial only if generalist models fail garment parity. |
| **Track 4: Fully Synthetic AI Product / AI Avatar Videos (No Real Product Footage)** | **NO-GO** | High risk of SKU-match failure, product geometry drift, simulated personal-experience violations, and cart/commission removal on Shopee Vietnam; negative unit economics on typical affiliate tickets. |
| **Track 5: Full Web Application / Remotion / HyperFrames / Third-Party Skill Bundles** | **NO-GO (Deferred)** | Premature complexity before measuring operator bottlenecks, `productOfferV2` access, and actual affiliate conversion lift. |

---

## Critical & High Findings Summary Requiring Action

| Finding | Severity | Confidence | Business / Technical Impact | Required Action |
| :--- | :--- | :--- | :--- | :--- |
| **Local workstation lacks NVIDIA GPU** (Intel i7-1065G7, Iris Plus Graphics) | **Critical** | High | Local `Wan2.2`, `HunyuanVideo 1.5`, `LTX-2.5`, and local `FASHN v1.5` cannot execute locally. | Drop local CUDA models from Phase 2 baseline; use CPU tools (`FFmpeg`, `VieNeu-TTS`) + cloud consumer/API tools. |
| **Google Flow Vietnam visible watermark + 2026-12-05 retirements** | **Critical** | High | Flow clips carry visible VN watermarks (below Ultra), conflicting with Shopee's watermark/originality rules; `Omni 1.1` / `Veo 3.1 Fast/Quality` retire Dec 5, 2026. | Keep Flow internal-only; test `Omni 1.2` / `Veo 3.1 Lite` only as R&D unless Shopee confirms Flow watermarks are acceptable or a clean paid API is budgeted. |
| **Paid AI video unit economics vs. low-AOV Shopee commissions** | **Critical** | High | At 20–33% acceptance, 3 AI clips cost \$2.50–\$15/video—often exceeding commission on 100k–250k VND SKUs. | Restrict paid AI video APIs to high-ticket/high-commission SKUs; anchor MVP ROI on real footage. |
| **Shopee Affiliate Open API (`productOfferV2`, `conversionReport`) & `v2.video.*` scope** | **High** | High / Med | Legal GraphQL metadata/link/ROI tracking was overlooked; `v2.video.*` individual affiliate eligibility remains unverified. | Inspect `affiliate.shopee.vn/open_api/list` with the operator's real account before building manual-only or upload workflows. |
| **Generalist VTON (`Nano Banana 2.1`, `Whisk`, `Images 2.6`) untested vs. `FASHN`** | **High** | High | Already-paid subscriptions may achieve acceptable fashion styling stills at \$0 extra cost without CUDA or SegFormer blockers. | Benchmark `Nano Banana 2.1` + `Whisk` on 3 real garments before paying for `FASHN v1.6` or `Bria`. |
| **Overengineered Phase 1 POC governance** (6 ledgers, 2 blind reviewers) | **High** | High | Heavy administrative overhead slows a solo operator from shipping and testing real Shopee Video posts. | Simplify to a 1-file per-SKU checklist (`job.md`/`job.json`) + phone playback QA. |
| **Zero Vietnamese Shopee Video native references & undefined UI safe zones** | **High** | High | English Varg clips (one with distorted product shape) risk poor VN conversion and occluded subtitles. | Log 10 real VN Shopee affiliate videos and measure 1080×1920 safe zones from a phone screenshot. |

---

## Assumptions That Must Be Validated Before Proceeding

Before approving any software installation (`FFmpeg`, `Shotcut`, `VieNeu-TTS`), paid API budget, or application build, validate these seven assumptions:

1. **Shopee Account & API Entitlement (Owner: Operator):**
   - Confirm the operator's Shopee Vietnam Affiliate account is active, KYC-verified, and authorized to attach Shopee Video shopping carts and toggle **"Video tạo bởi AI."**
   - Log into `affiliate.shopee.vn/open_api/list` to verify whether `productOfferV2`, `generateShortLink`, and `conversionReport` GraphQL credentials are available to the account (and whether `open.shopee.com` `v2.video.*` is restricted to sellers/partners or open to individual affiliates).
2. **Flow Visible Watermark & AI-Toggle Moderation Behavior (Owner: Operator + Compliance Check):**
   - Confirm via Shopee Creator Support or a low-risk compliant test whether a short hybrid insert carrying Google Flow's Vietnam visible watermark triggers watermark moderation penalties even when the **"Video tạo bởi AI"** toggle is enabled.
3. **Shopee Mobile UI Safe-Zone Pixels (Owner: Operator):**
   - Capture one 1080×1920 screenshot of a live Shopee Video Vietnam post on the target smartphone to record exact safe margins avoiding the right-side action icons and bottom product cart / caption area.
4. **Target Product Unit Economics (Owner: Operator):**
   - Select 2 initial pilot SKUs (1 physical product + 1 fashion garment) and verify real commission payout per order (VND) so generation/editing budget ceilings are grounded in positive ROI.
5. **Vietnamese Voice & Caption Acceptability (Owner: Operator):**
   - Compare 1 operator smartphone voiceover against 1 `VieNeu-TTS` (Apache-2.0 CPU) or Azure `vi-VN` sample on a 20-second script to verify naturalness, brand/SKU code-switching, and tone accuracy.
6. **Generalist vs. Specialized VTON Garment Fidelity (Owner: Operator + Researcher):**
   - Test `Nano Banana 2.1` / `Google Whisk` / `GPT Image 2.6` (using consented adult photo + 1 real garment's flat-lay & detail shots) to measure whether stripes, logos, buttons, and cut remain faithful enough for illustrative styling inserts—or whether a \$7.50 `FASHN v1.6` / `Bria` paid benchmark is justified.
7. **Deterministic Local Assembly Speedup (Owner: Researcher / Developer — post-approval):**
   - After 2–3 manual cuts validate the creative structure, verify that installing `FFmpeg` (and optionally `VieNeu-TTS`) cuts repeatable editing/captioning time cleanly on the Intel i7-1065G7 CPU workstation.

---

## Recommended Next Step (Pending User Approval)

Upon user approval of the simplified MVP direction, execute a **1-Week Lean Validation Sprint** (zero paid APIs, zero third-party skill installs):
1. Operator validates Assumptions #1–#4 (Shopee Affiliate dashboard/API check, phone UI safe-zone screenshot, 10 native VN Shopee reference logs, 2 pilot SKU packets).
2. Request explicit approval to install **only `FFmpeg`** (plus optionally `Shotcut` or `VieNeu-TTS` if AI voice testing is desired) to validate deterministic 1080×1920 vertical assembly + Vietnamese `libass` captions on real phone footage.
3. Run the zero-cost `Nano Banana 2.1` / `Whisk` still try-on benchmark for the fashion SKU and compare side-by-side against real garment footage before deciding on any paid VTON or video API spend.
