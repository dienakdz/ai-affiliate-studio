# Independent Review of Phase 1 Research and Discovery

**Review Date:** 2026-11-29  
**Scope:** Independent technical, strategic, legal, and cost audit of all Phase 1 deliverables (`README.md`, `AGENTS.md`, `docs/*`, `research/*`, `references/*`).  
**Reviewer Role:** Independent Senior AI Researcher, AI Agent Architect, E-commerce Content Strategist, and Technical Auditor.

---

## Executive Summary

Phase 1 (authored via Codex) establishes an unusually disciplined, compliance-first foundation. Most core legal, platform, and licensing claims—including Vietnam's AI Law No. 134/2025/QH15, Decree No. 142/2026/ND-CP, Advertising Law amendments (No. 75/2025/QH15), Personal Data Protection Law (No. 91/2025/QH15), Shopee's mandatory AI disclosure rule effective 2026-09-23, OpenAI Sora's 2026 discontinuation, Google Flow's upcoming 2026-12-05 model retirements, and the noncommercial NVIDIA SegFormer license embedded inside `fashn-human-parser`—**hold up under independent verification**.

However, independent verification uncovered **Critical** and **High** blind spots that undermine the practical execution of Phase 1's recommendations:

1. **Critical Hardware-to-Architecture Mismatch:** The active workstation runs an Intel Core i7-1065G7 CPU with Intel Iris Plus Graphics (zero CUDA VRAM). Phase 1 dedicates extensive analysis to local CUDA models (`Wan2.2 TI2V-5B`, `HunyuanVideo 1.5`, `LTX-2.5`, local GPU `FASHN VTON v1.5`) while under-evaluating zero-additional-cost cloud consumer capabilities already included in the user's subscriptions (`Nano Banana 2.1` multi-reference editing, `Google Whisk`, `GPT Image 2.6`, `Google Vids`).
2. **Critical Platform Watermark & Model-Retirement Collision:** Phase 1 notes that Google Flow applies a visible watermark in Vietnam (below Ultra) and retires `Omni 1.1`, `Veo 3.1 Fast`, and `Veo 3.1 Quality` on **2026-12-05** (six days away), yet still recommends Flow as the primary experimental AI video path without resolving how a visible third-party AI watermark affects Shopee distribution or cart eligibility.
3. **High API & Integration Blind Spots on Shopee:** Phase 1 dismisses Shopee programmatic integration based on HTTP 403/503 checks on general portal pages, overlooking the documented **Shopee Affiliate Open API** (`https://open-api.affiliate.shopee.vn/graphql`, supporting `productOfferV2`, `generateShortLink`, and `conversionReport`) and Shopee Open Platform's `v2.media.*` / `v2.video.*` endpoints (while failing to verify whether `v2.video.*` OAuth scopes extend to individual Vietnamese affiliate accounts versus registered sellers/partners).
4. **High Process Overengineering for a Solo MVP:** Phase 1 proposes six file-contract ledgers, blind two-reviewer scoring, and a 24-point rubric before validating whether a single real-footage video or hybrid cut earns affiliate commissions on Shopee Vietnam.
5. **High Gaps in Virtual Try-On & Vietnamese Production Tooling:** Phase 1 omits general-purpose multi-reference image models (`Nano Banana 2.1` with up to 14 reference images; `GPT Image 2.6`) as zero-extra-cost VTON comparators, leaves DWPose/YOLOX licensing unverified, and omits practical Vietnamese speech/editing options (`VieNeu-TTS` Apache-2.0, `F5-TTS` Vietnamese checkpoints, Azure Neural TTS free tier, CapCut safe-zone/licensing realities).

---

## Detailed Findings by Domain

### A. Shopee Video Compliance & Automation

#### Finding A1 — Shopee AI Labeling vs. Physical Product Requirement
- **Severity:** High
- **Original Claim (`SHOPEE_COMPLIANCE.md`, `RESEARCH.md`):** Shopee requires activating the native "Video tạo bởi AI" toggle for AI-generated or substantively AI-edited videos (deletion rule from 2026-09-23), expects the real product to appear (`177021`), and prohibits misleading AI demos, fake reviews, and simulated personal use.
- **Independent Finding:** **Verified and expanded.** Shopee Help Center guidance (grounded in Law No. 134/2025/QH15 Art. 11) confirms that Shopee does **not** ban AI content outright, provided the creator enables the native **"Video tạo bởi AI"** toggle (failure triggers automated scanning and deletion from 2026-09-23). However, independent verification found an additional explicit restriction missed in Phase 1: Shopee prohibits **spamming templated AI videos or reusing the same AI avatar/template in bulk across multiple accounts**, and strips product carts or affiliate commissions when the video content does not match the tagged SKU, exaggerates features, uses >20% static imagery/slideshows (Quality Guide priority threshold) or >50% static imagery (Moderation threshold), or contains third-party platform watermarks.
- **Supporting Source:** Shopee Vietnam Help Center (`help.shopee.vn` — AI content & labeling policy effective 2026-09-23; Video Quality Guide; Shopee Video Community Standards & Moderation); Law No. 134/2025/QH15 Art. 11; Decree No. 142/2026/ND-CP Art. 18.
- **Confidence Level:** High.
- **Business or Technical Impact:** Fully AI-generated product videos (with zero real footage) face dual rejection risk: (1) geometric/logo/texture drift triggers "product mismatch" or "misleading representation," risking cart removal or content violation points; (2) repetitive AI avatar templates risk spam enforcement. Hybrid videos (real physical product proof + clearly labeled AI styling/scene insert) are materially safer, **provided** the AI tool does not inject a third-party watermark.
- **Recommended Action:** Mandate real physical product footage as the anchor of every commercial video. Treat fully synthetic product videos and synthetic personal-experience UGC as non-releasable unless an explicit small-scale compliance test proves otherwise.

#### Finding A2 — Virtual Try-On Synthetic-Only Viability
- **Severity:** High
- **Original Claim (`SHOPEE_COMPLIANCE.md`, `ROADMAP.md`):** Keep fashion on a separate track; combine a labeled AI styling insert with genuine front/side/detail garment footage and refer buyers to the official size chart.
- **Independent Finding:** **Confirmed, with sharper commercial risk framing.** No published Shopee Vietnam policy explicitly bans AI virtual try-on, nor explicitly approves synthetic-only VTON for affiliate commissions. However, Shopee's cart-matching and anti-misleading rules penalize inaccurate representation of fit, fabric drape, color, or texture. Synthetic-only VTON without real garment video leaves no proof that the physical SKU matches the generated fit—creating high return/dispute and cart-removal risk.
- **Supporting Source:** Shopee Video Quality Standards & Affiliate cart-matching rules (`help.shopee.vn`).
- **Confidence Level:** High (on policy principles); Medium (on borderline moderation enforcement, which is unpublished).
- **Business or Technical Impact:** Relying on VTON-only video for fashion affiliate posts risks losing commissions or getting the shopping cart removed.
- **Recommended Action:** Never publish synthetic-only VTON videos. If VTON is used at all, use it strictly as a clearly labeled short styling illustration ("Minh họa phối đồ bằng AI" + native Shopee AI toggle) paired with real on-hanger/close-up/on-body clips of the physical garment.

#### Finding A3 — Shopee Official APIs Missed / Under-Evaluated
- **Severity:** High
- **Original Claim (`SHOPEE_COMPLIANCE.md`):** Shopee Video terms ban scripts/bots for scraping, interaction, and upload; general Shopee Open Platform returned HTTP 403 and PPP/KOL docs returned 503; Affiliate API Explorer only showed a `product-offer` query in an indexed view.
- **Independent Finding:** **Partially inaccurate / incomplete.** While unauthorized scraping, browser bots, and auto-upload scripts on Shopee Video are indeed strictly prohibited, Shopee operates **two distinct official API surfaces**:
  1. **Shopee Affiliate Open API (`https://open-api.affiliate.shopee.vn/graphql`):** Uses HMAC-SHA256 authentication (`app_id` + `secret_key` from `affiliate.shopee.vn/open_api/list`) and exposes `productOfferV2` (product ID, shop info, `imageUrl`, `price`, `soldCount`, `ratingStar`, `commissionRate`, `commission`, `productLink`, `offerLink`), `generateShortLink`, and `conversionReport`. Crucially, `productOfferV2` does **not** return full product descriptions or customer review text—meaning product-claim verification and review mining still cannot rely solely on this API.
  2. **Shopee Open Platform Video APIs (`v2.media.init_video_upload`, `v2.media.upload_video_part`, `v2.media.complete_video_upload`, `v2.video.edit_video_info`, `v2.video.post_video`):** These endpoints accept `user_id` or `shop_id` with `partner_id` OAuth, **not** just seller endpoints. However, partner app registration and OAuth eligibility for individual Vietnamese affiliates (versus registered ISVs, MCNs, or sellers) remain unverified.
- **Supporting Source:** Shopee Affiliate Open API GraphQL documentation (`open-api.affiliate.shopee.vn/graphql`, `affiliate.shopee.vn/open_api/list`); Shopee Open Platform v2 documentation (`v2.media.*`, `v2.video.*`).
- **Confidence Level:** High (existence and schema of endpoints); Medium (individual Vietnamese affiliate eligibility for `v2.video.*`).
- **Business or Technical Impact:** Phase 1 treats all URL/link ingestion as purely manual. In reality, an approved Affiliate account can legally fetch structured pricing, commission rates, thumbnail URLs, and short links via GraphQL—eliminating manual copy-paste for SKU metadata and commission tracking—while still requiring manual/seller evidence for specs and reviews.
- **Recommended Action:** Keep manual operator UI upload for Phase 2 MVP, but inspect `affiliate.shopee.vn/open_api/list` directly using the operator's actual Shopee Affiliate account to verify API key issuance and `productOfferV2` access.

---

### B. Subscription Capabilities & Hardware Reality

#### Finding B1 — ChatGPT Plus, Codex, Google AI Pro, and Antigravity Boundaries
- **Severity:** Medium
- **Original Claim (`COST_ANALYSIS.md`, `MODEL_COMPARISON.md`):** ChatGPT Plus and Codex share consumer plans separate from OpenAI Platform API; Google AI Pro includes 1,000 monthly Flow credits + 50/day refresh; Antigravity has baseline quotas and separate overage AI credits.
- **Independent Finding:** **Verified with important clarifications.**
  - **ChatGPT Plus + Codex:** Confirmed that ChatGPT Plus and Codex share a **unified token-based rolling allowance**; heavy Codex coding sessions deplete ChatGPT Plus capacity, and neither includes OpenAI Platform API billing (`gpt-image-2.6-sunburst` / `gpt-image-2.6-flare` API costs $5/1M text in, $8/1M image in, $30/1M image out).
  - **Google AI Pro + Antigravity:** Confirmed that Antigravity rides on Google AI Pro's **5-hour rolling quota + weekly cap** (with access to Gemini 4 Hydrogen/Neon/Carbon/Argon and partner models; higher thinking tiers like `high`/`xhigh` consume quota significantly faster).
  - **Google AI Pro Creative Ecosystem (Missed Potential):** Phase 1 focuses almost exclusively on Google Flow while under-evaluating **Gemini App (`Nano Banana 2.1`)**, **Google Whisk** (subject + scene + style blending for character/product consistency), and **Google Vids**, all part of the Google AI Pro ecosystem and usable interactively at zero extra API cost.
- **Supporting Source:** OpenAI Help Center (ChatGPT & Codex shared limits; API billing separation; Images 2.6 pricing); Google Antigravity Docs & Plans (`antigravity.google/docs/plans`); Google AI Pro & Flow documentation (`support.google.com/flow/answer/16526234`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Phase 1 overlooks free interactive visual experimentation inside Google AI Pro (Gemini App Nano Banana 2.1 + Whisk) and ChatGPT Plus (Images 2.6) before spending Flow video credits.
- **Recommended Action:** Use Antigravity/Codex for text/evidence/FFmpeg scripting, use interactive Nano Banana 2.1 / Whisk / Images 2.6 for still-image experiments, and reserve Flow credits strictly for motion tests after still references pass.

#### Finding B2 — Google Flow Vietnam Visible Watermark & 2026-12-05 Model Retirements
- **Severity:** Critical
- **Original Claim (`MODEL_COMPARISON.md`, `TECHNOLOGY_DECISIONS.md`):** Flow exposes Omni 1.2 and Veo 3.1 Lite; Fast, Quality, and Omni 1.1 retire on 2026-12-05; Vietnam accounts below Ultra receive a visible watermark, so Flow outputs stay internal pending clarification.
- **Independent Finding:** **Verified.** Google Flow's documentation (`answer/16353333`) confirms visible watermarks are applied in specific jurisdictions including **Vietnam, India, and South Korea** unless on an exempted Ultra tier, alongside invisible **SynthID** and C2PA metadata. Furthermore, `Omni 1.1`, `Veo 3.1 Fast`, and `Veo 3.1 Quality` retire on **2026-12-05**. This creates an architectural contradiction in Phase 1: Phase 1 selects Flow as the primary zero-extra-cost video generator for POC, yet admits Flow clips **cannot** safely be published on Shopee Video Vietnam until watermark handling is clarified (and Shopee rules penalize third-party logos/watermarks).
- **Supporting Source:** Google Flow Help (`support.google.com/flow/answer/16353333`, `answer/16526234`); Shopee Video Quality & Moderation guidelines (`help.shopee.vn`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Even if POC Track A/B succeeds visually in Flow, the resulting clips may be unpublishable on Shopee Vietnam without either (a) paying for a non-watermarked API/subscription (Veo 3.1 Lite on Vertex/Cloud at $0.05/s, Omni 1.2 Flash API at ~$0.07/s, Kling/Runway API, or Google AI Ultra), or (b) cropping/avoiding Flow entirely—noting that cropping off a vendor watermark may violate provider ToS and still leaves SynthID.
- **Recommended Action:** Treat Google Flow strictly as a **research prototyping sandbox**, never as a production path, unless Shopee confirms in practice that Flow's visible watermark does not trigger moderation penalties or the project budgets for a clean commercial API route.

#### Finding B3 — Local Hardware Constraint Makes Local GPU Models Unusable Without Cloud Rental
- **Severity:** Critical
- **Original Claim (`MODEL_COMPARISON.md`):** Notes "Windows reported Intel Iris Plus Graphics. No NVIDIA command was found," yet still lists `Wan2.2 TI2V-5B` (24 GB VRAM), `HunyuanVideo 1.5` (14 GB VRAM), `LTX-2.5`, and local CUDA `FASHN VTON v1.5` as candidate comparators.
- **Independent Finding:** Direct hardware inspection confirms the workstation is an **Intel Core i7-1065G7 (1.30 GHz) with Intel Iris Plus Graphics (no discrete NVIDIA GPU)**. Running 5B–14B+ diffusion video models or CUDA-dependent VTON pipelines locally is **physically infeasible** on this machine. Any execution of `Wan2.2`, `HunyuanVideo 1.5`, `LTX-2.5`, or `FASHN VTON v1.5` requires renting external GPU compute (e.g., cloud GPUs or serverless inference like fal.ai / WaveSpeed), which breaks Phase 1's "$0 incremental spend" assumption.
- **Supporting Source:** Direct environment inspection (`Win32_VideoController` / `Win32_Processor` on `d:\ai-affiliate-studio`); upstream model hardware requirements (`Wan-Video/Wan2.2`, `Tencent-Hunyuan/HunyuanVideo-1.5`, `fashn-AI/fashn-vton-1.5`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Local open-weight video/VTON models cannot serve as a zero-cost fallback on current hardware.
- **Recommended Action:** Remove local GPU video/VTON inference from the Phase 2 workstation baseline. Evaluate cloud-hosted consumer/API options or CPU-capable tools (`FFmpeg`, `VieNeu-TTS`, desktop video editors) instead.

---

### C. Agent Skills Audit Verification

#### Finding C1 — Capability Classification of Phase 1 Candidate Skills
- **Severity:** Medium
- **Original Claim (`SKILL_AUDIT.md`):** Audits Varg, SuperCMO, Corey Haines `marketingskills`, Remotion skills, HyperFrames, Playwright MCP/CLI, and Anthropic `skill-creator`, recommending adapting patterns from Varg/SuperCMO/Corey Haines while rejecting installation for MVP.
- **Independent Finding:** Independent verification confirms Phase 1's rejection of immediate third-party installation, **and sharpens the functional audit**:

| Skill Package | Creative Knowledge | Production Workflow | Executable Functionality | Vendor API Wrapper | Generic Prompting | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `vargHQ/skills` & `ecommerce-ai-video-skills` | Medium (shot formulas, ASMR/hook examples) | High (structured briefs, `varg-product-lock`) | Low (local FFmpeg snippets only; relies on Varg MCP) | **High** (Varg API/credits, Seedance/Kling/Veo routing) | Medium | Adapt concepts only; **Reject** dependency (vendor lock-in + synthetic UGC compliance risk). |
| `SupercmoHQ/superCMO-skills` | Low–Medium (US DTC ad cloning) | High (research → script → render) | **High** (Python 3.11 MCP server + npm installer + calendar deps) | **High** (SuperCMO cloud or fal/WaveSpeed/ElevenLabs/Firecrawl keys) | Low | **Reject** (`cloning-video-ads` copyright risk, bloated deps, external key/billing lock-in). |
| `coreyhaines31/marketingskills` | Low for Shopee (SaaS/B2B CRO, SEO, cold email) | Medium (`product-marketing.md` hub) | **None** (pure Markdown) | Optional ad/analytics connectors | **High** | **Reject** (wrong domain; B2B SaaS playbooks do not translate to Vietnamese short-form e-commerce). |
| `remotion-dev/skills` | Low (caption styling patterns) | Medium (React/CLI workflow) | **None** in skill repo (requires separate Remotion/Node/React) | None (source-available Remotion company license >3 employees) | Medium | **Defer** (note: `remotion-dev/skills` has **no root `LICENSE` file**, confirming Codex's caution). |
| `heygen-com/hyperframes` | Low | Medium (HTML/CSS timeline) | **High** (Node 22+ launcher, Chrome, FFmpeg; Apache-2.0) | Optional hosted render | Low | **Defer** (overengineered for smartphone-style affiliate video MVP). |
| `microsoft/playwright-mcp` & CLI | None | Low | **High** (Node 20+ Playwright browser control; Apache-2.0) | None | Low | **Reject for Shopee** (ToS violation); defer only for future internal web app testing. |
| `anthropics/skills` (`skill-creator`) | None | High (skill eval/trigger testing) | Low–Medium (PyYAML frontmatter validator + Claude-biased evals) | None | Medium | **Adapt** validation checklist later when authoring custom project skills. |

- **Supporting Source:** GitHub upstream repositories (`vargHQ/skills`, `vargHQ/ecommerce-ai-video-skills`, `SupercmoHQ/superCMO-skills`, `coreyhaines31/marketingskills`, `remotion-dev/skills`, `heygen-com/hyperframes`, `microsoft/playwright-mcp`, `anthropics/skills`); `skills.sh` directory search.
- **Confidence Level:** High.
- **Business or Technical Impact:** Adopting `marketingskills`, `vargHQ`, or `SuperCMO` would add wrong-market prompting (US SaaS/DTC), vendor lock-in, and Shopee policy violations. Meanwhile, checking `skills.sh` confirms most public e-commerce/UGC skills (`ugc-talking-head-video`, `ai-ugc-factory`, `ecommerce-video`) are thin wrappers around paid US-centric APIs (Higgsfield, fal, ElevenLabs).
- **Recommended Action:** Do not install any external video/marketing skill packs. Build 2–3 lean, project-local skills in `.agents/skills/` only after manually validating the MVP workflow.

---

### D. Creative Quality & Vietnamese Localization

#### Finding D1 — Over-Reliance on 3 Vendor-Selected English Clips & Missing Vietnamese Localization Depth
- **Severity:** High
- **Original Claim (`CREATIVE_STYLE_GUIDE.md`):** Derives production patterns from 3 vendor-released Varg sample clips (20 s, ~7 s, 5 s) and 2 TikTok Business case studies, noting Vietnamese diacritics, phone preview, and Shopee UI safe areas briefly.
- **Independent Finding:**
  1. **Biased Reference Sample:** One of the three Varg reference clips ("car-seat gap filler") **actually altered the product's physical geometry** during its AI reveal—a critical failure mode under Shopee's SKU-match rules. None of the sampled references are actual Vietnamese Shopee Video affiliate winners.
  2. **Missing Shopee Vietnam Creative Mechanics:** Phase 1 omits Shopee Video's specific visual overlay footprint (right-edge engagement column, bottom-left username/caption/anchored product-card badge) that frequently obscures lower-third captions unless text is placed in the upper-middle or mid-lower safe zone (~15–28% from bottom reserved for Shopee card + captions).
  3. **Missing Vietnamese Speech & Audio Reality:** Phase 1 only compares human narration vs. Google Cloud Chirp 3 HD ($30/1M chars). It misses high-performing zero-cost/open-source Vietnamese options (`VieNeu-TTS` v3 Turbo under Apache-2.0 supporting English–Vietnamese code-switching for brand/SKU names, `F5-TTS` Vietnamese fine-tunes, and Azure Neural TTS free tier with `HoaiMy`/`NamMinh` voices) and omits the operational reality of **CapCut**, which dominates Vietnamese Shopee affiliate production for fast auto-captions and smartphone pacing (with explicit commercial music license separation required).
- **Supporting Source:** `CREATIVE_STYLE_GUIDE.md`; `VieNeu-TTS` (`pnnbao97/VieNeu-TTS` Apache-2.0); `F5-TTS` Vietnamese (`github.com`); Shopee Video UI layout & Quality Guide.
- **Confidence Level:** High.
- **Business or Technical Impact:** Following English Varg demo patterns or placing subtitles too low results in obscured captions, unnatural translated Vietnamese phrasing ("AI-sounding copy"), and poor conversion on Shopee Vietnam.
- **Recommended Action:** Replace vendor AI demos with an original catalog of 5–10 manually observed high-performing Vietnamese Shopee Video affiliate clips (across beauty, home gadgets, and fashion), formalize pixel safe-zones for 1080×1920, and test `VieNeu-TTS` / human voiceover against native Vietnamese speech rules.

---

### E. Virtual Try-On Pipeline & Licensing

#### Finding E1 — Full-Pipeline Licensing Verification (`fashn-vton-1.5` & Alternatives)
- **Severity:** High
- **Original Claim (`MODEL_COMPARISON.md`):** Identifies Apache-2.0 for `FASHN VTON v1.5` weights/code and NVIDIA SegFormer noncommercial restriction on `fashn-human-parser` (noting it initializes even in `segmentation_free` mode); identifies CC BY-NC-SA 4.0 for `IDM-VTON` and `CatVTON`.
- **Independent Finding:** **Mostly verified, with one verified addition and two gaps:**
  1. **Pose Dependency Verified:** `fashn-vton-1.5` uses **DWPose + YOLOX** via ONNX; both DWPose and YOLOX are confirmed **Apache-2.0**—so pose detection is **not** a commercial blocker.
  2. **Parser Replacement Unvalidated:** Phase 1 suggests "validating a replaceable, rights-cleared parser" without checking viable permissive alternatives or confirming whether `fashn-vton-1.5` achieves acceptable garment-mask boundaries with an Apache-2.0/MIT parser (e.g., `BiRefNet` MIT / `SAM 2` Apache-2.0 / `MediaPipe` Apache-2.0) vs `fashn-human-parser` (SegFormer-B4 NVIDIA noncommercial).
  3. **Omitted Models & Generalist Paradigm:** Phase 1 misses `Leffa` (MIT code, but pre-trained weights on VITON-HD/DressCode carry academic dataset restrictions), `FitDiT`, `OOTDiffusion` (noncommercial), and **general-purpose multi-reference image models** (`Nano Banana 2.1` with 14 reference images, `GPT Image 2.6`, `FLUX Pro VTO`). In late 2026, multi-reference image models can perform virtual try-on + scene consistency directly inside existing consumer subscriptions (`Google AI Pro` / `ChatGPT Plus`) without CUDA hardware or SegFormer licensing entanglements—though garment pattern fidelity must still be benchmarked against specialized hosted VTON (`FASHN v1.6` at $0.075/credit or `Bria` at $0.032/image).
- **Supporting Source:** `fashn-AI/fashn-vton-1.5`, `fashn-AI/fashn-human-parser`, DWPose/YOLOX HuggingFace & GitHub licenses, `franciszzj/Leffa`, `levihsu/OOTDiffusion`, `docs.fashn.ai`, `ai.google.dev` (`Nano Banana 2.1`), `openai.com` (`Images 2.6`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Attempting to run local `fashn-vton-1.5` hits two walls: zero NVIDIA GPU locally AND a noncommercial parser dependency. Meanwhile, zero-extra-cost interactive testing via `Nano Banana 2.1` / `Google Whisk` / `GPT Image 2.6` was completely overlooked.
- **Recommended Action:** Benchmark `Nano Banana 2.1` (and `Whisk`) vs. a small paid trial ($7.50 minimum on `FASHN v1.6` or `Bria` if approved) on 3 real Vietnamese fashion SKUs before writing any VTON code.

---

### F. MVP Feasibility & Cost Model

#### Finding F1 — Cost-Per-Usable-Result Realism & Workflow Complexity
- **Severity:** High
- **Original Claim (`COST_ANALYSIS.md`, `ROADMAP.md`, `ARCHITECTURE.md`):** Estimates $0 incremental spend using controls + optional Flow tests; models 67%/33%/20% acceptance sensitivity ($0.84–$4.80 per accepted 8 s shot); proposes 6 portable Markdown/CSV ledgers and two blind reviewers.
- **Independent Finding:**
  1. **Math & Cost Structure Verified, Real-World Scope Incomplete:** The sensitivity formula ($1 / \text{acceptance rate}$) is sound, and pricing checks match official rate cards (Omni 1.2 Flash ~$0.07/s, Veo 3.1 Lite Cloud $0.05/s at 720p, Runway Gen-4.5 $0.12/s, FASHN v1.6 $0.075/credit, Bria $0.032/image, Nano Banana 2.1 ~$0.033/1K image, OpenAI Images 2.6 $8/$30 per 1M image tokens). However, a complete 20 s multi-shot AI video requiring 3–4 generated clips at 33% acceptance costs **$5–$15+ per finished video** in API fees alone—often exceeding the affiliate commission on low-ticket Shopee Vietnam items (where 5–15% commission on a 150,000 VND item is ~7,500–22,500 VND, or ~$0.30–$0.90!).
  2. **Overengineered Solo-Operator Governance:** Requiring 6 structured ledger files, hash-matched revisions, and two independent blind reviewers before proving a single video converts will stall execution. Real-footage smartphone capture + `FFmpeg` (or CapCut/Shotcut) + human or `VieNeu-TTS` narration is the **only** unit-economically viable MVP at Shopee Vietnam ticket sizes.
- **Supporting Source:** `COST_ANALYSIS.md`, `ARCHITECTURE.md`, `ROADMAP.md`; verified API rate cards (`ai.google.dev`, `openai.com`, `dev.runwayml.com`, `fashn.ai`, `bria.ai`).
- **Confidence Level:** High.
- **Business or Technical Impact:** Running an AI-heavy video pipeline for low-AOV Vietnamese affiliate SKUs is unit-economically negative unless reserved for high-ticket/high-commission products or ultra-low-cost hybrid edits (real phone footage + zero/low-cost narration + minimal AI still/insert).
- **Recommended Action:** Collapse the MVP governance to a **1-page per-video checklist** (SKU link + verified specs + consent/AI disclosure log + final file check) and validate real-footage + automated FFmpeg assembly economics first.
