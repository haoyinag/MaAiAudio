[中文](../B-comic-narration-15s.md) | **English**

# Demo B: AI Comic / Narration Drama — 15s / 3-Shot Beginner Loop

> **Best for**: Beginners making stylized comic thrillers, story recaps, or novel promos using the fastest **"Audio First, Matching Visuals Second"** workflow.
> - **Battle Card**: [PLAYBOOK.en.md · Card B](../../PLAYBOOK.en.md#card-b-ai-comic-dramas--narration-dramas--interactive-dramas)
> - **Status**: `[Scaffold · Untested]` · **Synced-With**: 2026-12-17
> - **Est. Time**: 15–20 min · **Output**: One `9:16` vertical, 15-second stylized suspense narration clip

---

## 1. Workflow at a Glance

When retiming panels to narration in Premiere, start with Frame Sampling. Compare eyes and outlines frame by frame before keeping Optical Flow; revert if edges double.

```mermaid
flowchart LR
    A["1. Lock 15s Narrator Voiceover"] --> B{"Audition: Clear Numbers & Pacing?"}
    B -->|Pass| C["2. Generate 3 Matching Comic Stills"]
    C --> D["3. Animate 3x5s Silent Video Clips"]
    D --> E["4. Beat-Sync in CapCut + Highlight Captions"]
    E --> F["5. Save Music-Free Master & Toggle AI Label"]
```

---

## 2. 30-Second Pre-Flight Check

- [ ] **Lock one narrator voice**: Pick one voice asset and reuse it across the whole episode/season.
- [ ] **Audition numbers first**: Verify "$300", "three days", and proper nouns sound crisp before generating visuals.
- [ ] **Block unwanted AI audio**: For native-audio models (like Wan 3.0), always append **`no dialogue, no background music`** so the model stays silent.

---

## 3. Step-by-Step Guide

### Step 1: Record or Synthesize a 15-Second Clean Voiceover

- **Tool & Version**: Primary **ElevenLabs (locked voice preset)** ｜ Alt **CapCut / Jianying Text-to-Speech**
- **Settings**: Slightly brisk pacing (`~1.05–1.1x`), solo dry voice, no background music.
- **Copy-Paste Script**:

```text
Everyone laughed when he paid three hundred dollars for a rusted iron plate—until three days later at the auction house, gold lettering surfaced on the back, and the entire room went dead silent.
```

- **Output**: Audition for zero mispronunciations (`13–15s`), save as **`narration_dry.wav`**.

---

### Step 2: Generate 3 Style-Locked Comic Stills (`9:16`)

- **Tool & Version**: Primary **Jimeng / Kling 3.0 Image** ｜ Overseas Alt **Midjourney / Google Flow Image**
- **Settings**: Aspect ratio **`9:16`**. Keep the exact same opening style phrase (`stylized painterly suspense comic illustration`) on all 3 prompts.

#### Still 1 (0–5s | Character + Conflict)
```text
Vertical 9:16 stylized painterly suspense comic illustration, night flea market stall, a young man in a worn gray jacket holding up a palm-sized rusted black iron plate while three bystanders smirk in the background, warm lantern lighting, clean composition, no speech bubbles, no text, no watermark.
```
- **Save as**: **`comic1.png`**

#### Still 2 (5–10s | Close-Up Reveal)
```text
Vertical 9:16 stylized painterly suspense comic illustration, tight macro close-up of a dusty hand wiping the back of a rusted black iron plate with a cloth, faint dark-gold engraved lines emerging beneath flaking rust under a dramatic spotlight, dark background, no text, no watermark.
```
- **Save as**: **`comic2.png`**

#### Still 3 (10–15s | Climax Suspense)
```text
Vertical 9:16 stylized painterly suspense comic illustration, luxury auction hall, the iron plate inside a glass display case emitting a subtle golden sheen while tuxedoed guests in the background turn in shock, dramatic warm-cool contrast lighting, no text, no watermark.
```
- **Save as**: **`comic3.png`**

---

### Step 3: Animate Each Still into a 5-Second Clip (Explicit Silent Constraint)

- **Tool & Version**: Primary **Alibaba Wan 3.0 (I2V)** ｜ Alt **Kling 3.0 (I2V)** / **Runway Gen-4 (I2V)**
- **Settings**: Mode **Image-to-Video**, ratio **`9:16`**, duration **`5s`** (upload static stills only—note Wan 3.0 bills input+output seconds if video is uploaded).

- **Upload `comic1.png`** → Save as **`clip1.mp4`**:
```text
Slow camera push toward the rusted iron plate in the young man's hand, his fingers subtly tilt the plate, bystanders shake their heads slightly, night market lanterns sway gently in the background. Maintain painterly comic style, no on-screen text, no dialogue, no background music.
```
- **Upload `comic2.png`** → Save as **`clip2.mp4`**:
```text
Locked macro camera, the hand slowly wipes downward across the rusted surface, fine dust particles drift in the spotlight, subtle dark-gold engravings catch the light. Smooth motion, no on-screen text, no dialogue, no background music.
```
- **Upload `comic3.png`** → Save as **`clip3.mp4`**:
```text
Slow pull-back from the glass display case, subtle golden glint pulses across the iron plate while shocked guests look up toward the case. Suspenseful atmosphere, no on-screen text, no dialogue, no background music.
```

---

### Step 4: Beat-Sync Assembly in CapCut / Jianying

- **Tool & Version**: Primary **CapCut (latest)** ｜ Domestic Alt **Jianying (剪映)**
- **Checklist**:
  1. Lay **`narration_dry.wav`** on the main audio track.
  2. Drop `clip1.mp4 → clip2.mp4 → clip3.mp4` above it and cut each clip right on the script beats ("until three days later...", "and the entire room went dead silent").
  3. Generate an independent caption track and highlight **`$300`**, **`three days`**, and **`gold lettering`** in bold yellow.
  4. **Archive a music-free clean master first**, then add low-volume royalty-free suspense music and export **`comic_narration_demo_15s.mp4`**.
  5. Enable platform AI disclosure before posting.

---

## 4. Beginner Troubleshooting

1. **Model added weird random music/voices**: Verify `no dialogue, no background music` is at the end of each prompt, or mute the 3 video tracks in CapCut.
2. **Stills look like 3 different art styles**: Keep the exact same model and style prefix; if Still 2 drifts realistic, upload `comic1.png` as a style reference when regenerating Still 2.
3. **Warped limbs or blurry faces**: Comic recaps don't need fast action—replace big motions with slow camera push/pull and light shimmer.

---

## 5. 15-Second Pass/Fail Checklist

- [ ] **Beat-synced**: Visual cuts land within 0.5s of the narration twists.
- [ ] **Style-locked**: All 3 shots share consistent linework and palette.
- [ ] **Clean audio**: Crisp narration, zero unwanted AI noise, music-free master saved.
- [ ] **3-frame hook**: Frame 1 immediately shows character, rusted plate, and conflict.

---

- Optional Wan 3.0 storyboard route. Describe shot order and action per panel, supply identity separately, and check grid borders and character drift. [general](../../v2026.12.14/dimensions/general/highlights.md)

## 6. Change Log (Latest 3 Entries)

- `2026-12-17` | [Panel retiming](../../v2026.12.17/dimensions/general/highlights.md)

- `2026-12-14` | Aligned routing and preflight with the release evidence. [Release review](../../v2026.12.14/README.md)
- `2026-12-10` | Initialized bilingual EN 15s / 3-shot comic narration demo synced with `v2026.12.08`.

---

## 7. Personal Field-Tested Notes (`[Field-Tested]` Protected Zone)

- `[Field-Tested-TBD]` Voice preset, image/video model versions, real production time, and cost per clip:
