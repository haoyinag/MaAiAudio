[中文](./PLAYBOOK.md) | **English**

# AI Short-Video & Micro-Drama Living Playbook

> Synced-With: 2026-12-17 | Authoritative Chinese source: [PLAYBOOK.md](./PLAYBOOK.md)
>
> **Purpose**: The single up-to-date operational truth for producing and monetizing AI short videos and micro-dramas across **domestic (60%) and overseas (40%)** platforms. Updated on every formal release while retiring obsolete methods.
> - **Data Baseline**: `v2026.09.13` + `v2026.11.14` + `v2026.11.20` + `v2026.11.26` + `v2026.12.02` + `v2026.12.08` + `v2026.12.14` + `v2026.12.17`
> - **Companion Links**: [15s Quickstart Demos (demos/en/)](./demos/en/README.md) · [Current Pointer (CURRENT.en.md)](./CURRENT.en.md) · [Latest Release Summary (v2026.12.17)](./v2026.12.17/CHANGELOG.en.md)

---

## 1. Core Industry Realities (Read Before Starting)

1. **Competition Has Shifted from "Can It Generate?" to "Controlled Engineering & Anti-Homogenization"**
   - Audiences do not punish AI itself; they punish generic **AI slop** and recycled templates. Topic selection drives ~40%–50% of outcomes—prioritize concepts that are expensive to shoot live, visually striking, or grounded in specific real-life/occupational conflicts.
2. **Never Prompt-to-Full-Video in One Shot; Lock Assets & State First, Then Route Shot-by-Shot**
   - Serialized dramas require a **season-level Asset Bible** (multi-angle character sheets, wardrobe state, recurring scenes, standalone props, fixed voice lanes) before storyboarding. Generation is for batch selection and targeted fixes, not improvising scripts.
3. **Low-Cost Volume Spam No Longer Works (Domestic or Overseas)**
   - Validate ad scaling with net collections and full costs on the same title, channel, and billing cycle. Separate viewer cash incentives from creator revenue share, and recalculate zero-incentive scenarios before scaling.
4. **An "AI-Generated" Label Is Not a Legal Shield**
   - Platform AI disclosures, domestic micro-drama registration numbers, machine-readable watermarks (C2PA / EU AI Act Art. 50), and likeness/voice authorization are **four independent compliance gates**. Commissioning brands that fail to verify likeness/voice rights share joint liability with producers.

---

## 2. End-to-End 7-Step Production SOP

Before recording, mark required disclosures in the script. Test the hardest move, approve a short edit, then budget variants. Preview the actual post, verify its destination and reconcile cash before scaling. [Decision points](./v2026.12.17/CHANGELOG.en.md)

```mermaid
flowchart LR
    S1["1. Concept & 3-Ep Validation"] --> S2["2. Lock Asset Bible"]
    S2 --> S3["3. 5-Layer Storyboard"]
    S3 --> S4["4. Draft & Model Routing"]
    S4 --> S5["5. Voice, Lip-Sync & Music"]
    S5 --> S6["6. QA Triage & Editing"]
    S6 --> S7["7. Cost Ledger & Compliance"]
```

### Step 1: Format Brief & First/Mid/Final Episode Validation
- Write a 1-page **Format Brief**: target audience, single promise, platform & aspect ratio (`9:16`), episode length (60–90s overseas micro-drama, 60–180s domestic, 9–15s TikTok retention sweet spot), and conversion KPI.
- **3-Episode Arc Test**: Build a season cliffhanger sheet (1 core twist per episode, unresolved cliffhanger in the last 10s). Produce the **first, mid-climax, and finale** pilot episodes to validate the full arc before scaling. `Vertical + short` is not enough: verify clear theme, continuous plot, distinct characters, and synced picture/audio/subtitles/timecode.
- **Interactive Micro-Dramas**: Map a complete state graph of all choices, reachable endings, and forbidden paths before generation; review every reachable branch.

### Step 2: Lock Asset Bible & Sanitize Reference Inputs
- **Character Assets**: Lock 4K multi-angle character sheets (front neutral, 45° profile, full body, close-up) with unique Asset IDs. Photorealistic human references must pass platform asset review before video calls.
- **Reference Sanitization (High-Frequency Pitfall)**:
  1. **Never feed promotional posters with overlay text, multi-SKU collages, or stickers** as generation references. Keep clean, unobstructed single-subject angles; for e-commerce, maintain **one SKU per reference pack** and verify color, structure, print, and usage shot-by-shot.
  2. **Strip conflicting motion cues before I2V**: Motion blur, dust clouds, mid-air poses, and strong directional lines in input stills fight target camera/subject motion—clean the still first before tweaking prompts.
- **Reference Budget**: Start with 4–5 core anchors with distinct single roles (identity, scene, camera motion, audio).

### Step 3: 5-Layer Storyboard & Grid vs. Multi-Keyframe Routing
- **5-Layer Structure**: `Goal → Sequence → Shot (2–6s, one action per shot) → Prompt (structured fields) → Check (pass/fail criteria)`. Rewrite repetitive/counted actions into `start state → one clear action → end state`, and verify end states in `Check`.
- **Grid vs. Multi-Keyframe**: Use storyboard grids only for narrative flow and composition intent; switch to **multi-keyframes** whenever exact blocking, prop handoff, or start-to-end state continuity is required.
- **Shot Manifest**: Freeze shot order and asset bindings before batch runs; log Shot ID/duration/camera, Asset IDs, mode (T2V/I2V/R2V), model/Seed/prompt, and keep/reject reasons. Verify control-flag compatibility per tool (e.g., Firefly Video Timeline Beta first/last frame constraints) with a 1-shot test first.
- **Complex Camera Paths**: For Wan 3.0, specify waypoints, speed segments, and pass-through spots on an annotated copy while keeping a clean master; inspect push/pull direction and cross-cut posture/prop continuity.

### Step 4: Low-Cost Draft Preview → Model-Routed Generation
- **Approve Plans/Drafts Before Spending Full Credits**:
  - Enable confirmation gates in agent tools (Runway Agent / Firefly Plan Mode) to audit prompts and estimated credits before execution.
  - Run **Seedance 2.5 Draft** (note: Draft task IDs created after 2026-10-28 expire in **14 days**) or lower-tier previews to lock pacing before upgrading hero shots.
  - In **Google Flow**, filter candidate batches first, then refine and upscale selected shots.
- **Single-Variable Debugging & Async Hygiene**: Lock Seed and controls; change **one variable at a time** on failure; `extend` good shots and `regenerate` only failed ones. Track async task IDs per shot, poll status before retrying, and pre-quote video-input jobs using actual input + output seconds.

### Step 5: Voice, Lip-Sync, Audio Lanes & Music
- **Audio-First & Track Separation**:
  - **Narration Dramas**: Lock a single narrator voice asset across the entire episode/season.
  - **Digital Human Talking Heads**: Audition voice performance first—specifically checking brand names, numbers, and units—before lip-syncing. Prompt camera, emotion, speaking state, gesture, background motion, and shot end-state explicitly. Keep subtitles on an independent track.
  - **Multi-Speaker Dialogue**: Tag speaker per line in the storyboard; split alternating dialogue into separate shots where possible; audit every audio track and full episode for cross-talk, missing syllables, and speaker attribution.
  - **Native Audio-Video Models (Veo / Wan 3.0 / Seedance)**: In **Wan 3.0**, leaving dialogue/BGM blank lets the model invent audio—write **explicit empty constraints** ("no dialogue, no background music") when silence is needed, and always keep replaceable audio tracks. Use colons (`says: ...`) rather than quotes for dialogue to prevent accidental on-screen text.
  - **Music**: Generate structure/intensity-matched music after rough cut (e.g., Firefly Music), and always archive **stems + a music-free clean master**.

### Step 6: QA Triage, Local Repair & Editing
- **4-Tier QA Triage**: Route generated clips by reference consistency and anomalous time intervals into: **① Pass, ② Human Review, ③ Local Trim/Repair, ④ Regenerate**. For local fixes, try tracking masks for moving props and static masks for fixed artifacts, inspecting frame-by-frame seams.
- **Rough-Cut Split**: Separate dialogue-driven (A-roll) from pure visual (B-roll) clips in automated rough-cut tools (e.g., Firefly Quick Cut).
- **Polish & Retention Tests**: Apply a unified LUT + subtle film grain + even room tone. Ensure frame 1 is **readable on mute**. Export final vertical masters against exact pixel dimensions and platform UI safe zones. Test at most **3 edit variants** for hook/retention A/B comparison.

### Step 7: Episode Cost Accounting & Multi-Platform Publish Checks
- **Real Cost Ledger**: `Real Cost = Approved Shots + Rejected Retries + Audio/Lip-Sync + Editing Hours`. Separate quotes, pre-authorized holds (e.g., Runway auto-duration/edit tasks pre-hold max credits then refund difference; web-cancelled stuck jobs retain spent credits), net charges, failed tasks, and business rejects. Remember **Wan 3.0 with video input bills input seconds + output seconds** (no free quota on current pricing page).
- **Publish Package Audit**: Verify full release package (video, title, cover, promo clips, comment pinning, re-upload checks) and platform-specific review states (e.g., YouTube Shorts Related Video linking requires Advanced Features + viewer-side click verification).

- Use separate storyboard and identity inputs in Wan 3.0. For fixed-camera travel, specify timed positions and check displacement against fixed landmarks. Check panel order, borders and identity. Vendor examples do not quantify yield. [general](./v2026.12.14/dimensions/general/highlights.md)

---

## 3. Model Routing & Prompt Contract Table

| Scenario / Hardest Constraint | Primary Tool / Model | Prompt & Input Contract | Known Boundaries & Pitfalls |
| --- | --- | --- | --- |
| Fixed-camera subject travel | Alibaba Bailian: wan2.7-image → happyhorse-1.1-i2v | Use a clean first frame with fixed landmarks and prompt timed subject positions | Check actual displacement and background stability on a short sample. [Source review](./v2026.12.14/dimensions/general/highlights.md) |
| Ordered moves | Jimeng 3.0 series I2V | Describe action and camera in order, with a visible endpoint for each | Split missed moves. Compare retimed edges to sampled frames. [Shot checks](./v2026.12.17/dimensions/general/highlights.md) |
| Performance capture | Runway Act-Two | Drive a character image with Gestures, hands visible from the start | Images add scene motion. Video preserves camera motion but disables gesture transfer. [Inputs](./v2026.12.17/dimensions/types/highlights.md) |
| **Multi-Ref Asset Anchoring / Spatial Continuity / 30s Extend** | **Seedance 2.0 / 2.5** | Uses **behavioral prompts** (what the subject does, how expressions shift); start each scene with a wide establishing shot as spatial anchor, chain subsequent R2V shots; run Draft (14-day TTL) first | Copying Kling cinematic jargon degrades output; budget reference count & motion complexity; split complex actions |
| **Two-Person Dialogue / Face Lock / Multi-Shot Storyboard** | **Kling 3.0 / Omni** | Prefer I2V; responds well to **cinematic language** (DOF, lighting, camera); split asset, shot, and audio constraints in custom multi-shot storyboards | Always specify `face + camera` on dialogue shots; verify orientation before binding faces; limit `extend` to 1× |
| **Hero Close-Ups / Native Audio / Vertical Shorts** | **Google Veo + Flow** | Filter candidates first, then refine/upscale; validate transitions & extensions with 1-shot tests | **Route Update**: Veo 3.1 Fast, Quality, and Omni Flash 1.1 were retired on 2026-12-05; migrate to **Omni Flash 1.2** or **Veo 3.1 Lite** and reconcile billing by actual generated copies |
| **Structured Multimodal Input / Native AV Preview** | **Alibaba Wan 2.7 / 3.0** | T2V describes full scene; I2V describes only unlocked motion; **explicit empty constraints required** if no dialogue/BGM wanted; annotate camera waypoints on a copy | **2.6 → 2.7 is a breaking contract change** (media index, prompt, resolution, audio defaults); Wan 3.0 video-input bills input + output seconds |
| **Digital Human Talking Head / First-Last Frame** | **Jimeng (即梦)** | Single first-frame → First-Last Frame; multimodal → Omni Ref with `@asset_name`; prompt camera, emotion, speaking state, gesture, background, and end-state | Community ref weight ~`0.7–0.8` (field-test needed); >15s continuous talking or exit/re-enter frame is high-risk |
| **Complex Physics / Versioned Multi-Model Chains** | **Runway (Gen-4 + Workflows + Agent)** | Start T2V from minimal motion description; publish fixed chains as versioned Workflow endpoints, keep human approvals outside | Always enable Agent confirmation gate before credit spend; web-cancelled stuck tasks still retain spent credits |
| **Retired Tool Alert** | **OpenAI Sora (Discontinued)** | **Immediate Action**: Sora Web / App / API are discontinued; export legacy assets and migrate pipelines away | Never reference Sora endpoints in new workflows or scripts |

---

## 4. Four Mainstream Track Battle Cards

### Card A: Vertical Serialized Micro-Dramas (Douyin / Kuaishou / Hongguo · TikTok / YouTube)
- **Pacing**: 60–90s overseas (up to 120–180s domestic); **3s conflict hook → 15s beat progression → final 10s unresolved cliffhanger**. One core twist per episode.
- **Continuity**: Maintain a season-level character/scene/wardrobe state pack and per-episode credit ledger.
- **Platform Rules**:
  - **Kuaishou**: Two-stage review state machine (series metadata first, then individual episodes); pass `series_id`, episode index, completion status, and AI disclosure upfront.
  - **Douyin**: Third-party OpenAPI uploads undergo identical in-app review; mini-program mounts require strict alignment between video promise, anchor title, and landing-page fold.
  - **YouTube**: Organize seasons via **Shorts Series**; maintain Episode 1 for long-tail discovery and multilingual localization (audit auto-dubbed language tracks before releasing; IG Reels AI translation must be previewed before publishing and cannot be re-enabled once turned off).
  - **TikTok**: Choose unlock path upfront — **Drama Centre / Mini Programme** vs. creator-owned **TikTok Series** paywall (up to 80 videos; verify account & 30-day eligibility first).
- **Fastest Hands-On**: 15s / 3-shot Minimal Reproducible Demo → [demos/en/A-micro-drama-15s.md](./demos/en/A-micro-drama-15s.md)

### Card B: AI Comic Dramas / Narration Dramas / Interactive Dramas
- **Narration Rule**: Strictly separate from dialogue dramas; lock one narrator voice asset for the entire series.
- **Feed Comic Tactics**: Deliver character + conflict + suspense in the first 3 frames; run small-budget creative tests before scaling; run limited next-month catalog re-tests on proven episodes.
- **Interactive Dramas**: Lock the full branch state diagram and forbidden paths at script stage; audit every reachable branch for safety.
- **Fastest Hands-On**: 15s / 3-shot Minimal Reproducible Demo → [demos/en/B-comic-narration-15s.md](./demos/en/B-comic-narration-15s.md)

### Card C: Digital Human Talking Heads / E-Commerce Video & Live
- **4-Axis QA**: Verify by scenario (host / explainer / education / commerce) across **identity consistency, lip-sync & gesture naturalness, interactivity, and business conversion accuracy**.
- **Recording to Delivery**: Define avatar SKU and verify authorized recording before training (clean solo voice); verify HeyGen consent videos for both identity and voice; test transparent WebM/MOV compositing round-trips before green-screen replacement.
- **Commerce Red Lines**: **TikTok Shop (US)** allows AI assistance, but product size, material, function, compatibility, and effect duration must be 100% truthful—AI disclosure never excuses misleading product claims. **Mainland China AI Live Commerce** requires continuous prominent disclosure; ad clips cut from streams carry full advertiser liability.
- **Fastest Hands-On**: 15s Minimal Reproducible Demo → [demos/en/C-digital-human-15s.md](./demos/en/C-digital-human-15s.md)

### Card D: Faceless Channels & Audio-First to Shorts
- **Niche Formula**: `High-CPM Niche × AI Visual Shootability`. Put exact numbers and charts in voiceover and post-production text cards—never ask video models to render complex text.
- **Audio-First to Shorts**: YouTube Studio can clip English audio-first static videos into 8s–3min Shorts by transcript start/end words with visual styles.
- **YouTube Reimagine**: Generates 8s remixes with audio from an eligible Short frame and auto-links the original—**auto-attribution is not a copyright or likeness license**.
- **Fastest Hands-On**: 15s / 3-shot Minimal Reproducible Demo → [demos/en/D-faceless-shorts-15s.md](./demos/en/D-faceless-shorts-15s.md)

- Inspect vertical reframing and transitions, preview clean single-speaker avatar performances, and approve translated audio before lip sync and final mix. Rebuild transitions if clip handles are missing. Price dubbing and lip sync separately. [types](./v2026.12.14/dimensions/types/highlights.md)

---

## 5. Core Industry Pitfalls, Cost Traps & Red Lines

PixVerse V7 API: add output seconds to the combined reference video duration rounded up once. Reconcile against the ledger. IMS: budget at least one minute per successful edit, and meter extraction separately. Check subtitle roi before retrying even an empty paid run. [Billing](./v2026.12.17/dimensions/pipeline/highlights.md)

1. **Blind Regeneration Burning Credits**: Measure real reject rate and cost per usable second from pilots; pass the 4 pre-render gates (character/storyboard/voice/budget), use Drafts for pacing, upgrade only 5–8 hero shots, and trim/mask local flaws instead of full re-rolls.
2. **Feeding Grids or Cluttered Posters to I2V**: Grids cause blocking drift; text/sticker/motion-blur posters fight target motion. Use multi-keyframes and clean single-subject stills.
3. **Model Deprecations Breaking Pipelines**: Sora discontinued; Veo 3.1 Fast/Quality & Omni Flash 1.1 retired; Wan 2.6→2.7 contract changed; Wan 3.0 blank audio self-fills. Maintain a model lifecycle ledger and never hardcode preview IDs.
4. **AI Slop / Unoriginality Demonetization**: YouTube YPP excludes templated repetition, emotional manipulation, and AI personas on sensitive topics; Facebook Reels penalizes accounts whose output is mostly low-value repackaging (borders/captions/speed); Hongguo actively removes generic high-frequency "AI faces".
5. **Shorts >60 Seconds Globally Blocked on Any Music Claim**: Any valid Content ID claim on a >1-minute YouTube Short blocks it worldwide; AI visuals do not exempt music licensing. Always archive a music-free master.
6. **Confusing Platform Gross Signals / Incentives with Creator Net ROI**: Separate ① organic revenue share, ② ad-driven net collections (after media spend, refunds, clawbacks, and rejected asset costs), ③ commerce/mini-program conversions, and ④ limited-time bonuses. Note TikTok Product GMV Max attribution includes organic orders; verify incremental lift and net settlement separately.
7. **Mixing Up YouTube 2027 YPP's Four Distinct Thresholds** (effective 2027-02-01):
   - **New YPP Entry (Ads & Premium)**: 1,000 subscribers + (8,000 valid watch hours in 365d **or** 20M qualified Shorts views in 90d);
   - **Monthly Shorts Creator Pool Eligibility**: Maintain **10M qualified Shorts views in the past 90 days** (music track count affects the overall pool before creator share allocation);
   - **Existing YPP Channel Activity**: 1,000 watch hours / 1M Shorts views, or ≥2 long videos / 5 Shorts every 90 days;
   - **Contract Modules**: Accept updated YPP modules by deadline.
8. **Likeness, Voice & Full-Package Compliance Liability**: "Accidental lookalike" is not a defense—identifiability covers face, clothing, voice, setting, and audience context. Domestic enforcement covers titles, covers, ad clips, comment funnels, and renamed re-uploads. Never feed confidential or unmasked personal data into built-in platform AI tools (e.g., YouTube AI features).

- Keep stage outputs and reconcile job state, returned output and billed usage before resubmitting. Measure full cost per approved second. An accepted fal in-flight cancellation can still yield output. Account for charges on successful Runway stages and reconcile TokenHub usage against its bill. [pipeline](./v2026.12.14/dimensions/pipeline/highlights.md)

---

## 6. Monetization Accounting Matrix

[Bilibili](./v2026.12.17/dimensions/growth/highlights.md): separate B Coins, shells and received withdrawals. Compare cash with total spend. [Douyin mini-app](./v2026.12.17/dimensions/platforms/highlights.md): check service copy, destination, posting result and videoId separately. A complete callback alone proves neither success nor sales.

| Market / Channel | Core Revenue Paths | Accounting & Scaling Rules |
| --- | --- | --- |
| **China: Douyin + Hongguo + Mini-Program** | Douyin feed/mini-program + Hongguo long-tail share + promo tasks | Align video promise, anchor title, and landing-page fold; split creator task fees from recharge growth; reconcile refunds, chargebacks, media cost, and actual cash settlements by batch. |
| **China: Kuaishou + WeChat Channels + iQIYI** | Spark tasks / AIGC grants + template rewards + platform rev-share | Split ad/paid/lead attribution; do not recognize Spark revenue before post-publish review passes; separate template usage → submissions → valid follows → actual payout; separate base rev-share from temporary AIGC subsidies. |
| **Global: TikTok (Series / One / Shop / Growth Max)** | Drama Centre / Mini Programme + Series paywall + One brand deals + Shop | Split **IAA and IAP into separate tROAS campaigns** in Growth Max; place paywalls at the strongest unresolved cliffhanger (not a fixed episode number); reconcile Product GMV Max / Maximize Net Sales against refunds and incremental lift. |
| **Global: YouTube Shorts (YPP + Shopping)** | Shorts Creator Pool + YouTube Shopping product tagging | Track all 4 YouTube 2027 YPP thresholds separately; account YouTube Shopping as an independent revenue stream; track invalid-traffic clawbacks by billing cycle. |
| **Global: Facebook Content Monetization** | Qualified view earnings (invite-only) | Separate total views, Qualified Views, Non-Qualified reasons, earnings rate, and net payouts against same-period production/ad costs. |

- Track TikTok draft delivery, posting and public visibility separately. Check Kuaishou mini-program landing pages from the normal entry path. A draft can produce multiple posts. Stop when access is revoked or the failure is non-retryable. [platforms](./v2026.12.14/dimensions/platforms/highlights.md)

- Reconcile TikTok Shop attribution by Shop ID, separate Douyin billable user-days from unique acquisition, and distinguish YouTube estimates, finalized earnings and receipts. Attribution can span products, and eligible users may be billed on multiple days. Payment holds and thresholds affect cash. [growth](./v2026.12.14/dimensions/growth/highlights.md)

---

## 7. Final 10-Point Pre-Publish Checklist

[Commercial checks](./v2026.12.17/dimensions/compliance/highlights.md): prominently display “广告” for commissioned review ads with a purchase link in mainland China. For U.S. endorsements requiring disclosure, match the endorsement medium: spoken, visual or both. Check the export, not just the description.

- [ ] **1. Likeness & Voice Rights**: Original non-generic faces, zero celebrity/lookalike overlap; signed/archived rights metadata for all voices, images, and references.
- [ ] **2. Music & >60s Shorts Clearance**: Zero Content ID claims on >60s Shorts; music-free clean master archived.
- [ ] **3. Visual & Audio QA**: Passed reference consistency & anomalous-interval checks (hands, lip-sync, wardrobe, no stray text, clean mask seams, pixel dimensions, safe zones, independent subtitle track).
- [ ] **4. Frame-1 & Hook**: Readable on mute in the first 3 seconds; clear unresolved cliffhanger or CTA at the end.
- [ ] **5. China Triple Disclosure (if domestic)**: Platform mandatory tag selected + series registration/filing number at opening + per-episode visible AI notice (continuous for live); verified after export and transcoding.
- [ ] **6. Global / EU Dual Disclosure (if overseas)**: Platform `AI-generated` / `Altered content` enabled with C2PA metadata preserved + audience-perceptible first-contact disclosure for EU (EU AI Act Art. 50).
- [ ] **7. Unified Release Archive**: Main video, title, cover, ad cuts, pinned comments, and re-releases share one Series Master ID and compliance dossier.
- [ ] **8. Commerce & Claims Alignment**: Spoken claims, anchor titles, real SKU specs, and landing-page fold match 100%; virtual-host claims backed by evidence (plus FTC endorsement rules for US).
- [ ] **9. Dubbing & Irreversible Previews**: Preview Instagram Reels AI translation before publishing (irreversible once turned off); audition every YouTube auto-dubbed language track before release.
- [ ] **10. Shot Manifest & Cost Ledger**: Model IDs, Seeds, prompts, Asset IDs, and net credit/cash spend logged per episode.

- Clear underlying footage rights, substantiate product depictions for UK ads, and check disclosure and authorization independently of YouTube signal detection. The UK ASA assesses the overall impression. A negative YouTube result covers supported signals only. [compliance](./v2026.12.14/dimensions/compliance/highlights.md)

---

## 8. Personal Field-Tested Notes (`[Field-Tested]` Protected Zone)

> **Protection Rule**: Owned exclusively by the creator. Automation scripts must **never delete or overwrite** entries in this section.

- `[Field-Tested-TBD]` **Primary Model Stack & Yield Rate**: (Log real episode time, reject ratio, and cost per episode)
- `[Field-Tested-TBD]` **Winning Hooks & Retention Benchmarks**: (Log top 3s hold structures, completion rates, and paywall conversion points)
- `[Field-Tested-TBD]` **Personal Blacklist**: (Log broken prompts, platform review bottlenecks, or ad-spend lessons)
