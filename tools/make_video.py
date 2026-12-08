#!/usr/bin/env python3
"""Render a 9:16 faceless horror short from a story.json.

Pipeline: free neural TTS (edge-tts) -> AI backgrounds (Pollinations, free, no key)
-> Ken Burns + grade + grain + flicker -> word-synced captions + SMS/title overlays
-> procedural SFX mix -> loudness-normalized MP4 (1080x1920, 30 fps, H.264/AAC).

Usage:
  python3 tools/make_video.py stories/001-mom-forgot-keys/story.json
  python3 tools/make_video.py STORY --preview        # 540x960, fast check
  python3 tools/make_video.py STORY --no-ai-images   # offline placeholder backgrounds
"""
import argparse
import asyncio
import hashlib
import json
import math
import os
import ssl
import base64, io
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sfx  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"
W, H, FPS = 1080, 1920, 30
SR = sfx.SR
MIN_LEN, MAX_LEN = 25.0, 40.0

CA_FILE = next((p for p in (os.environ.get("SSL_CERT_FILE"), os.environ.get("REQUESTS_CA_BUNDLE"),
                            "/root/.ccr/ca-bundle.crt") if p and os.path.exists(p)), None)


def log(*a):
    print("[make_video]", *a, flush=True)


def h(s, n=12):
    return hashlib.sha1(s.encode()).hexdigest()[:n]


def norm_word(w):
    return "".join(c for c in w.lower() if c.isalnum())


# ------------------------------------------------------------------ fonts

def font(name, size):
    cands = {
        "display": [FONT_DIR / "Anton-Regular.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
        "ui_bold": ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", FONT_DIR / "Anton-Regular.ttf"],
        "ui": ["/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
               "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", FONT_DIR / "Anton-Regular.ttf"],
    }[name]
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(str(c), size)
    return ImageFont.load_default()


# ------------------------------------------------------------------ TTS

KOKORO_DIR = Path(os.environ.get("KOKORO_DIR", Path.home() / ".cache" / "kokoro"))
KOKORO_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
_kokoro = None


_NUM = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
        "eighteen nineteen twenty").split()


def _n(n):
    if n <= 20:
        return _NUM[n]
    t = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty"}[n // 10 * 10]
    return t + ("-" + _NUM[n % 10] if n % 10 else "")


def _clock(m):
    """'3:07 a.m.' -> 'seven minutes past three in the morning' (spoken form only; captions keep digits)."""
    h, mi, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3).replace(".", "").lower()
    base = h % 12 or 12
    if mi > 30:
        base, mi, rel = base % 12 + 1, 60 - mi, "to"
    else:
        rel = "past"
    if m.group(2) is None or (mi == 0):
        hour = _n(base) + (" o'clock" if m.group(2) else "")
    elif mi == 15:
        hour = f"quarter {rel} {_n(base)}"
    elif mi == 30:
        hour = f"half past {_n(base)}"
    elif mi % 5 == 0:
        hour = f"{_n(mi)} {rel} {_n(base)}"
    else:
        hour = f"{_n(mi)} minute{'s' if mi != 1 else ''} {rel} {_n(base)}"
    if ap == "am":
        part = "in the morning"
    else:
        part = "in the afternoon" if h % 12 < 6 or h == 12 else ("in the evening" if h % 12 < 9 else "at night")
    return f"{hour} {part}"


def _part_of_day(h, ap):
    """Owner rule (5.11): never show 'a.m./p.m.'; write '3:23 in the morning', '4:35 in the afternoon'."""
    h12 = h % 12
    if ap == "am":
        return "in the morning"
    if h12 < 6 or h == 12:
        return "in the afternoon"
    return "in the evening"


def written(text):
    """'3:23 a.m.' -> '3:23 in the morning', '4:35 p.m.' -> '4:35 in the afternoon' (all on-screen text and captions)."""
    import re

    def f(m):
        h, mi, ap = int(m.group(1)), m.group(2), m.group(3).replace(".", "").lower()
        return f"{h}" + (f":{mi}" if mi else "") + " " + _part_of_day(h, ap)
    return re.sub(r"\b(\d{1,2})(?::(\d{2}))?\s?([ap]\.?m\.?)(?=[\s,;:!?)\u2026]|$)", f, text, flags=re.I)


def _written_to_clock(m):
    h, mi, part = int(m.group(1)), m.group(2), m.group(3).lower()
    ap = "am" if part == "in the morning" else ("pm" if part in ("in the afternoon", "in the evening") else ("pm" if 9 <= h <= 11 else "am"))
    class _M:
        def group(self, i):
            return {1: str(h), 2: mi, 3: ap}[i]
    return _clock(_M())


def spoken(text):
    """Make clock times sound natural for the narrator. Text without times is returned unchanged."""
    import re
    text = re.sub(r"\b(\d{1,2})(?::(\d{2}))? (in the morning|in the afternoon|in the evening|at night)\b", _written_to_clock, text, flags=re.I)
    return re.sub(r"\b(\d{1,2})(?::(\d{2}))?\s?([ap]\.?m\.?)(?=[\s,;:!?)]|$)", lambda m: _clock(m) + ("." if m.group(3).endswith(".") and False else ""), text, flags=re.I)


def kokoro_tts(text, voice, speed, cache):
    """Kokoro (Apache-2.0) narration; word times estimated from text (no native boundaries)."""
    global _kokoro
    key = h(f"kokoro|{spoken(text)}|{voice}|{speed}")
    wav, meta = cache / f"tts_{key}.wav", cache / f"tts_{key}.json"
    if not (wav.exists() and meta.exists()):
        import soundfile as sf
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            KOKORO_DIR.mkdir(parents=True, exist_ok=True)
            for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
                if not (KOKORO_DIR / f).exists():
                    log(f"downloading {f}")
                    subprocess.run(["curl", "-sSL", "--retry", "4", "-o", str(KOKORO_DIR / f), KOKORO_URL + f], check=True)
            _kokoro = Kokoro(str(KOKORO_DIR / "kokoro-v1.0.onnx"), str(KOKORO_DIR / "voices-v1.0.bin"))
        # one call per sentence: exact sentence starts, word timing only estimated inside a short sentence
        import re
        sentences = [x for x in re.split(r"(?<=[.!?:])\s+", text.strip()) if x]
        chunks, words, cur = [], [], 0.0
        for sent in sentences:
            # British voices (bf_*/bm_*) need British pronunciation
            seg, sr = _kokoro.create(spoken(sent), voice=voice, speed=speed, lang="en-gb" if voice[:2] in ("bf", "bm") else "en-us")
            a = np.abs(seg)
            nz = np.nonzero(a > 0.01)[0]
            if len(nz):
                seg = seg[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.05 * sr)]
            dur = len(seg) / sr
            toks = sent.split()
            weights = [max(2, sum(c.isalnum() for c in w)) + (3 if w[-1] in ",;" else 0) for w in toks]
            unit = dur / max(1, sum(weights))
            t = cur
            for w, wt in zip(toks, weights):
                words.append((t, max(2, sum(c.isalnum() for c in w)) * unit, w.strip('.,!?:;"')))
                t += wt * unit
            gap = np.zeros(int(0.28 * sr), dtype=np.float32)  # natural pause between sentences
            chunks += [seg.astype(np.float32), gap]
            cur += dur + len(gap) / sr
        audio = np.concatenate(chunks[:-1]) if chunks else np.zeros(1, np.float32)
        sf.write(str(wav), audio, sr)
        meta.write_text(json.dumps(words))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(pcm, dtype=np.float32).copy(), [tuple(w) for w in json.loads(meta.read_text())]


_qwen = None
QWEN_REPO = os.environ.get("QWEN_TTS_REPO", "Qwen/Qwen3-TTS-12Hz-1.7B-Base")
QWEN_REF = ROOT / "assets" / "voices" / "night-narrator.wav"
QWEN_REF_TEXT = ROOT / "assets" / "voices" / "night-narrator.txt"


def qwen_tts(text, cache):
    """Qwen3-TTS (Apache-2.0) narration cloned from an AI-designed reference voice (assets/voices).
    Deep, hushed, trembling narrator. CPU: about 4-5x slower than real time. One call per sentence."""
    global _qwen
    ref_text = QWEN_REF_TEXT.read_text().strip()
    key = h(f"qwen|{spoken(text)}|{QWEN_REPO}|{h(ref_text)}")
    wav, meta = cache / f"tts_{key}.wav", cache / f"tts_{key}.json"
    if not (wav.exists() and meta.exists()):
        import re
        import soundfile as sf
        import torch
        if _qwen is None:
            from qwen_tts import Qwen3TTSModel
            torch.set_num_threads(os.cpu_count() or 4)
            log(f"loading {QWEN_REPO} (first use downloads the model)")
            _qwen = Qwen3TTSModel.from_pretrained(QWEN_REPO, device_map="cpu", dtype=torch.bfloat16)
        sentences = [x for x in re.split(r"(?<=[.!?:])\s+", text.strip()) if x]
        chunks, words, cur, sr = [], [], 0.0, 24000
        for sent in sentences:
            with torch.inference_mode():
                w, sr = _qwen.generate_voice_clone(text=spoken(sent), language="English",
                                                   ref_audio=str(QWEN_REF), ref_text=ref_text)
            seg = np.asarray(w[0], dtype=np.float32)
            nz = np.nonzero(np.abs(seg) > 0.01)[0]
            if len(nz):
                seg = seg[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.05 * sr)]
            dur = len(seg) / sr
            toks = sent.split()
            weights = [max(2, sum(c.isalnum() for c in x)) + (3 if x[-1] in ",;" else 0) for x in toks]
            unit = dur / max(1, sum(weights))
            t = cur
            for x, wt in zip(toks, weights):
                words.append((t, max(2, sum(c.isalnum() for c in x)) * unit, x.strip('.,!?:;"')))
                t += wt * unit
            gap = np.zeros(int(0.35 * sr), dtype=np.float32)
            chunks += [seg, gap]
            cur += dur + len(gap) / sr
        audio = np.concatenate(chunks[:-1]) if chunks else np.zeros(1, np.float32)
        sf.write(str(wav), audio, sr)
        meta.write_text(json.dumps(words))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(pcm, dtype=np.float32).copy(), [tuple(w) for w in json.loads(meta.read_text())]


def tts(text, voice, rate, pitch, cache):
    """Return (mono float32 audio, [(start_s, dur_s, word)])."""
    key = h(f"{text}|{voice}|{rate}|{pitch}")
    mp3, meta = cache / f"tts_{key}.mp3", cache / f"tts_{key}.json"
    if not (mp3.exists() and meta.exists()):
        import certifi
        import edge_tts
        if CA_FILE:  # agent/corporate proxies re-sign TLS; edge-tts pins certifi
            certifi.where = lambda: CA_FILE
            import edge_tts.communicate as ec
            if hasattr(ec, "certifi"):
                ec.certifi.where = lambda: CA_FILE

        async def run():
            com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary",
                                       proxy=os.environ.get("HTTPS_PROXY") or None)
            words, buf = [], bytearray()
            async for ch in com.stream():
                if ch["type"] == "audio":
                    buf += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
            return bytes(buf), words

        for attempt in range(4):
            try:
                audio, words = asyncio.run(run())
                break
            except Exception as e:  # network hiccups
                log(f"TTS retry {attempt + 1}: {e}")
                time.sleep(2 ** attempt)
        else:
            raise SystemExit("TTS failed after retries")
        mp3.write_bytes(audio)
        meta.write_text(json.dumps(words))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(pcm, dtype=np.float32).copy(), [tuple(w) for w in json.loads(meta.read_text())]


# ------------------------------------------------------------------ images

PLACEHOLDERS = []   # prompts whose image could not be fetched (rate limit); the film must not be published with them


def fetch_image(prompt, cache, offline):
    key = h(prompt)
    path = cache / f"img_{key}.jpg"
    if path.exists():
        return Image.open(path).convert("RGB")
    if not offline and os.environ.get("CLOUDFLARE_ACCOUNT_ID"):
        # Cloudflare Workers AI, best model first (the API token is added to the request by the environment's network secret).
        # lucid-origin and phoenix give far better 9:16 frames than flux-schnell; flux stays as the last Cloudflare fallback.
        models = [("@cf/leonardo/lucid-origin", {"width": 768, "height": 1344}),
                  ("@cf/leonardo/phoenix-1.0", {"width": 768, "height": 1344}),
                  ("@cf/black-forest-labs/flux-1-schnell", {"steps": 6})]
        quota_done = False
        for model, extra in models:
            if quota_done:
                break
            for attempt in range(2):
                try:
                    body = {"prompt": prompt[:2000]}
                    body.update(extra)
                    req = urllib.request.Request(
                        "https://api.cloudflare.com/client/v4/accounts/" + os.environ["CLOUDFLARE_ACCOUNT_ID"] + "/ai/run/" + model,
                        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
                    ctx = ssl.create_default_context(cafile=CA_FILE) if CA_FILE else None
                    with urllib.request.urlopen(req, timeout=150, context=ctx) as r:
                        raw = r.read()
                        ctype = r.headers.get("Content-Type", "")
                    if raw[:2] == b"\xff\xd8" or raw[:4] == b"\x89PNG" or ctype.startswith("image/"):
                        data = raw                     # some models return the image bytes directly
                    else:
                        d = json.loads(raw)
                        if not d.get("success"):
                            raise RuntimeError(str(d.get("errors"))[:120])
                        data = base64.b64decode(d["result"]["image"])
                    path.write_bytes(data)
                    img = Image.open(path).convert("RGB")
                    log(f"image ok (cloudflare {model.split('/')[-1]}) {key} {img.size}")
                    return img
                except Exception as e:
                    log(f"cloudflare {model.split('/')[-1]} retry {attempt + 1} ({key}): {e}")
                    if "429" in str(e):
                        quota_done = True    # daily quota used up: go straight to the next source
                        break
                    time.sleep(4 * (attempt + 1))
    if not offline and os.environ.get("NIGHT_HORDE") == "1":
        # optional: AI Horde (quality too low for finals; only with NIGHT_HORDE=1) (community, anonymous key, native 9:16)
        try:
            hh = {"apikey": "0000000000", "Content-Type": "application/json", "Client-Agent": "night:1:x", "User-Agent": "Mozilla/5.0 night"}
            body = {"prompt": prompt[:1000], "params": {"width": 576, "height": 1024, "steps": 25, "n": 1}, "models": ["Deliberate"]}
            ctx = ssl.create_default_context(cafile=CA_FILE) if CA_FILE else None
            r = urllib.request.urlopen(urllib.request.Request("https://aihorde.net/api/v2/generate/async", data=json.dumps(body).encode(), headers=hh), timeout=60, context=ctx)
            rid = json.loads(r.read())["id"]
            for _ in range(60):
                time.sleep(8)
                st = json.loads(urllib.request.urlopen(urllib.request.Request("https://aihorde.net/api/v2/generate/check/" + rid, headers=hh), timeout=60, context=ctx).read())
                if st.get("done"):
                    g = json.loads(urllib.request.urlopen(urllib.request.Request("https://aihorde.net/api/v2/generate/status/" + rid, headers=hh), timeout=60, context=ctx).read())["generations"][0]
                    data = urllib.request.urlopen(urllib.request.Request(g["img"], headers={"User-Agent": "Mozilla/5.0 night"}), timeout=120, context=ctx).read() if g["img"].startswith("http") else base64.b64decode(g["img"])
                    im = Image.open(io.BytesIO(data)).convert("RGB")
                    im.save(path, quality=92)
                    log(f"image ok (horde) {key} {im.size}")
                    return im
                if st.get("faulted"):
                    break
        except Exception as e:
            log(f"horde image failed ({key}): {e}")
    if not offline:
        seed = int(key[:6], 16)
        url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) +
               f"?width=768&height=1344&nologo=true&seed={seed}&model=flux")
        ctx = ssl.create_default_context(cafile=CA_FILE) if CA_FILE else None
        for attempt in range(6):
            try:
                with urllib.request.urlopen(url, timeout=180, context=ctx) as r:
                    data = r.read()
                path.write_bytes(data)
                img = Image.open(path).convert("RGB")
                log(f"image ok {key} {img.size}")
                return img
            except Exception as e:  # anonymous tier answers 402/429 when rate-limited
                log(f"image retry {attempt + 1} ({key}): {e}")
                time.sleep(12 * (attempt + 1))
        log(f"image FAILED, using placeholder: {prompt[:60]}")
        PLACEHOLDERS.append(prompt)
    # offline / failed placeholder: dark gradient with a soft light source
    yy, xx = np.mgrid[0:1344, 0:768]
    seed = int(key[:6], 16)
    cx, cy = 200 + seed % 400, 300 + seed % 700
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    v = np.clip(90 * np.exp(-d / 380), 0, 255)
    arr = np.stack([v * 0.7, v * 0.85, v], -1).astype(np.uint8)
    return Image.fromarray(arr)


def grade(img, size):
    """Crop watermark strip, cover-fit to size, horror grade, vignette."""
    w, h_ = img.size
    img = img.crop((0, 0, w, int(h_ * 0.93)))  # Pollinations badge sits bottom-right
    tw, th = size
    s = max(tw / img.width, th / img.height)
    img = img.resize((math.ceil(img.width * s), math.ceil(img.height * s)), Image.LANCZOS)
    l, t = (img.width - tw) // 2, (img.height - th) // 2
    img = img.crop((l, t, l + tw, t + th))
    img = ImageEnhance.Color(img).enhance(0.45)
    img = img.filter(ImageFilter.UnsharpMask(radius=2.2, percent=160, threshold=2))
    img = ImageEnhance.Contrast(img).enhance(1.28)
    img = ImageEnhance.Brightness(img).enhance(0.88)
    a = np.asarray(img).astype(np.float32)
    a *= np.array([0.92, 1.0, 1.08])  # cold teal-blue cast
    yy, xx = np.mgrid[0:th, 0:tw]
    r = np.sqrt(((xx - tw / 2) / (tw / 2)) ** 2 + ((yy - th / 2) / (th / 2)) ** 2)
    a *= np.clip(1.15 - 0.55 * r ** 1.8, 0.25, 1.0)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ overlays (RGBA numpy)

def text_block(text, fnt, max_w, fill=(255, 255, 255), stroke=8, stroke_fill=(0, 0, 0), spacing=10, align="center"):
    words, lines, cur = text.split(), [], ""
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    for w_ in words:
        test = (cur + " " + w_).strip()
        if d.textlength(test, font=fnt) + 2 * stroke > max_w and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = test
    lines.append(cur)
    asc, desc = fnt.getmetrics()
    lh = asc + desc + spacing
    bw = int(max(d.textlength(l_, font=fnt) for l_ in lines) + 2 * stroke + 4)
    img = Image.new("RGBA", (bw, lh * len(lines) + 2 * stroke), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    for i, l_ in enumerate(lines):
        lw = dr.textlength(l_, font=fnt)
        x = (bw - lw) / 2 if align == "center" else stroke
        dr.text((x, stroke + i * lh), l_, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return img


def caption_img(word, s, size=150):
    """One caption word, big, centred in the frame (single caption layer)."""
    fnt = font("display", int(size * s))
    stroke = int(10 * s)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    wd = d.textlength(word, font=fnt)
    asc, desc = fnt.getmetrics()
    img = Image.new("RGBA", (int(wd + 2 * stroke + 6), asc + desc + 2 * stroke), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((stroke + 3, stroke), word, font=fnt, fill=(255, 255, 255),
                             stroke_width=stroke, stroke_fill=(150, 0, 12))
    return img


def heart(dr, x, y, size, fill):
    r = size / 4
    dr.ellipse((x, y, x + 2 * r, y + 2 * r), fill=fill)
    dr.ellipse((x + 2 * r, y, x + 4 * r, y + 2 * r), fill=fill)
    dr.polygon([(x + 0.2 * r, y + 1.45 * r), (x + 3.8 * r, y + 1.45 * r), (x + 2 * r, y + 3.6 * r)], fill=fill)


def sms_img(sender, text, tm, s, app="MESSAGES", heart_icon=True):
    """iOS-style lock-screen notification banner."""
    cw = int(960 * s)
    pad = int(30 * s)
    f_small, f_name, f_body = font("ui", int(30 * s)), font("ui_bold", int(42 * s)), font("ui", int(42 * s))
    body = text_block(text, f_body, cw - 2 * pad - int(110 * s), stroke=0, spacing=int(8 * s), align="left")
    ch = int(150 * s) + body.height
    img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle((0, 0, cw - 1, ch - 1), radius=int(40 * s), fill=(28, 28, 32, 235))
    ic = int(80 * s)
    dr.rounded_rectangle((pad, pad, pad + ic, pad + ic), radius=int(18 * s), fill=(52, 199, 89, 255))
    dr.ellipse((pad + ic * .2, pad + ic * .25, pad + ic * .8, pad + ic * .72), fill=(255, 255, 255))
    dr.polygon([(pad + ic * .3, pad + ic * .62), (pad + ic * .25, pad + ic * .8), (pad + ic * .45, pad + ic * .68)],
               fill=(255, 255, 255))
    tx = pad + ic + int(26 * s)
    dr.text((tx, pad - int(2 * s)), app, font=f_small, fill=(160, 160, 168))
    tw = dr.textlength(tm, font=f_small)
    dr.text((cw - pad - tw, pad - int(2 * s)), tm, font=f_small, fill=(160, 160, 168))
    dr.text((tx, pad + int(38 * s)), sender, font=f_name, fill=(255, 255, 255))
    nw = dr.textlength(sender + " ", font=f_name)
    if heart_icon:
        heart(dr, tx + nw, pad + int(50 * s), int(34 * s), (255, 59, 48))
    img.alpha_composite(body, (tx, pad + int(96 * s)))
    return img


def title_img(text, s, size=104, color=(255, 255, 255)):
    return text_block(text, font("display", int(size * s)), int((W - 140) * s), fill=color, stroke=int(9 * s))


def hook_img(text, s):
    t = text_block(text, font("display", int(78 * s)), int((W - 180) * s), stroke=0)
    pad = int(28 * s)
    img = Image.new("RGBA", (t.width + 2 * pad, t.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle((0, 0, img.width - 1, img.height - 1), radius=int(22 * s),
                                          fill=(0, 0, 0, 185))
    img.alpha_composite(t, (pad, pad))
    return img


def composite(frame, ov, x, y, alpha=1.0):
    """Alpha-blend RGBA numpy ov onto float32 frame at (x, y)."""
    fh, fw = frame.shape[:2]
    oh, ow = ov.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(fw, x + ow), min(fh, y + oh)
    if x0 >= x1 or y0 >= y1:
        return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]
    a = o[..., 3:4] * (alpha / 255.0)
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + o[..., :3] * a


# ------------------------------------------------------------------ build

def build(story_path, out_root, preview, offline, allow_any_length):
    story = json.loads(Path(story_path).read_text())

    def _w(x):
        if isinstance(x, str):
            return written(x)
        if isinstance(x, list):
            return [_w(i) for i in x]
        if isinstance(x, dict):
            return {k: _w(v) for k, v in x.items()}
        return x
    story = _w(story)
    sid = story["id"]
    out = Path(out_root) / sid
    cache = out / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    s = 0.5 if preview else 1.0
    fw, fh = int(W * s), int(H * s)

    # 1) narration + timeline
    t = 0.0
    scenes = []
    for sc in story["scenes"]:
        start = t
        narr_start = start + sc.get("pre", 0.0)
        audio, words = (np.zeros(0, np.float32), [])
        if sc.get("narration"):
            if story.get("tts") == "qwen":
                try:
                    audio, words = qwen_tts(sc["narration"], cache)
                except Exception as e:  # missing torch/model or any failure: fall back to Kokoro so the film still renders
                    log(f"qwen voice failed ({e!r}); falling back to Kokoro am_michael")
                    audio, words = kokoro_tts(sc["narration"], story.get("voice", "am_michael"), story.get("speed", 0.9), cache)
            elif story.get("tts") == "kokoro":
                audio, words = kokoro_tts(sc["narration"], story["voice"], story.get("speed", 1.0), cache)
            else:
                audio, words = tts(sc["narration"], story["voice"], story.get("rate", "+0%"),
                                   story.get("pitch", "+0Hz"), cache)
            # trim edge-tts leading/trailing silence so pacing is controlled by "post"
            nz = np.nonzero(np.abs(audio) > 0.01)[0]
            if len(nz):
                lead = max(0, nz[0] - int(0.03 * SR))
                audio = audio[lead: nz[-1] + int(0.05 * SR)]
                words = [(a - lead / SR, d, w_) for a, d, w_ in words]
        narr_end = narr_start + len(audio) / SR
        end = narr_end + sc.get("post", 0.0)
        scenes.append(dict(cfg=sc, start=start, narr_start=narr_start, narr_end=narr_end, end=end,
                           audio=audio, words=[(narr_start + a, d, w_) for a, d, w_ in words]))
        t = end
    total = t
    log(f"duration {total:.2f}s")
    if not allow_any_length and not (MIN_LEN <= total <= MAX_LEN):
        raise SystemExit(f"Duration {total:.1f}s outside {MIN_LEN}-{MAX_LEN}s. Edit narration/pauses "
                         f"or pass --allow-any-length.")

    def resolve(scn, spec, key_at="at", key_word="at_word"):
        if key_word in spec:
            target = norm_word(spec[key_word])
            for a, _, w_ in scn["words"]:
                if norm_word(w_) == target:
                    return a
            raise SystemExit(f"at_word '{spec[key_word]}' not found in: {scn['cfg']['narration']}")
        v = spec.get(key_at, 0.0)
        if v == "end":
            return scn["narr_end"]
        return scn["start"] + float(v)

    def resolve_until(scn, spec, at):
        u = spec.get("until")
        if u is None:
            return None
        if u == "end":
            return scn["end"]
        return at + float(u)

    # 2) audio mix
    n = int((total + 0.5) * SR)
    mix = np.zeros(n, np.float32)

    bed = np.zeros(n, np.float32)  # ambience + quiet music: ducked to silence before the twist

    def place(sig, at, gain, buf=None):
        buf = mix if buf is None else buf
        i = int(at * SR)
        e = min(n, i + len(sig))
        if i < n:
            buf[i:e] += sig[: e - i] * gain

    rt = sfx.room_tone(n / SR + 1)[:n]
    bed += rt * 0.035
    if story.get("music", True):  # very quiet dark drone under the whole film
        place(sfx.drone(total + 0.5), 0.0, 0.09, bed)
    hits = []
    for scn in scenes:
        if len(scn["audio"]):
            whisper = scn["cfg"].get("whisper", False)
            v = sfx.reverb(scn["audio"], 0.9 if whisper else 0.7, 0.22 if whisper else 0.1, 3000 if whisper else 4000)
            place(v / (np.max(np.abs(v)) + 1e-9) * (0.6 if whisper else 0.9), scn["narr_start"], 1.0)
        sil = scn["cfg"].get("silence_before")
        if sil:  # dead silence (no ambience, no music) just before this scene's first word
            i0, i1 = int(max(0, scn["narr_start"] - float(sil)) * SR), int(scn["narr_start"] * SR)
            env = np.ones(n, np.float32)
            env[i0:i1] = 0.0
            f = int(0.25 * SR)
            env[max(0, i0 - f):i0] = np.linspace(1, 0, min(f, i0))
            env[i1:i1 + f] = np.linspace(0, 1, len(env[i1:i1 + f]))
            bed *= env
        for fx in scn["cfg"].get("sfx", []):
            at = resolve(scn, fx)
            until = resolve_until(scn, fx, at)
            dur = max(0.3, (until - at) if until else 2.0)
            sig = sfx.EFFECTS[fx["type"]](dur)
            place(sig, at, sfx.DEFAULT_GAIN[fx["type"]] * fx.get("gain", 1.0),
                  mix if fx["type"] in ("hit", "knock3", "vibrate") else bed)
            if fx["type"] in ("hit", "knock3"):
                hits.append(at)
    mix = mix + bed
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    raw_wav, wav = cache / "mix_raw.wav", out / "audio.wav"
    with wave.open(str(raw_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw_wav), "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", str(wav)], check=True)

    # 3) shots
    margin = 1.3  # oversize for zoom/pan headroom
    shots = []
    for si, scn in enumerate(scenes):
        cfg_shots = scn["cfg"]["shots"]
        span = (scn["end"] - scn["start"]) / len(cfg_shots)
        for k, sh in enumerate(cfg_shots):
            a = scn["start"] + k * span
            img = None
            if sh.get("image_file"):  # e.g. a Canva export saved in the story folder
                src = Image.open(Path(story_path).parent / sh["image_file"]).convert("RGB")
                img = np.asarray(grade(src, (int(fw * margin), int(fh * margin))))
            elif not sh.get("black"):
                src = fetch_image(sh["prompt"] + ", " + story.get("style_prompt", ""), cache, offline)
                img = np.asarray(grade(src, (int(fw * margin), int(fh * margin))))
            shots.append(dict(a=a, b=a + span, img=img, motion=sh.get("motion", "zoom_in"),
                              flicker=scn["cfg"].get("flicker", False), scene=si))

    # 4) overlays
    overlays = []  # (a, b, rgba ndarray, x, y)

    def add(img, a, b, x=None, y=0):
        arr = np.asarray(img)
        overlays.append((a, b, arr, (fw - arr.shape[1]) // 2 if x is None else x, y))

    for scn in scenes:
        for ov in scn["cfg"].get("overlays", []):
            a = resolve(scn, ov)
            b = resolve_until(scn, ov, a) or scn["end"]
            if ov["kind"] == "sms":
                slot = ov.get("slot")
                y = int((330 + 235 * slot) * s) if slot is not None else int(470 * s)
                add(sms_img(ov.get("sender", "Mom"), ov["text"], ov.get("time", "3:12 AM"), s,
                            ov.get("app", "MESSAGES"), ov.get("heart", True)), a, b, y=y)
            elif ov["kind"] == "title":
                im = title_img(ov["text"], s)
                black = scn["cfg"]["shots"][0].get("black")
                add(im, a, b, y=int((720 if black else 330) * s))
            elif ov["kind"] == "choice":
                add(title_img(ov["text"], s, 92, (255, 214, 0)), a, b, y=int(1060 * s))

    # 5) captions (word-synced chunks)
    caps = []
    for scn in scenes:
        if scn["cfg"].get("captions", True) is False or not scn["words"]:
            continue
        text = scn["cfg"]["narration"]
        cursor, toks = 0, []
        for a, d, w_ in scn["words"]:
            i = text.find(w_, cursor)
            if i < 0:
                toks.append((a, d, w_, False))
                continue
            j = i + len(w_)
            while j < len(text) and not text[j].isspace():
                j += 1
            raw = text[i:j]
            cursor = j
            toks.append((a, d, raw.strip(".,!?:;\"").upper(), raw[-1:] in ".,!?:;"))
        for k, tok in enumerate(toks):
            wa = tok[0]
            nxt = toks[k + 1][0] if k + 1 < len(toks) else scn["narr_end"] + 0.2
            caps.append((wa, min(nxt, wa + tok[1] + 0.45), tok[2]))
    cap_frames = [(a, b, np.asarray(caption_img(w_, s))) for a, b, w_ in caps]
    cap_cy = int(fh * 0.5)

    # 6) render frames
    rng = np.random.default_rng(7)
    # half-res grain upscaled: reads as film grain and keeps the bitrate sane
    grains = [np.asarray(Image.fromarray(rng.normal(128, 9, (fh // 2, fw // 2)).clip(0, 255).astype(np.uint8))
                         .resize((fw, fh), Image.BILINEAR)).astype(np.float32)[..., None] - 128 for _ in range(6)]
    mp4 = out / ("preview.mp4" if preview else "final.mp4")
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{fw}x{fh}", "-r", str(FPS),
         "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast" if preview else "medium",
         "-crf", "19", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
         "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    nframes = int(total * FPS)
    flick = np.convolve(rng.normal(0, 1, nframes + 20), np.ones(4) / 4, mode="same")
    cover_ms = story.get("post", {}).get("cover_ms", 1500)
    t0 = time.time()
    for fi in range(nframes):
        tt = fi / FPS
        sh = next((x for x in shots if x["a"] <= tt < x["b"]), shots[-1])
        p = (tt - sh["a"]) / max(1e-6, sh["b"] - sh["a"])
        if sh["img"] is None:
            frame = np.zeros((fh, fw, 3), np.float32)
        else:
            src = sh["img"]
            sh_h, sh_w = src.shape[:2]
            m = sh["motion"]
            ease = 0.5 - 0.5 * math.cos(math.pi * p)
            z = {"zoom_in": 1.0 + 0.12 * ease, "slow_zoom_in": 1.0 + 0.28 * p ** 1.5,
                 "zoom_out": 1.12 - 0.12 * ease, "pan_right": 1.08, "shake": 1.1}.get(m, 1.0 + 0.1 * ease)
            cw_, ch_ = sh_w / margin / z, sh_h / margin / z
            cx, cy = sh_w / 2, sh_h / 2
            if m == "pan_right":
                cx = sh_w / 2 - (sh_w - cw_) * 0.35 + (sh_w - cw_) * 0.7 * ease
            if m == "shake":
                cx += rng.normal(0, 5 * s)
                cy += rng.normal(0, 5 * s)
            for ht in hits:  # impact shake
                if 0 <= tt - ht < 0.45:
                    k = (1 - (tt - ht) / 0.45) * 14 * s
                    cx += rng.normal(0, k)
                    cy += rng.normal(0, k)
            box = (cx - cw_ / 2, cy - ch_ / 2, cx + cw_ / 2, cy + ch_ / 2)
            frame = np.asarray(Image.fromarray(src).resize((fw, fh), Image.BILINEAR, box=box)).astype(np.float32)
            if sh["flicker"]:
                frame *= 0.88 + 0.1 * math.tanh(flick[fi]) + (-0.25 if rng.random() < 0.02 else 0)
            fade_in = min(1.0, (tt - sh["a"]) / 0.12) if sh["a"] > 0 else 1.0
            frame *= fade_in
        frame += grains[fi % len(grains)]
        for a, b, arr, x, y in overlays:
            if a <= tt < b:
                k = min(1.0, (tt - a) / 0.12)
                composite(frame, arr, x, y + int((1 - k) * 18 * s), k)
        for a, b, arr in cap_frames:
            if a <= tt < b:
                k = min(1.0, (tt - a) / 0.14)
                sc_ = 0.8 + 0.2 * (1 - (1 - k) ** 3) + 0.06 * (1 - k)  # pop-in
                arr2 = arr
                if k < 1:
                    arr2 = np.asarray(Image.fromarray(arr).resize((max(2, int(arr.shape[1] * sc_)), max(2, int(arr.shape[0] * sc_))), Image.BILINEAR))
                composite(frame, arr2, (fw - arr2.shape[1]) // 2, cap_cy - arr2.shape[0] // 2, min(1.0, k * 1.5))
                break
        out8 = np.clip(frame, 0, 255).astype(np.uint8)
        enc.stdin.write(out8.tobytes())
        if fi == int(cover_ms / 1000 * FPS):
            Image.fromarray(out8).save(out / "cover.jpg", quality=92)
        if fi % (FPS * 10) == 0:
            log(f"frame {fi}/{nframes} ({time.time() - t0:.0f}s)")
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg encode failed")

    # 7) side files
    def ts(x):
        return f"{int(x // 3600):02}:{int(x % 3600 // 60):02}:{int(x % 60):02},{int(x * 1000 % 1000):03}"
    srt = [f"{i + 1}\n{ts(a)} --> {ts(b)}\n{caps[i][2]}\n"
           for i, (a, b, _) in enumerate(cap_frames)]
    (out / "captions.srt").write_text("\n".join(srt))
    meta = dict(id=sid, title=story["title"], duration=round(total, 2), video=mp4.name,
                **story.get("post", {}))
    (out / "post.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    log(f"done -> {mp4} ({total:.1f}s, {mp4.stat().st_size / 1e6:.1f} MB)")
    return mp4


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("story")
    ap.add_argument("--out", default=str(ROOT / "output"))
    ap.add_argument("--preview", action="store_true", help="half resolution, fast encode")
    ap.add_argument("--no-ai-images", action="store_true", help="offline placeholder backgrounds")
    ap.add_argument("--allow-any-length", action="store_true")
    a = ap.parse_args()
    build(a.story, a.out, a.preview, a.no_ai_images, a.allow_any_length)
    if PLACEHOLDERS and not a.no_ai_images:
        log(f"WARNING: {len(PLACEHOLDERS)} shot(s) have a dark placeholder instead of an image. Change those prompts and render again before scheduling:")
        for pr in PLACEHOLDERS: log("  - " + pr[:100])
        sys.exit(3)


if __name__ == "__main__":
    main()
