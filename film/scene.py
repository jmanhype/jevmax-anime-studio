#!/usr/bin/env python3
"""Jevmax Anime Studio launch film — scene(t, frame) for Cinetic's stage.py.

Visual rule (TREATMENT.md): the frame counter is the studio. Every plate is
footage being counted, checked, assembled. Accent = the red of Mika's star.

Beats (60 fps, 1,440 frames, 24 s):
  1  f0-179     the sign flip, in action; EVERY FRAME lands with CLOSED
  2  f180-479   the count: six frames rush past, stop dead on her face; COUNTED.
  3  f480-839   departments: six bands resolve (bible..qc); ONE SKILL.
  4  f840-1139  the proof: dawn frame coarse -> final; NOTHING SHIPS UNCHECKED.
  5  f1140-1439 the mark: JEVMAX ANIME STUDIO; clean hold
"""
import sys, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent / "assets"
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
import fx  # noqa: E402

W, H = 1920, 1080
FPS = 60
INK = (245, 244, 238)
TEAL = (94, 199, 190)
RED = (226, 54, 44)
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

_strip = Image.open(ASSETS / "film-strip.webp").convert("RGB")
BOXES = [(7, 272, 394, 765), (413, 272, 793, 765), (812, 272, 1192, 765),
         (1211, 272, 1590, 765), (1616, 272, 1987, 765), (2006, 272, 2399, 765)]
FRAMES = [_strip.crop(b) for b in BOXES]
_banner = Image.open(ASSETS / "banner.webp").convert("RGB")
CARD_NAMES = ["bible", "staging", "colour", "motion", "sound", "qc"]
CARDS = {n: Image.open(ASSETS / "cards" / f"{n}.webp").convert("RGB") for n in CARD_NAMES}

_cache = {}

def plate(img, h):
    key = (id(img), h)
    if key not in _cache:
        w = int(img.width * h / img.height)
        _cache[key] = np.asarray(img.resize((w, h), Image.LANCZOS)).copy()
    return _cache[key]

def plate_w(img, w):
    key = ("w", id(img), w)
    if key not in _cache:
        h = int(img.height * w / img.width)
        _cache[key] = np.asarray(img.resize((w, h), Image.LANCZOS)).copy()
    return _cache[key]

def bg_from(img, dark=0.32, blur=17):
    key = ("bg", id(img))
    if key not in _cache:
        b = img.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
        _cache[key] = (np.asarray(b).astype(np.float32) * dark).astype(np.uint8)
    return _cache[key].copy()

def text_plate(s, px, bold=True, color=INK, spacing=6):
    key = ("txt", s, px, bold, color)
    if key not in _cache:
        f = ImageFont.truetype(FONT_B if bold else FONT_R, px)
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        widths = [tmp.textlength(ch, font=f) for ch in s]
        w = int(sum(widths) + spacing * (len(s) - 1)) + 8
        img = Image.new("RGBA", (w, int(px * 1.5)), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        x = 4
        for ch, cw in zip(s, widths):
            d.text((x, px * 0.18), ch, font=f, fill=color + (255,))
            x += cw + spacing
        arr = np.asarray(img).astype(np.float32)
        arr[:, :, :3] *= arr[:, :, 3:4] / 255.0
        _cache[key] = arr.astype(np.uint8)
    return _cache[key]

def over(base, patch_rgba, x, y):
    return fx.over(base, patch_rgba, (int(x), int(y)))

def paste(base, arr, cx, cy):
    h, w = arr.shape[:2]
    x, y = int(cx - w / 2), int(cy - h / 2)
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return base
    base[y0:y1, x0:x1] = arr[y0 - y:y1 - y, x0 - x:x1 - x]
    return base

def counter(base, frame):
    tc = f"{frame // 3600:02d}:{(frame // 60) % 60:02d}:{frame % 60:02d}"
    p = text_plate(f"FRAME {frame:04d}  ·  {tc}", 34, bold=False, color=(200, 205, 210))
    return over(base, p, W - p.shape[1] - 40, 34)

def sprockets(base, offset, alpha=90):
    d = Image.fromarray(base)
    dr = ImageDraw.Draw(d, "RGBA")
    step, hh, ww = 92, 46, 30
    off = int(offset % step)
    for y in range(-step + off, H + step, step):
        for x in (26, W - 26 - ww):
            dr.rounded_rectangle([x, y, x + ww, y + hh], 7, fill=(235, 235, 230, alpha))
    return np.asarray(d)

def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)

def rack_in(img, s, px, frame, start, cx=None, y=None, color=INK):
    p = text_plate(s, px, color=color)
    u = (frame - start) / 11
    if u < 1:
        p = fx.rack(p, u, shift=(18, 0), sigma=5)
    if cx is None:
        cx = W / 2
    return over(img, p, cx - p.shape[1] / 2, y)

# ---------------------------------------------------------------- beat 1
def beat1(t, frame):
    base = bg_from(FRAMES[3])
    scale = 860 + 190 * ease(frame / 179)
    a = plate(FRAMES[3], int(scale))
    img = paste(base, a, W / 2, H / 2)
    if frame >= 132:  # the flip: 14 frames, blur peaks mid-flip
        u = ease((frame - 132) / 14)
        b = plate(FRAMES[4], int(scale))
        if u >= 1:
            img = paste(base, b, W / 2, H / 2)
        else:
            m = np.asarray(Image.fromarray(b).filter(
                ImageFilter.GaussianBlur(7 * math.sin(u * math.pi))))
            x0 = int(W / 2 - m.shape[1] / 2); y0 = int(H / 2 - m.shape[0] / 2)
            region = img[y0:y0 + m.shape[0], x0:x0 + m.shape[1]].astype(np.float32)
            img[y0:y0 + m.shape[0], x0:x0 + m.shape[1]] = (
                region * (1 - u) + m.astype(np.float32) * u).astype(np.uint8)
    img = sprockets(img, frame * 1.2)
    img = counter(img, frame)
    if frame >= 140:
        img = rack_in(img, "EVERY FRAME", 62, frame, 140, y=H - 168)
    return img

# ---------------------------------------------------------------- beat 2
def beat2(t, frame):
    lf = frame - 180
    img = np.full((H, W, 3), (7, 8, 11), np.uint8)
    stop = 238
    if lf < stop:
        # two depths of passing frames, accelerating; stream cycles 1..6
        def stream(h, speed, y, dim, phase):
            tile_w = int(FRAMES[0].width * h / FRAMES[0].height)
            spacing = tile_w + 130
            dist = phase + lf * speed * (1 + lf / 130)
            start = int(dist // spacing)
            for k in range(5):
                idx = (start + k) % 6
                tile = plate(FRAMES[idx], h)
                if dim < 1:
                    tile = (tile.astype(np.float32) * dim).astype(np.uint8)
                x = W - (dist - start * spacing) + k * spacing - spacing
                img2 = paste(img, tile, x, y)
                img[:] = img2
        stream(400, 7.5, 300, 0.5, 300)     # far row, smaller, dimmer, faster
        stream(790, 11.0, 590, 1.0, 0)      # near row
        img = sprockets(img, frame * 9, alpha=55)
    else:
        u = ease((lf - stop) / 10)
        tile = plate(FRAMES[2], int(620 + 300 * u))
        img = paste(img, tile, W / 2, H / 2)
        d = Image.fromarray(img); dr = ImageDraw.Draw(d)
        dr.rectangle([W / 2 - tile.shape[1] / 2 - 4, H / 2 - tile.shape[0] / 2 - 4,
                      W / 2 + tile.shape[1] / 2 + 4, H / 2 + tile.shape[0] / 2 + 4],
                     outline=(240, 240, 235), width=3)
        img = np.asarray(d)
    img = counter(img, frame if lf < stop else 418)
    if lf >= stop + 8:
        img = rack_in(img, "COUNTED.", 62, frame, 180 + stop + 8, y=H - 168)
    return img

# ---------------------------------------------------------------- beat 3
def _bands_new():
    if "bands_new" not in _cache:
        out = np.zeros((H, W, 3), np.uint8)
        bh = H // 6
        for i, n in enumerate(CARD_NAMES):
            strip = plate_w(CARDS[n], W)
            cy = strip.shape[0] // 2
            out[i * bh:(i + 1) * bh] = strip[cy - bh // 2: cy - bh // 2 + bh]
        _cache["bands_new"] = out
    return _cache["bands_new"]

def _bands_old():
    if "bands_old" not in _cache:
        img = np.full((H, W, 3), (7, 8, 11), np.uint8)
        tile = plate(FRAMES[2], 920)
        img = paste(img, tile, W / 2, H / 2)
        _cache["bands_old"] = img
    return _cache["bands_old"].copy()

def _zoom(arr, z):
    key = ("zoom", round(z, 3))
    if key not in _cache:
        im = Image.fromarray(arr)
        w2, h2 = int(W * z), int(H * z)
        big = im.resize((w2, h2), Image.LANCZOS)
        x, y = (w2 - W) // 2, (h2 - H) // 2
        _cache[key] = np.asarray(big.crop((x, y, x + W, y + H))).copy()
    return _cache[key].copy()

def beat3(t, frame):
    lf = frame - 480
    old, new = _bands_old(), _bands_new()
    if lf < 120:  # bands resolve over 2 s, staggered
        img = fx.bands(old, new, lf / 120, cuts=[180, 360, 540, 720, 900],
                       order=[0.0, 0.55, 0.2, 0.8, 0.4, 1.0], lag=0.43, blur=22,
                       direction=-1)
    else:  # the hold breathes: a slow 4% push for the rest of the beat
        img = _zoom(new, 1 + 0.04 * ease((lf - 120) / 239))
    bh = H // 6
    for i, n in enumerate(CARD_NAMES):  # labels arrive as their band lands
        start = 480 + int(120 * (0.10 + 0.15 * i))
        if frame >= start:
            p = text_plate(n.upper(), 34, color=(245, 244, 238))
            sh = np.zeros((p.shape[0], p.shape[1], 4), np.uint8)
            sh[:, :, 3] = 150
            img = over(img, sh, 56, i * bh + bh // 2 - p.shape[0] // 2)
            img = over(img, p, 64, i * bh + bh // 2 - p.shape[0] // 2)
    img = counter(img, frame)
    if frame >= 716:  # ONE SKILL. over a centre scrim
        d = Image.fromarray(img); dr = ImageDraw.Draw(d, "RGBA")
        dr.rectangle([0, H / 2 - 78, W, H / 2 + 78], fill=(5, 6, 9, 178))
        img = np.asarray(d)
        img = rack_in(img, "ONE SKILL.", 66, frame, 716, y=H / 2 - 48)
    return img

# ---------------------------------------------------------------- beat 4
def beat4(t, frame):
    lf = frame - 840
    base = np.full((H, W, 3), (10, 11, 15), np.uint8)
    tile = plate(FRAMES[5], 1020)
    full = paste(base.copy(), tile, W / 2, H / 2)
    if lf < 150:  # coarse -> final, registered on her face
        u = lf / 150
        cx = W / 2 + int(tile.shape[1] * 0.14)
        cy = int(H / 2 - tile.shape[0] * 0.22)
        img = fx.coarse_cut(full, full, u, origin=(cx, cy), cell=52, peak=7 / 17)
    else:
        img = full
    img = sprockets(img, 0, alpha=40)
    img = counter(img, frame)
    if frame >= 990:
        img = rack_in(img, "NOTHING SHIPS UNCHECKED.", 58, frame, 990, y=H - 160)
    if frame >= 1050:  # the star ticks: a pulse exactly over her real hairpin
        # hairpin measured on the rendered take (visual grounding): centre (949, 462)
        u = (frame - 1050) / 30
        pulse = 1 + 0.7 * math.sin(min(1.0, u) * math.pi) if u < 1 else 1.0
        d = Image.fromarray(img); dr = ImageDraw.Draw(d, "RGBA")
        r = 14 * pulse
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((949 + rad * math.cos(ang), 462 + rad * math.sin(ang)))
        dr.polygon(pts, fill=RED + (235,))
        img = np.asarray(d)
    return img

# ---------------------------------------------------------------- beat 5
def beat5(t, frame):
    # The mark is the banner itself (title + tagline are baked into the art).
    # The plate settles from a slight push; the counter stops and fades —
    # the studio stops counting, the film ends. Clean hold to f1439.
    lf = frame - 1140
    base = np.full((H, W, 3), (6, 7, 10), np.uint8)
    w = int(1900 - 80 * ease(lf / 120))
    img = paste(base, plate_w(_banner, w), W / 2, H / 2)
    if lf < 227:
        tc = f"{frame // 3600:02d}:{(frame // 60) % 60:02d}:{frame % 60:02d}"
        p = text_plate(f"FRAME {frame:04d}  ·  {tc}", 34, bold=False,
                       color=(200, 205, 210))
        if lf > 150:  # fade out; static clean ending is ~1.2 s
            a = 1 - (lf - 150) / 77
            p = (p.astype(np.float32) * a).astype(np.uint8)
        img = over(img, p, W - p.shape[1] - 40, 34)
    return img

def scene(t, frame):
    if frame < 180:
        return beat1(t, frame)
    if frame < 480:
        return beat2(t, frame)
    if frame < 840:
        return beat3(t, frame)
    if frame < 1140:
        return beat4(t, frame)
    return beat5(t, frame)
