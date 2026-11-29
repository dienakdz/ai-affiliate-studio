# Alternative Solutions and Architectural Simplifications

**Date:** 2026-11-29  
**Purpose:** Propose practical, hardware-compatible, commercially clean, and unit-economically sound alternatives to Phase 1 recommendations.

---

## 1. Workflow Strategy Comparison (MVP Feasibility)

Phase 1 evaluates real footage vs. hybrid vs. AI generation primarily through compliance and quality lenses. Adding **local hardware reality (CPU-only)**, **Shopee Vietnam commission unit economics**, and **Flow watermark constraints** yields the following comparison:

| Workflow Option | Quality & Realism | API / Tool Cost per 20 s Video | Operator Effort | Automation Feasibility | Shopee VN Compliance | MVP Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Real Footage + Automated Editing** (Phone clips + deterministic FFmpeg/Shotcut + human or `VieNeu-TTS` voice) | **Highest** (exact SKU, authentic hands/light/texture) | **~\$0.00** (existing phone + local `FFmpeg` + human/`VieNeu-TTS`) | Low–Medium (5–10 min capture; <2 min script/render) | **High** (script, TTS, captions, trim/concat, safe-zone check) | **Fully Compliant** (no AI watermark risk; no AI label needed if real audio/video, or clear AI audio label if TTS used) | **PRIMARY MVP PATH** |
| **2. Hybrid (Real Product Proof + Labeled AI Scene/Styling Insert)** | High (if AI insert <20–30% and geometry-safe) | **\$0** (still inserts via `Nano Banana 2.1`/`Whisk`) or **\$0.30–\$1.50** (clean paid I2V clip) | Medium–High (capture + prompt/QC + disclosure) | Medium (visual QA still manual) | **Compliant if:** no Flow watermark, native AI label enabled, real SKU anchors video | **PHASE 2B EXPANSION** (after real-footage baseline converts) |
| **3. Product Images + AI-Generated Video Only** (I2V / VTON without physical sample) | Medium–Low (product geometry/text drift; robotic hands) | **\$1.50–\$5.00+** per video (assuming 33–50% clip acceptance) | High (heavy prompt tuning & multi-attempt QA) | Medium–Low (high rejection rate) | **High Risk** (Quality Guide expects real item; Flow VN watermark risk; drift violates SKU match) | **NOT RECOMMENDED FOR MVP** |
| **4. Fully Synthetic AI UGC / AI Avatar Video** | Low–Medium (uncanny lip-sync, stiff Vietnamese prosody) | **\$3.00–\$15.00+** per video | High (QA + compliance review) | High technically, low acceptance | **Critical Risk** (simulated personal experience & mass-reused AI avatars explicitly penalized) | **REJECT** |

### Why "Real Footage + Automated Editing" Beats Phase 1's Framing for MVP
Phase 1 (`ROADMAP.md`) treats filming the physical product as a mere "control arm" against an AI arm, and burdens both arms with 6 ledger files and blind two-reviewer scoring. For a solo operator on Shopee Vietnam:
- **Real footage solves the hardest AI problems for free:** 100% SKU identity, exact Vietnamese packaging text, natural hand physics, zero Flow watermark, and zero per-second GPU/API burn.
- **Where AI creates immediate, risk-free ROI in MVP:**
  1. **Product & Hook Intelligence:** Using Codex / Antigravity to convert verified SKU facts and buyer FAQs into 3–5 Vietnamese hook/script variations in seconds.
  2. **Automated Voice & Captioning (Optional):** Using human recording or local `VieNeu-TTS` (Apache-2.0, CPU-capable) + `FFmpeg`/`libass` to generate consistent vertical cuts with Shopee safe-zone subtitles.
  3. **Automated Assembly & Technical QA:** Using a single deterministic script (`FFmpeg` + `ffprobe`) to normalize vertical 1080×1920 H.264/AAC, mix audio loudness (`loudnorm`), burn/attach UTF-8 Vietnamese captions, and verify duration (>6 s), static ratio, and stream integrity.

---

## 2. Better Technical Alternatives Missed or Under-Weighted in Phase 1

### A. Product & Affiliate Metadata: Official GraphQL API Instead of Pure Manual Entry
- **Phase 1 Proposal:** Purely manual evidence packet; deferred official APIs after seeing 403/503 on general developer docs.
- **Superior Alternative:** Authenticate directly with the operator's approved account on **`https://open-api.affiliate.shopee.vn/graphql`** (`productOfferV2`, `generateShortLink`, `conversionReport`).
  - **What it solves legally:** Automates SKU lookup, live price, commission rate, XTRA commission visibility, tracking `offerLink` generation, and order/commission ROI attribution (`conversionReport`).
  - **What remains manual/seller-sourced:** Full product specifications, variant details, and customer review insights (because `productOfferV2` does not expose full descriptions or reviews).
  - **Confidence & Impact:** High confidence; eliminates manual link errors and lets future Phase 3 work measure actual commission earned per video against production cost.

### B. Virtual Try-On & Fashion Styling: Generalist Multi-Reference Stills Before Specialized VTON
- **Phase 1 Proposal:** Evaluates local `FASHN VTON v1.5` (blocked by missing NVIDIA GPU + noncommercial `fashn-human-parser` SegFormer license) vs. hosted `FASHN v1.6` / `Bria`.
- **Superior Alternative (Tiered):**
  1. **Tier 0 (Zero Extra Spend, No CUDA Needed):** Test **`Nano Banana 2.1`** (via Gemini App in Google AI Pro, supporting up to 14 reference images + character consistency) + **`Google Whisk`** (subject/scene/style lock) and **`GPT Image 2.6`** (via ChatGPT Plus) on 2–3 Vietnamese fashion items using a consented adult photo + flat-lay/detail shots. Evaluate strictly for stripe/pattern/logo/cut preservation.
  2. **Tier 1 (Approved Low-Cost Commercial Benchmark, \$7.50 minimum):** If generalist models drift on garment prints/fit, run a small approved benchmark on **hosted `FASHN v1.6`** (\$0.075/credit, \$7.50 minimum = 100 outputs, explicit commercial license + automated asset deletion) or **`Bria Virtual Try-On`** (\$0.032/image) rather than debugging `fashn-human-parser` replacements on non-existent local GPUs.
  3. **Compliance Rule:** Never treat a still VTON output alone as a Shopee fashion video (Quality Guide penalizes >20% static slideshows and expects real product appearance). Always pair with real garment clips and clear Vietnamese illustration disclosure ("Minh họa phối đồ bằng AI") + native Shopee AI toggle.

### C. Vietnamese Speech & Narration: `VieNeu-TTS` / Azure Free Tier Over Google Cloud Chirp 3 HD
- **Phase 1 Proposal:** Human speaker or Google Cloud TTS Chirp 3 HD (\$30 / 1M chars).
- **Superior Alternative:**
  1. **Primary (Highest Trust, Zero AI Disclosure Burden):** Real Vietnamese voiceover recorded on smartphone/mic (or existing real-video audio).
  2. **Zero-Cost Local AI Alternative:** **`VieNeu-TTS` (v3 Turbo, Apache-2.0)** — runs locally on CPU (`pip install vieneu`), supports English–Vietnamese code-switching (essential for brand/model names), 48 kHz output, and instant cloning from 3–5 s of consented operator voice.
  3. **Zero-Cost Cloud Alternative:** **Microsoft Azure Neural TTS Free Tier (`F0`)** — 500,000 free characters/month with natural `vi-VN-HoaiMyNeural` / `vi-VN-NamMinhNeural` voices (note: requires Azure account and enabling Shopee AI audio disclosure when used).

### D. Post-Production & Editing: Deterministic FFmpeg Pipeline vs. Heavy Renderers or Complex Governance
- **Phase 1 Proposal:** Desktop editor (Shotcut) → later FFmpeg → evaluate Remotion/HyperFrames/n8n; plus 6 separate Markdown/CSV ledger records and 2 blind reviewers.
- **Superior Alternative:**
  1. **Solo-Operator MVP Governance:** Replace 6 ledgers and 2 blind reviewers with **one lightweight `job.json` (or `job.md`) per SKU** containing: (a) verified SKU URL & key facts, (b) consent/AI-use flags, (c) approved Vietnamese script + timed captions, and (d) pre-publish phone check (safe-zone + SKU match + AI toggle reminder).
  2. **Rendering Engine:** Skip Remotion (dual-license risk + no root license on `remotion-dev/skills`) and HyperFrames (Chrome+Node overhead) completely for MVP. Combine:
     - **CapCut Desktop (Optional manual fast-cut)** *only* with local cleared audio/music (never unverified CapCut commercial songs), **OR**
     - **Shotcut (GPLv3) / Direct `FFmpeg` + `libass` script** parameterized with measured **Shopee Vietnam 1080×1920 UI safe zones** (keeping burned-in captions inside `x: 60..900`, `y: 1200..1520`—pending direct phone screenshot calibration—to avoid the right-side action bar and bottom shopping-cart overlay).

### E. Agent Skills Architecture: Minimal Project-Local Skills Over Third-Party Bundles
- **Phase 1 Proposal:** Audit 9 external repos; defer custom skills until after multiple manual runs.
- **Superior Alternative:** Reject all third-party marketing/video skill bundles (`vargHQ`, `SupercmoHQ`, `coreyhaines31`, `remotion-dev/skills`) permanently—they are US-DTC/SaaS-oriented, vendor-locked, or license-ambiguous. Instead, design **3 focused project-local skills** under `.agents/skills/` (only built when entering implementation after Phase 2 approval):
  1. **`shopee-vn-evidence-brief`**: Converts verified SKU specs + buyer FAQs + optional `productOfferV2` JSON into a source-cited Vietnamese script & shot list (zero invented reviews).
  2. **`ffmpeg-shopee-vertical`**: Generates deterministic `FFmpeg` + `libass` assembly commands with loudness normalization, 1080×1920 vertical framing, and calibrated Shopee UI safe-zone captions.
  3. **`shopee-vn-release-qa`**: Checks duration (>6 s), static-frame ratio (<20%), audio levels, Vietnamese diacritics, SKU-match checklist, AI disclosure requirement (Law 134/2025/QH15 + Shopee toggle), and watermark absence.

---

## 3. Revised Minimal MVP Stack Summary

| Layer | Phase 1 Proposal | Recommended Alternative (CPU-Compatible, \$0 Incremental Spend) |
| :--- | :--- | :--- |
| **Product Data** | Manual evidence packet only | Manual/Seller packet + `productOfferV2` / `generateShortLink` GraphQL check |
| **Script & Strategy** | Codex / Antigravity | Codex / Antigravity using Vietnamese Shopee-native hooks (after 10-video VN benchmark) |
| **Visual Capture** | Real footage + Flow AI test (blocked by VN watermark) | Real smartphone footage primary; optional still styling/background tests via `Nano Banana 2.1` / `Whisk` / `GPT Image 2.6` |
| **Virtual Try-On** | Local `FASHN v1.5` (unusable on CPU + SegFormer NC) or hosted API | Zero-cost `Nano Banana 2.1` / `Whisk` benchmark first → hosted `FASHN v1.6` (\$7.50 min) if approved & needed |
| **Voiceover** | Real speaker or Google Cloud TTS (\$30/1M) | Real speaker primary; `VieNeu-TTS` (Apache-2.0 CPU) or Azure `vi-VN` F0 free tier for rapid variants |
| **Assembly & QA** | Shotcut + 6 ledgers + 2 blind reviewers | Shotcut or deterministic `FFmpeg`/`libass` + 1-file `job` checklist + phone preview |
