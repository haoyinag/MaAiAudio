[中文](../A-micro-drama-15s.md) | **English**

# Demo A: Vertical Micro-Drama — 15s / 3-Shot Beginner Loop

> **Best for**: Beginners making their first AI vertical suspense micro-drama who want to prove **"consistent face + smooth motion + cliffhanger ending"** at minimal cost.
> - **Battle Card**: [PLAYBOOK.en.md · Card A](../../PLAYBOOK.en.md#card-a-vertical-serialized-micro-dramas-douyin--kuaishou--hongguo--tiktok--youtube)
> - **Status**: `[Scaffold · Untested]` · **Synced-With**: 2026-12-17
> - **Est. Time**: 15–25 min · **Output**: One `9:16` vertical, 15-second suspense pilot (3 × 5s shots)

---

## 1. Workflow at a Glance

For a Jimeng 3.0 pickup of the conflict, try “Follow the lead, then push in on the face.” Check the final framing; split the shot if the push is missing.

```mermaid
flowchart LR
    A["1. Generate 1 Hero Character Still"] --> B{"Check: Clear Face, No Text?"}
    B -->|Pass| C["2. Animate 3x5s Shots from Same Still"]
    C --> D{"Check: Same Face, No Glitches?"}
    D -->|Pass| E["3. Assemble in CapCut + Captions & Rain"]
    E --> F["4. Toggle AI Label & Export"]
```

---

## 2. 30-Second Pre-Flight Check

- [ ] **No celebrity lookalikes**: Keep the lead character an original fictional professional (zero likeness risk).
- [ ] **Clean anchor still**: No overlay text, watermarks, or motion blur in the base image.
- [ ] **Preview cheaply first**: Use Draft/standard modes to validate pacing before spending credits on high-tier renders.

---

## 3. Step-by-Step Guide

### Step 1: Lock 1 Hero Character Still (One Face for All 3 Shots)

- **Tool & Version**: Primary **Jimeng / Kling 3.0 Image** ｜ Overseas Alt **Midjourney / Google Flow Image** (current stable release)
- **Settings**: Aspect ratio **`9:16` (vertical)**. Generate 4 options and pick the 1 with the clearest face and cleanest lighting.
- **Copy-Paste Prompt**:

```text
Vertical 9:16 cinematic film still, a 28-year-old East Asian office woman with sleek black bob hair wearing a beige trench coat, standing by a rainy night office window, holding a half-torn kraft paper folder, alert and restrained expression, natural warm-vs-cool cinematic lighting, centered sharp subject, unobstructed face, no text, no watermark, no motion blur.
```

- **Output**: Save the winning image as **`char_anchor.png`** and reuse it for all 3 video shots.

---

### Step 2: Animate 3 × 5-Second Shots (Image-to-Video)

- **Tool & Version**:
  - Primary **Kling 3.0 (Image-to-Video / I2V)** — strong face lock and dialogue handling.
  - Alt **Seedance 2.5 (Draft first, convert to final within 14 days)** — strip abstract camera jargon and focus on concrete physical actions and facial shifts.
- **Settings**: Mode **Image-to-Video (I2V)**, upload **`char_anchor.png`**, ratio **`9:16`**, duration **`5s`** per shot.

#### Shot 1 (0–5s | 3-Second Conflict Hook)
- **Copy-Paste Prompt**:

```text
Medium close-up with a subtle slow push-in. The bob-haired woman in the beige trench coat glances down at the torn kraft folder in her hands, her eyes widen slightly, and she snaps her head up toward the right of frame with furrowed brows. Raindrops streak across the dark glass behind her. Controlled natural motion, face and beige trench coat match the reference image exactly. No on-screen text, no watermark.
```
- **Output**: Save as **`shot1.mp4`**.

#### Shot 2 (5–10s | Key Line Escalation)
- **Copy-Paste Prompt** (use a colon `says:` without quotation marks to avoid stray text rendering):

```text
Facial close-up, slow smooth push-in. The bob-haired woman in the beige trench coat tightens her jaw, quickly slips the folder inside her coat pocket, raises her left hand to press an earpiece, and says: Someone tampered with the file, lock down the third-floor elevator now. Calm tense expression, natural lip movement, face and wardrobe identical to reference. No on-screen text, no watermark.
```
- **Output**: Check voice clarity (if native audio) and face lock; save as **`shot2.mp4`**.

#### Shot 3 (10–15s | Unresolved Cliffhanger)
- **Copy-Paste Prompt**:

```text
Over-the-shoulder medium shot. The bob-haired woman in the beige trench coat turns and walks briskly down an office hallway. At the far end, elevator doors slide open revealing a backlit silhouette showing only black leather shoes and the hem of a dark coat; she freezes mid-step. Cold suspense lighting, final frame holds on the tense standoff, wardrobe and hair consistent. No on-screen text, no watermark.
```
- **Output**: Save as **`shot3.mp4`**.

---

### Step 3: Assemble in CapCut / Jianying & Export

- **Tool & Version**: Primary **CapCut (latest desktop/mobile)** ｜ Domestic Alt **Jianying (剪映)**
- **Settings**: `9:16` vertical project, `1080×1920`, `24fps` or `30fps`.
- **Checklist**:
  1. Place `shot1.mp4 → shot2.mp4 → shot3.mp4` in order; trim dead half-seconds so total length stays **12–15s**.
  2. If `shot2.mp4` audio is muddy, mute it and lay a clean voiceover line; add subtle rain ambience underneath all 3 shots.
  3. Apply one consistent cool film LUT + subtle **film grain** to remove the glossy "AI plastic" look.
  4. Add a mute-readable top hook title at `0–3s` (e.g., **`3 minutes before signing, the file vanished`**); keep captions on an independent track inside platform safe zones.
  5. Toggle **`AI-generated` / `Altered content`** disclosure before publishing (and preserve C2PA metadata for TikTok/EU).
- **Output**: Export **`micro_drama_demo_15s.mp4`**.

---

## 4. Beginner Troubleshooting

1. **Face or coat changes in Shot 2/3**: Confirm `char_anchor.png` was uploaded; reduce motion intensity (change "walks briskly" to "slowly turns her head") and change **only one variable** per retry.
2. **Extra fingers or warped folder**: Don't regenerate the whole shot—simply trim out the 1 glitchy second in CapCut and keep the clean 3–4 seconds.
3. **Random garbled text pops up**: Remove any quotation marks `""` around dialogue, use `says: ...`, and keep `No on-screen text`.

---

## 5. 15-Second Pass/Fail Checklist

- [ ] **Face lock**: All 3 shots clearly show the same character and beige coat.
- [ ] **Readable on mute**: First 3 seconds communicate the hook with sound off.
- [ ] **Clean visuals**: Zero extra fingers, zero stray text, acceptable lip-sync.
- [ ] **Cost logged**: Recorded total retries, approved shots, and credit spend.

---

- Optional Wan 3.0 storyboard route. Label the grid as shot-order guidance, supply a separate identity reference, and check order, identity and grid borders. [general](../../v2026.12.14/dimensions/general/highlights.md)

## 6. Change Log (Latest 3 Entries)

- `2026-12-17` | [Conflict shot framing](../../v2026.12.17/dimensions/general/highlights.md)

- `2026-12-14` | Aligned routing and preflight with the release evidence. [Release review](../../v2026.12.14/README.md)
- `2026-12-10` | Initialized bilingual EN 15s / 3-shot beginner micro-drama demo synced with `v2026.12.08`.

---

## 7. Personal Field-Tested Notes (`[Field-Tested]` Protected Zone)

- `[Field-Tested-TBD]` Tool version used, reference weight, real yield ratio, and cost per clip:
