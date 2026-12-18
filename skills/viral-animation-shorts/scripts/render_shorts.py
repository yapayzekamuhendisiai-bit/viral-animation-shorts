#!/usr/bin/env python3
"""
viral-animation-shorts — Deterministic 1080x1920 30fps MP4 Render Engine

Renders any skill-compliant HTML5 Canvas animation (shorts.html) into a broadcast-ready
YouTube Short:
  1) Captures every frame deterministically via window.__renderFrame(t) (zero dropped frames),
  2) Synthesizes crisp synced English narration (~181 WPM viral sweet spot via edge-tts, or
     uses your own --voice recording),
  3) Layers clean, zero-hiss modern tactile micro-SFX (pop, knock, stamp, ticks, marimba_win,
     marimba_dip, boom, snap) + -14 LUFS broadcast mastering.

Usage:
  python scripts/render_shorts.py shorts.html -o final_short.mp4
  python scripts/render_shorts.py shorts.html -o final_short.mp4 --voice my_voice.wav
"""
import argparse, base64, math, os, struct, subprocess, tempfile, wave
from pathlib import Path

def synth_clean_sfx(total_sec, sfx_events, sr=48000):
    """Zero-hiss, dry modern editorial micro-SFX synthesizer (no scratchy white-noise whooshes!)."""
    n_tot = int(math.ceil(total_sec * sr))
    buf = [0.0] * n_tot

    def add_tone(t_s, dur, fn, amp=0.18):
        i0 = max(0, int(t_s * sr))
        n = int(dur * sr)
        for k in range(n):
            idx = i0 + k
            if idx >= n_tot: break
            buf[idx] += fn(k / sr, k / max(1, n - 1)) * amp

    def pop_hi(t, u):
        env = min(1.0, t / 0.0025) * math.exp(-t / 0.024)
        ph = 2 * math.pi * (440 * t + 340 * (t - 0.018 * (1 - math.exp(-t / 0.018))))
        return (math.sin(ph) + 0.25 * math.sin(2 * ph) * math.exp(-t / 0.015)) * env

    def card_knock(t, u):
        env = min(1.0, t / 0.0015) * math.exp(-t / 0.028)
        ph = 2 * math.pi * (95 * t + 240 * 0.025 * (1 - math.exp(-t / 0.025)))
        return (math.sin(ph) + 0.30 * math.sin(2.5 * ph) * math.exp(-t / 0.012)) * env

    def stamp_heavy(t, u):
        env = min(1.0, t / 0.0012) * math.exp(-t / 0.045)
        ph = 2 * math.pi * (68 * t + 165 * 0.018 * (1 - math.exp(-t / 0.018)))
        return (math.sin(ph) + 0.35 * math.sin(2.2 * ph) * math.exp(-t / 0.012)) * env

    def marimba_win(t, u):
        env = min(1.0, t / 0.004) * math.exp(-t / 0.070)
        th = math.sin(2 * math.pi * (90 * t + 140 * 0.02 * (1 - math.exp(-t / 0.02)))) * math.exp(-t / 0.030)
        ch = 0.55 * math.sin(2 * math.pi * 523.25 * t) + 0.35 * math.sin(2 * math.pi * 783.99 * t)
        return (0.55 * th + 0.55 * ch) * env

    def marimba_dip(t, u):
        v = 0.0
        if t < 0.11:
            e1 = min(1.0, t / 0.002) * math.exp(-t / 0.036)
            v += 0.85 * math.sin(2 * math.pi * 329.63 * t) * e1
        if t >= 0.075:
            t2 = t - 0.075
            e2 = min(1.0, t2 / 0.002) * math.exp(-t2 / 0.058)
            v += math.sin(2 * math.pi * 246.94 * t2) * e2
        return v

    def crisp_snap(t, u):
        env = min(1.0, t / 0.0006) * math.exp(-t / 0.014)
        return (0.65 * math.sin(2 * math.pi * 1150 * t) * math.exp(-t / 0.006)
                + 0.40 * math.sin(2 * math.pi * 420 * t) * math.exp(-t / 0.012)) * env

    def boom(t, u):
        env = min(1.0, t / 0.012) * math.exp(-3.2 * u)
        ph = 2 * math.pi * (40 * t + 95 * 0.18 * (1 - math.exp(-t / 0.18)))
        return (math.sin(ph) + 0.22 * math.sin(2 * ph) * math.exp(-8 * u)) * env

    for ev in (sfx_events or []):
        t = float(ev.get("time", 0.0))
        tp = str(ev.get("type", "pop")).lower()
        if tp in ("boom", "impact"):
            add_tone(t, 0.85, boom, 0.32)
        elif tp in ("stamp", "thud", "box"):
            add_tone(t, 0.18, stamp_heavy, 0.26)
        elif tp in ("win", "chime", "marimba_win", "reveal"):
            add_tone(t, 0.24, marimba_win, 0.18)
        elif tp in ("dip", "marimba_dip", "drop"):
            add_tone(t, 0.24, marimba_dip, 0.20)
        elif tp in ("snap", "click", "tick"):
            add_tone(t, 0.06, crisp_snap, 0.18)
        elif tp in ("ticks", "counter"):
            for k, f0 in enumerate([620, 720, 840, 980]):
                add_tone(t + k * 0.055, 0.035, lambda tt, uu, f=f0: math.sin(2 * math.pi * f * tt) * math.exp(-tt / 0.009), 0.14)
        elif tp in ("knock", "card", "whoosh", "transition"):
            add_tone(t, 0.11, card_knock, 0.20)
        else:
            add_tone(t, 0.10, pop_hi, 0.18)
    return buf

def tts_line_to_mp3(text, out_mp3, voice="en-US-AndrewMultilingualNeural", rate="+12%"):
    subprocess.run([
        "python", "-m", "edge_tts",
        "--voice", voice,
        f"--rate={rate}",
        "--text", text,
        "--write-media", out_mp3
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def build_audio_track(meta, tmpdir, out_wav, voice_override=None, tts_voice="en-US-AndrewMultilingualNeural", tts_rate="+12%"):
    sr = 48000
    total_sec = float(meta["duration"])
    n_tot = int(math.ceil(total_sec * sr))
    voice_buf = [0.0] * n_tot

    if voice_override:
        v_wav = os.path.join(tmpdir, "user_voice.wav")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", voice_override,
            "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", v_wav
        ], check=True)
        with wave.open(v_wav, "rb") as wf:
            raw = wf.readframes(wf.getnframes())
        samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
        for i, s in enumerate(samps[:n_tot]):
            voice_buf[i] = s / 32768.0
    else:
        lines = meta.get("lines", [])
        for idx, ln in enumerate(lines):
            txt = ln.get("text", "").strip()
            if not txt: continue
            st = float(ln["start"])
            next_st = float(lines[idx+1]["start"]) - 0.06 if idx + 1 < len(lines) else total_sec - 0.12
            max_slot = max(0.35, next_st - st)

            mp3_p = os.path.join(tmpdir, f"tts_{idx:02d}.mp3")
            wav_p = os.path.join(tmpdir, f"tts_{idx:02d}.wav")
            tts_line_to_mp3(txt, mp3_p, voice=tts_voice, rate=tts_rate)
            subprocess.run([
                "ffmpeg", "-y", "-v", "error", "-i", mp3_p,
                "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", wav_p
            ], check=True)
            with wave.open(wav_p, "rb") as wf:
                raw = wf.readframes(wf.getnframes())
            samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
            # Trim ONLY outer silence safely (never clips mid-sentence words!)
            thr = 160
            s_idx = 0
            while s_idx < len(samps) and abs(samps[s_idx]) < thr: s_idx += 1
            e_idx = len(samps)
            while e_idx > s_idx and abs(samps[e_idx - 1]) < thr: e_idx -= 1
            s_idx = max(0, s_idx - int(0.015 * sr))
            e_idx = min(len(samps), e_idx + int(0.025 * sr))
            samps = samps[s_idx:e_idx]
            dur_line = len(samps) / sr
            if dur_line > max_slot and dur_line > 0.2:
                wav_trim = os.path.join(tmpdir, f"tts_{idx:02d}_trim.wav")
                wav_fit  = os.path.join(tmpdir, f"tts_{idx:02d}_fit.wav")
                with wave.open(wav_trim, "wb") as wf:
                    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
                    wf.writeframes(struct.pack("<" + "h" * len(samps), *samps))
                ratio = min(1.35, dur_line / max_slot)
                subprocess.run([
                    "ffmpeg", "-y", "-v", "error", "-i", wav_trim,
                    "-af", f"atempo={ratio:.3f}", "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", wav_fit
                ], check=True)
                with wave.open(wav_fit, "rb") as wf:
                    raw = wf.readframes(wf.getnframes())
                samps = struct.unpack("<" + "h" * (len(raw) // 2), raw)
            i0 = int(st * sr)
            for k, s in enumerate(samps):
                pos = i0 + k
                if pos >= n_tot: break
                voice_buf[pos] = max(-1.0, min(1.0, voice_buf[pos] + (s / 32768.0)))

    sfx_buf = synth_clean_sfx(total_sec, meta.get("sfx", []), sr=sr)
    raw_mix = os.path.join(tmpdir, "raw_mix.wav")
    stereo = bytearray()
    for i in range(n_tot):
        v = max(-0.98, min(0.98, voice_buf[i] * 0.92 + sfx_buf[i]))
        iv = int(v * 32767)
        stereo.extend(struct.pack("<hh", iv, iv))
    with wave.open(raw_mix, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(stereo)

    # Broadcast studio mastering (-14 LUFS)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_mix,
        "-af", "highpass=f=75,equalizer=f=145:t=q:w=1.1:g=2.0,equalizer=f=320:t=q:w=1.5:g=-1.8,equalizer=f=2800:t=q:w=1.2:g=2.0,acompressor=threshold=-20dB:ratio=2.4:attack=10:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7",
        "-ar", str(sr), "-ac", "2", "-c:a", "pcm_s16le", out_wav
    ], check=True)

def launch_browser(p):
    for ch in ("msedge", "chrome", None):
        try:
            kwargs = {"headless": True}
            if ch: kwargs["channel"] = ch
            return p.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError("No Chromium/Edge/Chrome found! Run 'playwright install chromium'.")

def render_mp4(html_path, out_mp4, voice_override=None, tts_voice="en-US-AndrewMultilingualNeural", tts_rate="+12%", fps_override=None):
    from playwright.sync_api import sync_playwright

    html_abs = Path(html_path).resolve()
    assert html_abs.exists(), f"HTML not found: {html_abs}"
    out_abs = Path(out_mp4).resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="en_shorts_render_") as tmpdir:
        with sync_playwright() as p:
            browser = launch_browser(p)
            page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            page.goto(html_abs.as_uri(), wait_until="load")
            page.wait_for_timeout(200)

            has_api = page.evaluate("() => typeof window.__renderFrame === 'function' && !!window.__SHORTS_META")
            assert has_api, "HTML must expose window.__SHORTS_META and window.__renderFrame(t)!"
            meta = page.evaluate("() => window.__SHORTS_META")

            duration = float(meta["duration"])
            fps = int(fps_override or meta.get("fps", 30))
            total_frames = int(round(duration * fps))
            print(f"[1/2] Building synced audio & clean SFX ({duration:.2f}s, {len(meta.get('lines', []))} lines)...")
            audio_wav = os.path.join(tmpdir, "master_audio.wav")
            build_audio_track(meta, tmpdir, audio_wav, voice_override=voice_override, tts_voice=tts_voice, tts_rate=tts_rate)

            print(f"[2/2] Rendering deterministic 1080x1920 @ {fps}fps ({total_frames} frames)...")
            enc = subprocess.Popen([
                "ffmpeg", "-y", "-v", "error",
                "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(fps), "-i", "-",
                "-i", audio_wav,
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "256k",
                "-shortest", str(out_abs)
            ], stdin=subprocess.PIPE)

            for fidx in range(total_frames):
                t = fidx / float(fps)
                data_url = page.evaluate("""(t) => {
                    window.__renderFrame(t);
                    const cv = document.querySelector('canvas');
                    return cv.toDataURL('image/jpeg', 0.96);
                }""", t)
                enc.stdin.write(base64.b64decode(data_url.split(",", 1)[1]))
                if (fidx + 1) % (fps * 5) == 0:
                    print(f"   {(fidx+1)/fps:5.1f}s / {duration:.1f}s rendered...")

            enc.stdin.close()
            enc.wait()
            browser.close()
            assert enc.returncode == 0, f"FFmpeg exited with code {enc.returncode}"

    print(f"DONE -> {out_abs} ({out_abs.stat().st_size/1e6:.2f} MB)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="Path to skill-compliant shorts.html")
    ap.add_argument("-o", "--output", default="final_short.mp4", help="Output MP4 path")
    ap.add_argument("--voice", default=None, help="Optional custom narration audio (.wav/.mp3)")
    ap.add_argument("--tts-voice", default="en-US-AndrewMultilingualNeural", help="Edge-TTS English voice")
    ap.add_argument("--tts-rate", default="+12%", help="Edge-TTS rate (~181 WPM sweet spot)")
    ap.add_argument("--fps", type=int, default=30, help="Frame rate (default 30)")
    args = ap.parse_args()
    render_mp4(args.html, args.output, voice_override=args.voice, tts_voice=args.tts_voice, tts_rate=args.tts_rate, fps_override=args.fps)
