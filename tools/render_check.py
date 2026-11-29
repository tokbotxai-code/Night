#!/usr/bin/env python3
"""Render one story with all gates, in one resumable command.

Usage: python3 tools/render_check.py <id> [--skip-render] [--upload]
Steps: check_story.py -> make_video.py (skipped with --skip-render) -> ffprobe length (61-90 s)
       -> contact sheet output/<id>/sheet.jpg (5x3) -> dark-frame detection -> optional upload.
Exit codes: 0 ok, 1 story check failed, 2 render failed, 3 length out of range, 4 too many dark frames.
Run it as a managed background task (not with &/nohup). Re-running after a crash reuses the cached voice-over.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parent.parent
MIN_S, MAX_S = 61.0, 90.0
DARK_MEAN = 14      # 0-255 mean luma below this = "almost black" tile
MAX_DARK = 2        # allowed almost-black tiles (the deliberate black cut before the twist)


def run(cmd, **kw):
    print("+", " ".join(map(str, cmd)), flush=True)
    return subprocess.run(cmd, cwd=ROOT, **kw)


def duration(mp4):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                         capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def sheet_and_dark(mp4, out_jpg, dur):
    tiles = 15
    tmp = out_jpg.parent / "_sheet_frames"
    tmp.mkdir(exist_ok=True)
    for f in tmp.glob("*.jpg"):
        f.unlink()
    step = dur / (tiles + 1)
    dark = []
    imgs = []
    for i in range(tiles):
        t = step * (i + 1)
        fp = tmp / f"{i:02d}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=216:-2", str(fp)], check=True)
        im = Image.open(fp).convert("L")
        mean = ImageStat.Stat(im).mean[0]
        if mean < DARK_MEAN:
            dark.append((i + 1, round(t, 1), round(mean, 1)))
        imgs.append(Image.open(fp).convert("RGB"))
    w, h = imgs[0].size
    sheet = Image.new("RGB", (w * 5, h * 3))
    for i, im in enumerate(imgs):
        sheet.paste(im, ((i % 5) * w, (i // 5) * h))
    sheet.save(out_jpg, quality=85)
    for f in tmp.glob("*.jpg"):
        f.unlink()
    tmp.rmdir()
    return dark


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    sid = sys.argv[1].rstrip("/").split("/")[-1]
    story = ROOT / "stories" / sid / "story.json"
    mp4 = ROOT / "output" / sid / "final.mp4"
    if "--skip-render" not in sys.argv:
        if run([sys.executable, "tools/check_story.py", str(story)]).returncode:
            sys.exit(1)
        rc = run([sys.executable, "tools/make_video.py", str(story)]).returncode
        if rc:
            print("RENDER FAILED, code", rc, "(3 = dark placeholder shot: change the prompt and re-run)")
            sys.exit(2)
    if not mp4.exists() or mp4.stat().st_size < 1_000_000:
        print("final.mp4 missing or too small: render did not finish; re-run (voice-over cache makes it quick)")
        sys.exit(2)
    dur = duration(mp4)
    print(f"length {dur:.1f}s (allowed {MIN_S:.0f}-{MAX_S:.0f}s)")
    if not (MIN_S <= dur <= MAX_S):
        sys.exit(3)
    dark = sheet_and_dark(mp4, mp4.parent / "sheet.jpg", dur)
    print("contact sheet:", mp4.parent / "sheet.jpg")
    if len(dark) > MAX_DARK:
        print("TOO MANY DARK FRAMES (tile, second, mean):", dark)
        sys.exit(4)
    print("dark tiles (allowed, <=%d):" % MAX_DARK, dark)
    if "--upload" in sys.argv:
        sys.exit(run([sys.executable, "tools/upload_media.py", sid]).returncode)
    print("OK. Look at sheet.jpg, then: python3 tools/upload_media.py", sid)


if __name__ == "__main__":
    main()
