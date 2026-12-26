#!/usr/bin/env python3
"""Rejected v1, kept for the record. This does NOT build the launch film.

The launch film's picture and mix are built by the code in film/ - see
film/README.md. No recorded command copies the master to assets/film.mp4 or
makes assets/film.webp. This script is the first attempt: an 8 second
silent piece that the owner rejected on 2026-12-25. It writes film-v1.mp4 and
film-v1.webp, so that running it cannot overwrite the launch film.

Code-drawn with PIL, without Cinetic's scripts or workflow: every output frame
is a pure function of t — same t, same picture, any order. The six frames of the
example shot (examples/01-first-shot.md) play in sequence, then the title
lands word by word, then the picture settles back to the opening composition
so the loop seam is invisible.

Run:  python3 assets/build_film.py
Out:  assets/film-v1.webp (animated, loop) + assets/film-v1.mp4, frames in /tmp.
      Both outputs are ignored by git (.gitignore).
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, subprocess, sys

W, H, FPS, DUR = 1280, 720, 24, 8
N = FPS * DUR                      # 192 frames
SRC = Image.open(os.path.join(os.path.dirname(__file__), "film-strip.webp")).convert("RGB")

# Six frames measured off the strip (separators scanned, see FORK-MAP notes).
BOXES = [(7, 272, 394, 765), (413, 272, 793, 765), (812, 272, 1192, 765),
         (1211, 272, 1590, 765), (1616, 272, 1987, 765), (2006, 272, 2399, 765)]
FRAMES = [SRC.crop(b) for b in BOXES]
STRIP_W = 1180
strip = SRC.resize((STRIP_W, int(SRC.height * STRIP_W / SRC.width)), Image.LANCZOS)
backdrop = SRC.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
bd = Image.new("RGB", (W, H))
bd.paste(backdrop)
bd.paste(Image.new("RGB", (W, H), (4, 5, 8)), mask=Image.new("L", (W, H), 168))

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def ease(u):  # smoothstep
    return u * u * (3 - 2 * u)

def clamp(u):
    return max(0.0, min(1.0, u))

def text(draw, xy, s, font, fill, spacing=0):
    x, y = xy
    for ch in s:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + spacing
    return x

def text_w(draw, s, font, spacing=0):
    return sum(draw.textlength(c, font=font) + spacing for c in s) - spacing

def render(t):
    """Frame t (0..191) — pure function of t."""
    img = bd.copy()
    d = ImageDraw.Draw(img, "RGBA")

    # Phase A 0-23: strip rises into centre.  Phase B 24-119: frames play.
    # Phase C 120-167: pull back, title lands.  Phase D 168-191: settle to A.
    if t < 24:
        u = ease(t / 23)
        y = int(560 - 451 * u)          # strip top: 560 -> 109 (centred)
        img.paste(strip, ((W - STRIP_W) // 2, y))
        return img

    if t < 120:
        # six frames, 16 frames each: 8 slide, 8 hold
        k = (t - 24) // 16
        u = clamp(((t - 24) % 16) / 8)
        slide = ease(u)
        fh = 600
        def place(fr, cx):
            fw = int(fr.width * fh / fr.height)
            x = int(cx - fw / 2)
            img.paste(fr.resize((fw, fh), Image.LANCZOS), (x, (H - fh) // 2))
            d.rectangle([x - 3, (H - fh) // 2 - 3, x + fw + 3, (H + fh) // 2 + 3],
                        outline=(240, 240, 235, 255), width=3)
        cur_cx = W / 2 - slide * (W * 0.72) if k < 5 else W / 2
        if k < 5 and u < 1:
            place(FRAMES[k], W / 2 - slide * W * 0.72)
            place(FRAMES[k + 1], W / 2 + (1 - slide) * W * 0.72)
        else:
            place(FRAMES[k], W / 2)
        return img

    # Pull back: frames shrink into the strip (120-131), strip recentres.
    if t < 132:
        u = ease((t - 120) / 11)
        fh = int(600 - (600 - strip.height) * u)
        fr = FRAMES[5]
        fw = int(fr.width * fh / fr.height)
        img.paste(fr.resize((fw, fh), Image.LANCZOS), ((W - fw) // 2, (H - fh) // 2))
        if u > 0.55:
            a = int(255 * (u - 0.55) / 0.45)
            s2 = strip.copy(); s2.putalpha(Image.new("L", s2.size, a))
            img.paste(s2, ((W - STRIP_W) // 2, 360 - strip.height // 2), s2)
        return img

    # Strip position (top edge): centred at 109 while the title is up,
    # breathing slightly, then easing back down to the opening 560
    # so frame 191 == frame 0 and the loop closes.
    if t >= 176:
        sy = 109 + int(451 * ease((t - 176) / 15))
    else:
        sy = 109 + int(3 * math.sin((t - 132) / 7))
    img.paste(strip, ((W - STRIP_W) // 2, sy))
    # Title lands word by word: JEVMAX 136, ANIME 148, STUDIO 160 (2-frame punch).
    words = ["JEVMAX", "ANIME", "STUDIO"]
    starts = [136, 148, 160]
    f_big = ImageFont.truetype(FONT, 76)
    total = sum(text_w(d, w, f_big, 10) for w in words) + 2 * 36
    x = (W - total) // 2
    fade_out = 1.0 if t < 176 else 1 - (t - 175) / 16
    for w, st in zip(words, starts):
        if t >= st:
            age = t - st
            scale = 1.25 if age == 0 else 1.12 if age == 1 else 1.0
            f = ImageFont.truetype(FONT, int(76 * scale))
            a = int(255 * clamp(fade_out))
            if a > 0:
                text(d, (x, 96 - int(6 * (scale - 1) * 10)), w, f, (245, 244, 238, a), 10)
        x += text_w(d, w, f_big, 10) + 36
    if t >= 164:
        f_tag = ImageFont.truetype(FONT_R, 34)
        s = "every frame counted"
        a = int(255 * clamp((t - 164) / 10) * clamp(fade_out))
        if a > 0:
            text(d, ((W - text_w(d, s, f_tag, 6)) // 2, 218), s, f_tag, (94, 199, 190, a), 6)
    return img

def main():
    outdir = "/tmp/jevmax-film-frames"
    os.makedirs(outdir, exist_ok=True)
    for t in range(N):
        render(t).save(f"{outdir}/f{t:03d}.png")
    base = os.path.dirname(os.path.abspath(__file__))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", f"{outdir}/f%03d.png", "-c:v", "libx264", "-crf", "18",
                    "-pix_fmt", "yuv420p", os.path.join(base, "film-v1.mp4")], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", f"{outdir}/f%03d.png", "-c:v", "libwebp", "-lossless", "0", "-q:v", "82",
                    "-loop", "0", "-an", os.path.join(base, "film-v1.webp")], check=True)
    print("wrote film-v1.mp4 + film-v1.webp,", N, "frames")

if __name__ == "__main__":
    main()
