[中文](../C-digital-human-15s.md) | **English**

# Demo C: Digital Human Talking Head / Commerce — 15s Beginner Loop

> **Best for**: Beginners making product explainers, TikTok Shop clips, or talking-head videos without filming on camera every time—while staying 100% compliant on likeness and real product proof.
> - **Battle Card**: [PLAYBOOK.en.md · Card C](../../PLAYBOOK.en.md#card-c-digital-human-talking-heads--e-commerce-video--live)
> - **Status**: `[Scaffold · Untested]` · **Synced-With**: 2026-12-17
> - **Est. Time**: 15–20 min · **Output**: One `9:16` vertical, 15-second talking-head + real product B-roll clip

---

## 1. Workflow at a Glance

If using Act-Two, pair a character image with Gestures and start with both hands visible. Choose character video for existing camera motion, not gesture transfer. Check the Douyin mini-app destination against the anchor; posting does not replace ad disclosure.

```mermaid
flowchart LR
    A["1. Verify Real SKU Specs & Record 15s Dry Voice"] --> B{"Audition: Brand & Numbers Exact?"}
    B -->|Pass| C["2. Prepare 1 Rights-Free Front Host Still"]
    C --> D["3. Audio-Drive Digital Human Talking Clip"]
    D --> E["4. Cut in 2-3s Real Product B-Roll + Captions"]
    E --> F["5. Verify 100% Match & Toggle AI Label"]
```

---

## 2. 30-Second Pre-Flight Check (Hard Red Lines)

- [ ] **Zero likeness/voice infringement**: Use your own photo, written-consent talent, platform-licensed avatars, or generate a brand-new fictional host still in Step 2. Never clone celebrities or influencers.
- [ ] **100% truthful product specs**: Replace every `[bracket]` below with verified real specs (size, material, function). On TikTok Shop US, AI disclosure never excuses inaccurate product claims.
- [ ] **Audition audio before lip-sync**: Fixing one word requires re-rendering the lip-sync video—lock the dry voice first.

---

## 3. Step-by-Step Guide

### Step 1: Fill Real Product Specs & Record a 15s Clean Voice Track

- **Tool & Version**: Primary **Quiet-room phone recording** ｜ Alt **ElevenLabs (authorized voice)** / **CapCut TTS**
- **Settings**: Solo dry voice, no BGM, no echo, duration **13–15 seconds**.
- **Copy-Paste & Replace `[brackets]`**:

```text
If desk cables drive you crazy, check out this [3-in-1 magnetic cable clip]: it measures [2.5 cm] wide, holds up to [3 thick USB-C cords] firmly in silicone slots, and peels off with zero residue.
```

- For a U.S. endorsement, tell viewers about any material brand relationship they might not expect. If you earn a commission, for example, open with “I earn a commission if you buy through my link.” Describe gifts or sponsorships accurately. Cut a selling point to give the disclosure time before recording.
- **Output**: Audition every number, unit, and brand name carefully; save as **`voice_clean.wav`**.

---

### Step 2: Prepare 1 Rights-Free Front Host Still

> **Zero-Risk Beginner Option**: No portrait ready? Generate a brand-new fictional creator photo in 10 seconds with the prompt below (zero likeness risk, never breaks), or search CC0 libraries (Pexels / Unsplash) for `creator portrait desk natural light` and confirm commercial terms.

- **Tool & Version**: Primary **Jimeng / Kling 3.0 Image** ｜ Overseas Alt **Google Flow Image / Midjourney**
- **Settings**: Aspect ratio **`9:16`**, front-facing upper body, unobstructed face, gently closed neutral mouth.
- **Copy-Paste Prompt**:

```text
Vertical 9:16 photorealistic creator portrait, friendly 26-year-old female product reviewer in a clean light-gray knit sweater sitting at a tidy home desk, centered front-facing upper body looking directly into the camera with a warm natural smile, soft window daylight, softly blurred wooden desk and indoor plant background, clear unobstructed face, no text, no watermark.
```

- **Output**: Save the most natural, realistic image as **`host_front.png`**.

---

### Step 3: Drive Digital Human Lip-Sync with Action & End-State Prompt

- **Tool & Version**: Primary **HeyGen (English/global talking-head; verify consent video for identity & voice)** ｜ Domestic Alt **Jimeng Digital Human (即梦数字人)**
- **Settings**: Upload **`host_front.png`** + **`voice_clean.wav`**, ratio **`9:16`**, duration matches audio (≤15s).
- **Copy-Paste Motion Prompt** (for promptable talking-head models like Jimeng—explicitly defines camera, emotion, gesture, background, and final end-state):

```text
Vertical 9:16 medium close-up, locked camera in a bright natural-light home studio. The host looks directly at the camera with a warm genuine smile, speaking in tight sync with the audio; in the first half her right hand lifts slightly near chest height for a subtle explainer gesture, in the second half she gives a gentle reassuring nod; background lighting and desk stay completely still; shot ends with her smiling naturally at the camera with hands resting on the desk. Restrained motion, never leaves frame, no on-screen text, no watermark.
```

- **Output**: Verify lip-sync and facial stability; save as **`avatar_talk.mp4`**.

---

### Step 4: Cut in Real Product Footage + Captions & Compliance

- **Tool & Version**: Primary **CapCut (latest)** ｜ Domestic Alt **Jianying (剪映)**
- **Checklist**:
  1. Put **`avatar_talk.mp4`** on the main track.
  2. **Insert real product proof (essential)**: Film **2–3 seconds of the actual physical product** on your phone and cut it in (or picture-in-picture) between `5–11s` when stating dimensions/features so viewers see the real SKU.
  3. Generate an independent caption track and double-check all numbers, units, and claims against your product listing / landing page.
  4. **Disclosure**: Enable **`AI-generated`** disclosure on TikTok / YouTube / EU (and keep visible first-contact disclosure for EU audiences); for domestic China posts, select the mandatory AI tag and add a visible corner notice.
     - For a commissioned review promoting a product in mainland China with a shopping link or another way to buy, prominently label the video “广告” (advertisement). Preview it on a phone with the product card visible. Keep both the ad label and the AI notice clear of captions and controls.
  5. If the U.S. endorsement in Step 1 requires a disclosure, show matching text when viewers first see and hear the recommendation. Preview the vertical export. Give viewers time to read the text, use strong contrast, and keep it clear of product cards, controls, and spec captions. Check it once muted and once with sound.
- **Output**: Export **`commerce_demo_15s.mp4`**.

---

## 4. Beginner Troubleshooting

1. **Hands look twitchy or warped**: Remove the hand-gesture clause and prompt `hands resting still on the desk, natural blinking and subtle head nods only`.
2. **Lip-sync slips on a tricky brand name**: Cut directly to your **real product close-up B-roll** during those 2 seconds—hides the lip-sync glitch while boosting buyer trust.
3. **Green-screen / background swap edges look jagged**: Avoid rough chroma-keying; test a 3-second transparent WebM or MOV compositing round-trip first before rendering the full clip.

---

## 5. 15-Second Pass/Fail Checklist

- [ ] **4-Axis QA**: Consistent face, natural lip-sync/gestures, clear voice delivery, accurate claims.
- [ ] **Real SKU match**: Spoken specs, product B-roll, and landing-page fold match 100%.
- [ ] **Safe duration**: Continuous talking clip ≤15s with zero exit/re-enter frame glitches.
- [ ] **Rights archived**: Host asset/consent, voice file, SKU spec proof, and final video stored together.

---

- For HeyGen Studio Voice Mirroring, use an authorized clean single-speaker recording and preview emphasis and pauses. For UK ads, match the actual SKU and substantiate depicted and spoken performance. [types](../../v2026.12.14/dimensions/types/highlights.md) · [UK advertising](../../v2026.12.14/dimensions/compliance/highlights.md)

## 6. Change Log (Latest 3 Entries)

- `2026-12-17` | [Gestures and anchor checks](../../v2026.12.17/dimensions/types/highlights.md)

- `2026-12-16` | Added the mainland China ad-label check for commissioned reviews with a purchase link. [Hebi enforcement case](../../inbox/2026-12-16/compliance-douyin-commissioned-review.md)
- `2026-12-15` | Added spoken and visible brand-relationship disclosures for U.S. endorsements, from script to export. [FTC evidence](../../inbox/2026-12-15/compliance-ftc-endorsement-disclosure.md)

---

## 7. Personal Field-Tested Notes (`[Field-Tested]` Protected Zone)

- `[Field-Tested-TBD]` Avatar tool/model, lip-sync rating, and real click/conversion results:
