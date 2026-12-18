# Viral Animation Shorts — Free Open-Source AI Director Skill (Claude & ChatGPT / Codex)

**Stop getting dark, lifeless, PowerPoint-slide AI animations.**

This free open-source Agent Skill was engineered from a multi-modal analysis of **5,965 pure-English animation Shorts across 244 YouTube channels** (800 scanned), **36 controlled same-channel Winner-vs-Flop spoken transcripts**, and **36 frame-by-frame OpenCV visual audits** — fused with **Pixar's Storytelling Rules** and **Disney's 12 Principles of Animation**.

---

## 10-Second Install

### Option 1 — One-Sentence Install (Claude Code / OpenAI Codex / Cursor / Antigravity)
Paste this single line into your agent:
```text
Install the skill from https://github.com/yapayzekamuhendisiai-bit/viral-animation-shorts
```

### Option 2 — Claude Code Marketplace
Open **Plugins → Add Marketplace** and paste:
```text
yapayzekamuhendisiai-bit/viral-animation-shorts
```

### Usage
Open a fresh chat and write a simple one-sentence prompt:
```text
Make a YouTube Shorts animation explaining why medieval castles had crooked stairs. Render it as a 1080x1920 MP4 with English voiceover, subtitles, and clean SFX.
```

---

## What Makes This Skill Different?

1. **3-Theme Visual Pitch Gate (No Wasted Tokens):** Before writing a single line of animation code, the AI draws **3 genuinely distinct visual art directions** side-by-side and waits for you to pick (or revise) the style.
2. **Data-Proven Script & Pixar Story Spine:** Enforces the proven **Simulation Hook** (`22.2%` of viral winners vs `0.0%` of same-channel flops), skips the **35–50s Death Valley** (where median views collapse `6.5x`), targets **~181 WPM** grade-5 clarity, and connects every beat with *"But / Therefore"* causality instead of flat *"And then"* lists.
3. **Disney 12 Principles + True Cinematic Transitions:** Continuous camera motion (match-cuts, eye/portal zooms, parallax dollies, foreground wipes), anticipation, squash & stretch, follow-through, and bright 3-layer worlds (`brightness >= 0.48`, `dark_void < 18%`).
4. **9-Frame Vision Self-Inspection Gate:** Before exporting MP4, runs `scripts/qa_contact_sheet.py` to capture a 3×3 contact sheet with YouTube Shorts safe-zone guides + automated anti-slop telemetry, inspects its own work with vision, fixes any bugs, and only then renders the final `1080×1920 30fps MP4` via `scripts/render_shorts.py`.

---

## Key Research Findings (Summary)

| Metric | Viral Winners | Same-Channel Flops | Evidence |
| :--- | :---: | :---: | :--- |
| **Sweet-Spot Duration** | **15–29s** (`68.7K` med) or **55–64s** (`32.2K` med) | **35–49s Death Valley** (`10.5K` med) | `n = 5,965` Shorts (`6.5x` drop in valley) |
| **Simulation Hook (`If you / Imagine / The moment...`)** | **22.2%** | **0.0%** | `36` matched same-channel scripts |
| **Cold Number Dump in First 3 Seconds** | **11.1%** | **38.9%** | `36` matched same-channel scripts |
| **Speaking Pace** | **181.1 WPM** | **172.7 WPM** | `36` matched same-channel scripts |
| **Boring `"And then / Also"` Connectors** | **0.08 / 100w** | **0.18 / 100w** | `2.25x` lower in winners |
| **Empty Dark Void Background (`V < 0.15`)** | **8.2% med (14.0% avg)** | **10.6% med (18.1% avg)** | `36` OpenCV frame-by-frame videos |
| **Mean Brightness** | **0.54** | **0.47** | `+15%` brighter worlds win |
| **Short Title (`<= 45 chars`)** | **47,875 med views** | **19,529 med views** (`>45 chars`) | `2.45x` view lift (`n = 5,965`) |

Full dataset breakdown: [GLOBAL_ANALYSIS_REPORT.md](./GLOBAL_ANALYSIS_REPORT.md)

---

## Requirements (for local MP4 rendering)
- Python 3.10+ (`pip install playwright pillow numpy edge-tts`)
- FFmpeg on `PATH`
- Microsoft Edge, Google Chrome, or `playwright install chromium`

MIT License — 100% free to use, fork, and remix.
