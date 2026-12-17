[中文](../D-faceless-shorts-15s.md) | **English**

# Demo D: Faceless Shorts / Explainers — 15s / 3-Shot Beginner Loop

> **Best for**: Beginners launching faceless trivia, science, or finance channels on YouTube Shorts, TikTok, or Reels without worrying about character face-locking.
> - **Battle Card**: [PLAYBOOK.en.md · Card D](../../PLAYBOOK.en.md#card-d-faceless-channels--audio-first-to-shorts)
> - **Status**: `[Scaffold · Untested]` · **Synced-With**: 2026-12-17
> - **Est. Time**: 15 min · **Output**: One `9:16` vertical, 15-second high-retention explainer clip (9–15s completion sweet spot)

---

## 1. Workflow at a Glance

For IMS extraction from captioned footage, test the subtitle region first. Correct roi before retrying an empty result; executed extraction still costs money. Three separate short IMS edits each incur a one-minute minimum.

```mermaid
flowchart LR
    A["1. Record 15s Original Fact Voiceover"] --> B["2. Text-to-Video 3x5s Visual Metaphors"]
    B --> C{"Check: Zero Garbled Text?"}
    C -->|Pass| D["3. Add Crisp Number Cards in CapCut"]
    D --> E["4. Add Cleared SFX & Save Music-Free Master"]
    E --> F["5. Toggle AI Label & Archive Project Files"]
```

---

## 2. 30-Second Pre-Flight Check

- [ ] **Never ask video models to draw text/numbers**: Put all numbers, percentages, and headlines in CapCut post-production text cards.
- [ ] **Pass originality checks**: Script must deliver original synthesis or commentary—never just add borders, captions, or speed edits to reused clips (triggers YouTube Inauthentic / Facebook unoriginality penalties).
- [ ] **Zero-claim audio**: YouTube Shorts over 60 seconds are **globally blocked** on any valid music Content ID claim; always use cleared audio and keep a music-free master.

---

## 3. Step-by-Step Guide

### Step 1: Record a 15-Second Original Voiceover (1 Counter-Intuitive Fact)

- **Tool & Version**: Primary **Your own voice or ElevenLabs** ｜ Alt **CapCut / Jianying TTS**
- **Settings**: Dry solo voice, crisp pace, **12–14 seconds** total.
- **Copy-Paste Script**:

```text
Why are airplane windows always rounded? Early 1950s square windows concentrated up to three times more metal stress at the sharp corners—rounding them spreads the pressure evenly and saved countless flights.
```

- **Output**: Audition for crisp delivery; save as **`explainer_vo.wav`**.

---

### Step 2: Generate 3 × 5-Second Text-to-Video Visual Clips

- **Tool & Version**:
  - Primary **Runway Gen-4 (T2V)** or **Google Flow (Veo 3.1 Lite / Omni Flash 1.2 — note older Veo 3.1 Preview endpoints are retired)**
  - Alt **Alibaba Wan 3.0 (T2V)** (keep the explicit silent constraint at the end)
- **Settings**: Mode **Text-to-Video (T2V)**, ratio **`9:16`**, duration **`5s`** per shot.

#### Shot 1 (0–5s | Visual Hook: Rounded Airplane Window)
```text
Vertical 9:16 cinematic macro shot of a white commercial airliner fuselage high above sunlit clouds, camera slowly pushing in toward a smooth oval-rounded cabin window, sunlight gleaming off brushed aluminum while clouds drift smoothly below. No on-screen text, no watermark, no dialogue, no background music.
```
- **Save as**: **`broll1.mp4`**

#### Shot 2 (5–10s | Visual Metaphor: Stress on Square Corners)
```text
Vertical 9:16 clean minimal 3D industrial design animation on a deep navy background, a sleek silver metal panel with a square cutout in the center, the four sharp 90-degree corners glow bright orange-red and pulse subtly to show tension while the camera orbits slowly. No on-screen text, no numbers, no watermark, no dialogue, no background music.
```
- **Save as**: **`broll2.mp4`**

#### Shot 3 (10–15s | Payoff: Smooth Rounded Pressure Flow)
```text
Vertical 9:16 clean minimal 3D industrial design animation on a deep navy background, smooth transition to a silver metal panel with a softly rounded oval window cutout, calm pale-blue light flows evenly and smoothly around the curved edge. No on-screen text, no watermark, no dialogue, no background music.
```
- **Save as**: **`broll3.mp4`**

> **Audio-First Shortcut**: Already have an English audio-first static video on YouTube? Use YouTube Studio to clip 8s–3min Shorts directly by transcript start/end words and apply built-in visual styles.

---

### Step 3: Add Exact Number Cards, Film Grain & Cleared Audio

- **Tool & Version**: Primary **CapCut (latest)** ｜ Domestic Alt **Jianying (剪映)**
- **Checklist**:
  1. Lay **`explainer_vo.wav`** on the timeline and sync `broll1.mp4 → broll2.mp4 → broll3.mp4` (`13–15s` total).
  2. **Overlay 3 crisp post-production text cards**:
     - `0s` top hook: **`Why aren't plane windows square?`**
     - `6s` bold stat card: **`3× Corner Stress`**
     - `11s` takeaway card: **`Curves Spread Pressure`**
  3. Add subtle wind/whoosh transition SFX + light **film grain** across all 3 clips.
  4. **Archive a music-free clean master**, then add cleared/royalty-free background music and export **`faceless_demo_15s.mp4`**. Keep script, prompts, and project file archived for YPP originality checks, and enable AI disclosure.

---

## 4. Beginner Troubleshooting

1. **Shot 2 still spawns garbled technical labels**: Replace "industrial design animation" with concrete physical wording (`a smooth silver metal plate with a square hole, glowing orange at the four corners`) so the model stops imitating labeled blueprints.
2. **Cuts feel like disconnected wallpapers**: Add a `0.2s` cross-dissolve or subtle zoom transition with a soft whoosh SFX between shots.
3. **Viewers swipe away in the first 2 seconds**: Sharpen the `0s` top hook (e.g., `Square windows used to break planes mid-air`) and test 2–3 hook variants.

---

## 5. 15-Second Pass/Fail Checklist

- [ ] **Zero garbled text**: No warped letters/numbers inside the generated footage; all numbers are crisp CapCut text cards.
- [ ] **Mute-readable**: First 3 seconds hook the viewer even with audio off.
- [ ] **Cleared audio**: Royalty-free/cleared BGM plus music-free master archived.
- [ ] **Originality dossier**: Script, prompts, raw clips, and edit project saved together.

---

- When localizing an existing cut, approve translated audio first, then sync visible speakers only. Preserve reaction and narration-only shots, check the mix, and estimate dubbing and lip-sync charges separately. [types](../../v2026.12.14/dimensions/types/highlights.md)

## 6. Change Log (Latest 3 Entries)

- `2026-12-17` | [Caption and output costs](../../v2026.12.17/dimensions/pipeline/highlights.md)

- `2026-12-14` | Aligned routing and preflight with the release evidence. [Release review](../../v2026.12.14/README.md)
- `2026-12-10` | Initialized bilingual EN 15s / 3-shot faceless Shorts demo synced with `v2026.12.08`.

---

## 7. Personal Field-Tested Notes (`[Field-Tested]` Protected Zone)

- `[Field-Tested-TBD]` T2V model used, 3s hold rate, completion rate, and cost per clip:
