---
name: viral-animation-shorts
description: >
  Data-driven English viral YouTube Shorts animation director skill built from deep analysis of
  5,965 pure-English animation Shorts across 244 channels (800 scanned), 36 controlled same-channel
  Winner-vs-Flop spoken transcripts, and 36 frame-by-frame OpenCV visual audits — fused with Pixar's
  storytelling rules and Disney's 12 principles of animation. Always pitches 3 genuinely distinct
  visual themes first, writes high-retention simulation-hook scripts, builds continuous-camera
  cinematic 9:16 HTML5 Canvas animations (zero PowerPoint slides, zero dark-neon slop), self-inspects
  9 rendered frames with vision before finalizing, and renders broadcast-ready 1080x1920 MP4 video
  with synced English voiceover and clean modern micro-SFX.
---

# Viral Animation Shorts Director Skill (Global English Edition — Data + Pixar + Disney Craft)

Engineered from real multi-modal data across **5,965 English animation Shorts (244 channels)**, **36 matched same-channel Winner-vs-Flop full transcripts**, and **36 OpenCV frame-by-frame visual audits** — combined with **Pixar's Storytelling Rules** and **Disney's 12 Principles of Animation**.

---

## 0. MANDATORY 3-STAGE DIRECTOR WORKFLOW (NEVER SKIP!)

When the user asks for an animated YouTube Short on any topic, **never jump blindly into code.** Follow this strict 3-stage studio pipeline:

### STAGE 1 — Visual Art Direction Pitch (3 Distinct Themes First!)
*(Skip only if the user explicitly says "skip theme selection, generate directly".)*

Before spending tokens on full animation & rendering, pitch **3 genuinely different visual art directions** tailored to the topic (NEVER 3 recolors of the same layout — each must differ in **art style, lighting mood, camera perspective, and color palette**!):
1. **Theme A — Warm Editorial Storybook / Pixar-Lite:** Soft sunlit/golden-hour layered worlds, expressive round-eyed characters, subtle warm rim lighting, paper-grain depth (`mean brightness ~0.55`, `saturation ~0.38`).
2. **Theme B — Tactile Retro Comic / Vintage Print:** Halftone texture, bold ink outlines, vibrant warm ochre/teal/coral color blocks, expressive dynamic camera angles (`saturation ~0.42`).
3. **Theme C — Clean Tactile Cutaway / Architectural Diorama:** Cross-section engineering or miniature paper-craft world with crisp shadows, sunlit cutaway interiors, and living mechanical detail (`brightness ~0.58`, `saturation ~0.36`).

**Visual Preview Rule:**
- In agent/terminal environments (Claude Code, Codex, Cursor, Antigravity): Render a single 3-panel preview PNG (`theme_pitch.png`) showing the topic's actual opening frame in all 3 distinct styles side-by-side and ask the user to pick `A / B / C` (or request changes) BEFORE building the full video.
- In web chat (`claude.ai` / `chatgpt.com`): Present the 3 styles cleanly with hex palettes, visual hook composition, and ask the user to choose before coding.

---

### STAGE 2 — Build the Continuous-Camera Cinematic Animation (`shorts.html`)
Build a deterministic, single-file `1080×1920` HTML5 Canvas animation (`shorts.html`) exposing:
- `window.__SHORTS_META = { duration, fps: 30, title, lines: [{start, end, text, highlight}], sfx: [{time, type}] }`
- `window.__renderFrame(t)` — deterministic pure function rendering exact frame at time `t` seconds (zero `Date.now()`, zero `Math.random()` inside render loop — use seeded PRNG!).

Strictly obey **ALL 5 Core Laws** below (Sections 1–5).

---

### STAGE 3 — MANDATORY 9-FRAME VISION SELF-QA & FIX LOOP
*(In agent/terminal environments, blind delivery without visual self-inspection is FORBIDDEN!)*

1. Generate the 3×3 QA contact sheet (with YouTube Shorts red safe-zone lines + automatic brightness/dark-void/saturation audit):
   ```bash
   python scripts/qa_contact_sheet.py shorts.html -o qa_grid.png
   ```
2. **INSPECT `qa_grid.png` WITH YOUR OWN VISION TOOL** and score every single frame ruthlessly against these 7 Pass/Fail gates:
   - **Zero Dark-Void / AI Neon Slop (INSTANT FAIL):** Does ANY frame show a lone glowing object, floating eye, or generic stick figure sitting on an empty dark/black void (`dark_void > 25%`)? If YES → **REJECT & REDRAW** with a rich 3-layer lit world (sky/atmosphere + midground architecture/landscape + hero foreground)!
   - **YouTube Shorts Safe-Zone:** Zero text, faces, or key props inside the bottom `18%` (`y > 1575`) or right `16%` (`x > 907`) YouTube UI zone.
   - **Subtitle Integrity:** Zero clipped/overflowing words at left/right edges (`maxWidth <= 840px`, centered at `y = 1410–1490`, 2–4 words per beat, never covering character faces).
   - **Cinematic Continuity:** Transitions between frames must show physical camera motion, morphs, or foreground wipes — ZERO abrupt PowerPoint slide cuts or empty transition frames.
   - **Brightness & Palette Discipline:** Mean brightness `>= 0.45`, balanced saturation `0.32–0.46` (no blinding neon, no muddy gray).
   - **Character & World Consistency:** Same character proportions, clothing, palette, and art style across all 9 frames.
   - **Scroll-Stop Test:** *"If I froze frame 1 on my phone, would I stop scrolling?"*
3. If ANY defect is found, list the exact frame timestamps & bugs, fix `shorts.html`, re-run `qa_contact_sheet.py`, and re-verify visually (up to 2 repair passes).
4. Once visually approved, render the final YouTube-ready `1080×1920 30fps MP4` with synced English voiceover (~181 WPM) and clean zero-hiss micro-SFX:
   ```bash
   python scripts/render_shorts.py shorts.html -o final_short.mp4
   ```

---

## 1. GLOBAL DURATION LAW (5,965-Short Dataset)

**NEVER land in the 35–50 second "Death Valley"** (median views collapse **6.5x** from `68.7K` down to `10.5K`, and `1M+` viral probability gets cut in half!).

Choose **ONE** of the two proven global peaks before writing a single word:
- **Mode 1 — Punchy Micro-Explainer (`18–28 seconds`, ~55–85 words):** Best for one razor-sharp mind-blowing fact, paradox, or visual reveal. Target `22–26s`.
- **Mode 2 — Full Pixar Story Arc (`55–64 seconds`, ~165–190 words):** Best for engineering journeys, historical mysteries, or documentary explainers. Target `57–62s`.

---

## 2. SCRIPT & PIXAR STORYTELLING LAWS (36 Controlled Same-Channel Scripts)

1. **Zero-Delay Simulation Hook (`0.0s – 3.0s`):**
   - Start speaking at `t = 0.0–0.15s`. ZERO *"Did you know..."*, *"Have you ever wondered..."*, or *"Today we're going to talk about..."*!
   - **Proven #1 Winner Pattern (`22.2%` Winners vs `0.0%` Flops!):** Drop the viewer directly into a concrete physical simulation or mysterious character action:
     - *"If you dig a tunnel under the ocean, your drill can never come back."*
     - *"The moment you swallow a pill, it begins a dangerous race through your body."*
     - *"He built the king's castle stairs crooked on purpose."*
   - **NO Cold Number Dumps in Second 1 (`38.9%` Flops vs `11.1%` Winners):** Paint the human/visual scene FIRST; introduce concrete measurements *after* second 4 once curiosity is locked.
2. **Pixar's Story Spine + "BUT / THEREFORE" Causality (Kill "And Then" Lists!):**
   - Every beat MUST connect to the next via **conflict or consequence** (`But...`, `So...`, `Because of that...`, `Until...`, `The catch is...`) — NEVER flat list transitions (`And then...`, `Also...`, `Another thing...` — `2.25x` more common in flops!).
   - **3-Act Micro-Architecture:**
     - **0–15%:** Concrete Simulation / Strange Action + Instant Visual Question.
     - **15–70%:** Escalating Obstacle / Twist (*"But here's the problem..."*) with physical stakes (failure, danger, irreversible consequence, or visual surprise).
     - **70–100%:** The Aha! Reveal + Crisp Visual Resolution (or seamless loop back into second `0.0`).
3. **Speaking Pace & Grade-5 Clarity:**
   - Write for **178–190 WPM** (viral median: `181.1 WPM` vs `172.7 WPM` in flops).
   - Short, vivid conversational words (avg word length `<= 4.5` chars). Zero academic jargon — translate every technical concept into a physical picture!
4. **NO Begging Outros:** Never waste the final 3 seconds saying *"Like and subscribe for more!"* End sharply on the punchline/revelation or loop seamlessly into the opening line.
5. **YouTube Title Rule (`2.45x` view lift):** Deliver a suggested title `<= 45 characters`, punchy, curiosity-driven, zero bloat.

---

## 3. DISNEY'S 12 PRINCIPLES OF ANIMATION (Canvas/Code Implementation)

Every animated object, character, and camera move MUST feel **alive and tactile** (OpenCV winners have **+11% higher continuous motion** than flops):
1. **Anticipation:** Before any pop, leap, or zoom, pull back `10–15%` in the opposite direction for `100–140ms`.
2. **Squash & Stretch:** Apply volume-preserving `scaleX / scaleY` elasticity (`1.12 / 0.89`) on landings, pops, and bounces.
3. **Slow In / Slow Out (Zero Linear Motion):** Use `easeOutBack`, `easeInOutCubic`, or spring physics (`1 - exp(-6t) * cos(12t)`) for EVERY movement.
4. **Follow-Through & Overlapping Action:** Scarves, smoke puffs, water waves, leaves, sparkles, and trailing elements lag `80–160ms` behind primary motion and settle smoothly.
5. **Living Idle Motion (Zero Frozen Frames):** Even during calm beats, keep clouds drifting, characters breathing/blinking every `2.8–4.0s`, water rippling, light dust floating, and subtle handheld camera drift (`±3px`).
6. **Staging & 3-Layer Parallax Depth:** Every single shot MUST have **3 distinct depth layers** moving at different parallax speeds (`0.3x` sky/backdrop → `0.7x` midground world → `1.0x` hero subject + `1.25x` foreground framing elements).

---

## 4. TRUE CINEMATIC TRANSITIONS (ZERO POWERPOINT SLIDE CUTS!)

OpenCV analysis proved viral winners average **`~2.3` deliberate scene shifts per 10s** (~1 rich living shot every `4s`) — NEVER chaotic slideshow jumps! Use **physical camera transitions** between beats:
- **Match-Cut Morph:** A sun disk expands & morphs into a glowing brass lens, an eyeball iris, or a rotating gear of the next scene.
- **Through-the-Portal Camera Push:** Zoom smoothly *into* a character's pupil, a keyhole, a tunnel mouth, or a window to emerge seamlessly inside the next world.
- **Continuous Vertical / Horizontal Camera Dolly:** Pan smoothly from sky → clouds → city rooftop → underground cross-section on one unified world canvas.
- **Foreground Wipe:** A passing train, wave crest, cloud bank, or giant ship hull sweeps full-frame across the lens, revealing the next scene cleanly behind it.

---

## 5. ANTI-SLOP VISUAL & AUDIO LAWS (36 OpenCV Videos)

- **Bright, Inviting Worlds (`mean brightness 0.48–0.65`):** Warm sky gradients, sunlit interiors, cream/paper textures, golden-hour atmospheres. Even night scenes must use rich atmospheric indigo/violet/warm-window-glow — NEVER pitch-black void (`dark_void_pct < 18%`).
- **Balanced Editorial Saturation (`0.32–0.46`):** Cohesive 4–5 color palette per video. ZERO radioactive neon cyan/magenta glow on black.
- **Dynamic Karaoke / Keyword Subtitles:** 2–4 words per chunk, thick dark readability outline (`6–8px`), highlight the 1 emotional/power word in warm gold (`#FACC15`) or theme accent, animated spring pop-in (`90ms`), locked strictly inside safe zone (`x: 120..900`, `y: 1380..1500`).
- **Clean Tactile Audio:** Synced English voiceover (`en-US-AndrewMultilingualNeural` `+12%` or user's `--voice`), paired sparingly (`~1 SFX per 3–4s`) with dry, zero-hiss micro-SFX (`pop`, `knock`, `stamp`, `ticks`, `marimba_win`, `marimba_dip`, `boom`, `snap`).
