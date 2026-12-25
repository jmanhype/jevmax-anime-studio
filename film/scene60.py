# Jevmax Anime Studio — 60-second launch film (Cinetic Studio method).
# 1920x1080, 60 fps, 3600 frames. Edit map: edit60.json. Script: SCRIPT-60.md.
import sys

sys.path.insert(0, "/home/hatch/.claude/skills/cinetic-studio/scripts")
import numpy as np
import skia as sk
import stage as st
import lettering as lt
import kinetic as kt

W, H = 1920, 1080
INK = 0xFF0E1116
PAPER = 0xFFF5F1E8
RED = 0xFFE23A2E
MUTE = 0xFF7C8698
TEAL = 0xFF2E8C82
DARKTXT = 0xFF151722

MED = "fonts/NotoSans-Medium.ttf"
REG = "fonts/NotoSans-Regular.ttf"

PLATES = [sk.Image.open(f"work/plates/f{i}.png") for i in range(1, 7)]
CARDS = {n: sk.Image.open(f"../assets/cards/{n}.webp")
         for n in ("bible", "staging", "colour", "motion", "sound", "qc")}
BANNER = sk.Image.open("../assets/banner.webp")

_buf = bytearray(W * H * 4)
_info = sk.ImageInfo.Make(W, H, sk.ColorType.kRGBA_8888_ColorType,
                          sk.AlphaType.kUnpremul_AlphaType)


def to_array(surf):
    img = surf.makeImageSnapshot()
    img.readPixels(_info, _buf, W * 4, 0, 0)
    return np.frombuffer(bytes(_buf), dtype=np.uint8).reshape(H, W, 4)[:, :, :3].copy()




def rr(x, y, w, h, r):
    out = sk.RRect()
    out.setRectXY(sk.Rect.MakeXYWH(x, y, w, h), r, r)
    return out

GRAIN = [sk.Image.open(f"work/grain-{i}.png") for i in range(4)]


def soft_shadow(cv, x, y, w, h, r=10, dx=10, dy=16, blur=14, alpha=95):
    pt = sk.Paint(AntiAlias=True, Color=0xFF000000, Alphaf=alpha / 255.0)
    pt.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, blur))
    cv.drawRRect(rr(x + dx, y + dy, w, h, r), pt)


def paper_paint(x0, y0, x1, y1, alpha=255):
    grad = sk.GradientShader.MakeLinear(
        [sk.Point(x0, y0), sk.Point(x1, y1)],
        [0xFFFFF9EE, 0xFFF5F1E8, 0xFFE7DCC4], [0.0, 0.55, 1.0],
        sk.TileMode.kClamp)
    pt = sk.Paint(AntiAlias=True, Alphaf=alpha / 255.0)
    pt.setShader(grad)
    return pt


def sign_card(cv, x0, y0, x1, y1, word, sy, alpha=255, word_size=88):
    """One face of the physical sign: lit paper, printed border, letterpress word."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    fade = min(1.0, max(0.0, (sy - 0.03) / 0.30)) * (0.55 + 0.45 * sy)
    fa = int(alpha * fade)
    cv.save()
    cv.translate(cx, cy)
    cv.scale(1.0, max(0.02, sy))
    cv.translate(-cx, -cy)
    cv.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, 10), paper_paint(x0, y0, x1, y1, fa))
    cv.drawRRect(rr(x0 + 9, y0 + 9, x1 - x0 - 18, y1 - y0 - 18, 6),
                 paint(0xFFB7A67F, int(fa * 0.55), style=sk.Paint.kStroke_Style, width=2))
    if sy > 0.25:
        text(cv, word, cx, cy + 2, size=word_size, color=0xFFFFFFFF,
             alpha=int(fa * 0.5))
        text(cv, word, cx, cy - 3, size=word_size, color=DARKTXT, alpha=fa)
    cv.restore()
    if sy < 0.9:  # the card's edge, seen mid-flip
        eh = (1 - sy) * 17
        cv.drawRRect(rr(x0, cy - eh / 2, x1 - x0, eh, 3),
                     paint(0xFF8A7350, int(alpha * 0.9)))
        cv.drawRRect(rr(x0, cy - eh / 2, x1 - x0, 2.5, 1),
                     paint(0xFFD8C9A3, int(alpha * 0.8)))


def star_path(cx, cy, r, rot=-np.pi / 2):
    p = sk.Path()
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = rot + i * np.pi / 5
        x, y = cx + rr * np.cos(a), cy + rr * np.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close()
    return p


def paint(color, alpha=255, style=sk.Paint.kFill_Style, width=1.0):
    pt = sk.Paint(Color=color, AntiAlias=True, Alphaf=alpha / 255.0,
                  Style=style, StrokeWidth=width)
    return pt


def counter(cv, frame, x=1836, y=1022, size=34, color=MUTE, alpha=200, align=1):
    line = lt.shape(MED, f"{frame:04d}", features={"tnum": True})
    placed = line.place(size, x, y, align=align)
    cv.drawPath(placed.path, paint(color, alpha))


def text(cv, txt, cx, cy, size=76, color=DARKTXT, face=MED, alpha=255, tracking=-0.012):
    line = kt.title(face, txt, size=size, tracking=tracking)
    x0, y0, x1, y1 = line.ink
    cv.save()
    cv.translate(cx - (x0 + x1) / 2, cy - (y0 + y1) / 2)
    cv.drawPath(line.path, paint(color, alpha))
    cv.restore()
    return line


def draw_cover(cv, img, dx, dy, dw, dh, alpha=255, blur=0):
    """Draw img covering rect (dx,dy,dw,dh), center-cropped."""
    iw, ih = img.width(), img.height()
    s = max(dw / iw, dh / ih)
    sw, sh = dw / s, dh / s
    src = sk.Rect.MakeXYWH((iw - sw) / 2, (ih - sh) / 2, sw, sh)
    pt = sk.Paint(AntiAlias=True, Alphaf=alpha / 255.0)
    if blur:
        pt.setImageFilter(sk.ImageFilters.Blur(blur, blur))
    cv.drawImageRect(img, src, sk.Rect.MakeXYWH(dx, dy, dw, dh),
                     sk.SamplingOptions(sk.FilterMode.kLinear), pt)


def draw_fit(cv, img, dx, dy, dw, dh, alpha=255):
    pt = sk.Paint(AntiAlias=True, Alphaf=alpha / 255.0)
    cv.drawImageRect(img, sk.Rect.MakeXYWH(dx, dy, dw, dh),
                     sk.SamplingOptions(sk.FilterMode.kLinear), pt)


# ---------------------------------------------------------------- S1: cold open
CELL_X = [120 + i * 304 for i in range(6)]
CELL_Y, CELL_W, CELL_H = 435, 280, 210
STAR_X, STAR_Y = CELL_X[1] + 87, CELL_Y + 85


def band(cv, off=0.0, cells=True):
    cv.save()
    cv.translate(off, 0)
    cv.drawRect(sk.Rect.MakeXYWH(0, 380, 1920, 320), paint(0xFF151A21))
    hole = paint(0xFF232B36)
    for hx in range(60, 1920, 96):
        cv.drawRRect(rr(hx, 398, 46, 26, 6), hole)
        cv.drawRRect(rr(hx, 656, 46, 26, 6), hole)
    if cells:
        for i, cx0 in enumerate(CELL_X):
            a = 90 if i != 1 else 150
            cv.drawRRect(rr(cx0, CELL_Y, CELL_W, CELL_H, 8),
                         paint(0xFF39424F, a, style=sk.Paint.kStroke_Style, width=2))
    cv.restore()


def s1(cv, t, f):
    cv.clear(INK)
    # counter: hero at center, then travels to the corner as the strip enters
    p_move = st.travel(t, 0.30, 0.66)
    if p_move < 1:
        line = lt.shape(MED, f"{f:04d}", features={"tnum": True})
        cx = 960 + (876 - 960) * p_move
        cy = 540 + (482 - 540) * p_move
        placed = line.place(int(120 - 86 * p_move), cx, cy, align=0.5)
        cv.drawPath(placed.path, paint(MUTE, 220))
    else:
        counter(cv, f)
    # film band slides in f18-51
    p_in = st.travel(t, 0.30, 0.85)
    if p_in > 0:
        band(cv, off=-1920 * (1 - p_in))
    # the star falls f51-86, settles; banner crop resolves inside the cell
    if 51 <= f < 110:
        if f < 86:
            p = (f - 51) / 35.0
            y = 120 + (STAR_Y - 120) * p * p
            r = 46
        else:
            q = min(1.0, (f - 86) / 8.0)
            y = STAR_Y
            r = 46 - 36 * q
        if f >= 92:
            a = int(255 * min(1.0, (f - 92) / 26.0))
            src = sk.Rect.MakeXYWH(915, 300, 400, 300)
            pt = sk.Paint(AntiAlias=True, Alphaf=a / 255.0)
            cv.save()
            cv.clipRRect(rr(CELL_X[1], CELL_Y, CELL_W, CELL_H, 8))
            cv.drawImageRect(BANNER, src,
                             sk.Rect.MakeXYWH(CELL_X[1], CELL_Y, CELL_W, CELL_H),
                             sk.SamplingOptions(sk.FilterMode.kLinear), pt)
            cv.restore()
        cv.drawPath(star_path(STAR_X, y, r), paint(RED))
    # push-in: the cell expands to a portrait frame; coarse-cut to plate f5
    if 110 <= f < 210:
        band(cv)
        p_exp = st.travel(t, 110 / 60, 130 / 60)
        dw = CELL_W + (848 - CELL_W) * p_exp
        dh = (CELL_W + (848 - CELL_W) * p_exp) * 0.75
        dx = (CELL_X[1] + CELL_W / 2) * (1 - p_exp) + 536 * p_exp if False else \
            (CELL_X[1] + CELL_W / 2 - dw / 2) * (1 - p_exp) + (960 - dw / 2) * p_exp
        dy = (CELL_Y + CELL_H / 2 - dh / 2) * (1 - p_exp) + (540 - dh / 2) * p_exp
        if f < 142:
            src = sk.Rect.MakeXYWH(915, 300, 400, 300)
            cv.drawImageRect(BANNER, src, sk.Rect.MakeXYWH(dx, dy, dw, dh),
                             sk.SamplingOptions(sk.FilterMode.kLinear),
                             paint(0xFFFFFFFF))
            hp_x = dx + dw / 2
            hp_y = dy + dh / 2
            cv.drawPath(star_path(hp_x, hp_y, max(4, 10 * (1 - p_exp) + 4)), paint(RED))
        if f >= 134:
            a = int(255 * min(1.0, (f - 134) / 8.0))
            draw_fit(cv, PLATES[4], 536, 0, 848, 1080, alpha=a)
        if f >= 142:
            sign_flip(cv, t, f)
        if f >= 379:
            pass
        counter(cv, f)
        return
    # O ring -> registration -> grid -> strip assembles
    if 210 <= f < 418:
        if f < 244:
            a = int(255 * (1 - min(1.0, (f - 210) / 30.0)))
            if a > 0:
                draw_fit(cv, PLATES[4], 536, 0, 848, 1080, alpha=a)
                sign_flip(cv, t, f, alpha=a)
            r = 120 * st.travel(t, 210 / 60, 240 / 60)
            if r > 1:
                cv.drawCircle(886, 597, r, paint(PAPER, 255, style=sk.Paint.kStroke_Style, width=5))
        else:
            cx0, cy0 = 886, 597
            cv.drawCircle(cx0, cy0, 120, paint(PAPER, 200, style=sk.Paint.kStroke_Style, width=3))
            cv.drawLine(cx0 - 150, cy0, cx0 + 150, cy0, paint(PAPER, 140, width=2))
            cv.drawLine(cx0, cy0 - 150, cx0, cy0 + 150, paint(PAPER, 140, width=2))
        if f >= 260:
            cv.drawRect(sk.Rect.MakeXYWH(0, 380, 1920, 320), paint(0xFF151A21, int(255 * min(1.0, (f - 260) / 20.0))))
            for i, cx0 in enumerate(CELL_X):
                a = min(1.0, max(0.0, (f - 260 - i * 6) / 18.0))
                if a > 0:
                    cv.drawRRect(rr(cx0, CELL_Y, CELL_W, CELL_H, 8),
                                 paint(0xFF39424F, int(200 * a), style=sk.Paint.kStroke_Style, width=2))
            hole = paint(0xFF232B36)
            for hx in range(60, 1920, 96):
                cv.drawRRect(rr(hx, 398, 46, 26, 6), hole)
                cv.drawRRect(rr(hx, 656, 46, 26, 6), hole)
        if f >= 323:
            for i in range(6):
                a = min(1.0, max(0.0, (f - 323 - i * 6) / 14.0))
                if a > 0:
                    draw_fit(cv, PLATES[i], CELL_X[i], CELL_Y, CELL_W, CELL_H,
                             alpha=int(255 * a))
        if 386 <= f:
            q = (f - 386) / 24.0
            if q < 1:
                r = 9 * (1 + 0.6 * np.sin(q * np.pi))
                cv.drawPath(star_path(864, 524, r), paint(RED))
        counter(cv, f)
        return
    if f >= 51:
        counter(cv, f)


def sign_flip(cv, t, f, alpha=255):
    """The hanging sign as an object: chains, a hook, lit paper, a swing."""
    x0, y0, x1, y1 = 770, 438, 1193, 756
    cx = (x0 + x1) / 2
    hook = (cx, 292)
    swing = 0.0
    if f >= 168:
        dt = f - 168
        swing = 0.045 * np.exp(-dt / 60.0) * np.sin(dt / 8.5)
    if f < 150:
        sy, word = 1.0, "CLOSED"
    elif f < 168:
        p = (f - 150) / 18.0
        c = np.cos(p * np.pi)
        sy, word = abs(c), ("CLOSED" if c > 0 else "OPEN")
    else:
        sy, word = 1.0, "OPEN"
    soft_shadow(cv, x0, y0, x1 - x0, y1 - y0, r=10, dx=14, dy=22, blur=18, alpha=100)
    cv.save()
    cv.translate(hook[0], hook[1])
    cv.rotate(float(np.degrees(swing)))
    cv.translate(-hook[0], -hook[1])
    # chains: two runs of links from the hook bar to the card's top corners
    for ax in (x0 + 40, x1 - 40):
        bx = hook[0] + (ax - hook[0]) * 0.22
        steps = 9
        for i in range(steps + 1):
            q = i / steps
            lx = bx * (1 - q) + ax * q
            ly = (hook[1] + 14) * (1 - q) + (y0 + 4) * q
            cv.drawCircle(lx, ly, 4.6, paint(0xFF2A2E36, alpha))
            cv.drawCircle(lx - 1.2, ly - 1.2, 1.7, paint(0xFF9AA4B2, alpha))
    cv.drawCircle(hook[0], hook[1], 9, paint(0xFF2A2E36, alpha))
    cv.drawCircle(hook[0], hook[1], 9, paint(0xFF9AA4B2, alpha,
                  style=sk.Paint.kStroke_Style, width=2))
    sign_card(cv, x0, y0, x1, y1, word, sy, alpha=alpha)
    cv.restore()
    if f >= 168:
        g = min(1.0, (f - 168) / 42.0)
        if g > 0:
            grad = sk.GradientShader.MakeRadial(
                (cx, (y0 + y1) / 2), 700,
                [0xFFFFC98A, 0xFFFFC98A, 0x00FFC98A], [0.0, 0.25, 1.0],
                sk.TileMode.kClamp)
            pt = sk.Paint(AntiAlias=True, Alphaf=0.16 * g)
            pt.setShader(grad)
            cv.drawRect(sk.Rect.MakeWH(W, H), pt)


# ---------------------------------------------------------------- S2: the name
_name_line = kt.title(MED, "Jevmax Anime Studio", size=92, tracking=-0.012)
_name_phrase = kt.Phrase(_name_line, ["Jevmax Anime Studio"])
_skill_line = kt.title(MED, "one skill, one studio", size=58, tracking=-0.01)
_skill_phrase = kt.Phrase(_skill_line, ["one skill,", "one studio"])


def s2(cv, t, f):
    cv.clear(INK)
    # the strip leaves downward as the name arrives
    p_out = st.travel(t, 418 / 60, 460 / 60)
    if p_out < 1:
        cv.save()
        cv.translate(0, 500 * p_out)
        band(cv, cells=False)
        for i in range(6):
            draw_fit(cv, PLATES[i], CELL_X[i], CELL_Y, CELL_W, CELL_H,
                     alpha=int(255 * (1 - p_out)))
        cv.restore()
    # name line, sliding up when the claim arrives
    p_up = st.travel(t, 488 / 60, 530 / 60)
    cy_name = 470 - 90 * p_up
    cv.save()
    cv.translate(0, cy_name - 540)
    for g in _name_phrase.read(f - 418, [0], half=2.2, offset=(0, 14)):
        g.draw(cv, PAPER)
    cv.restore()
    # the star settles as the accent at the line's right end
    if f >= 440:
        q = min(1.0, (f - 440) / 26.0)
        r = 13 * (0.6 + 0.4 * q)
        x0, y0, x1, y1 = _name_line.ink
        sx = 960 + (x1 - x0) / 2 + 44
        sy = cy_name + (y0 + y1) / 2 - 540 + 540
        cv.drawPath(star_path(sx, cy_name, r), paint(RED, int(255 * q)))
    # the claim grows by reflow
    if f >= 488:
        cv.save()
        cv.translate(0, 596 - 540)
        fade = 1.0
        if f >= 610:
            fade = max(0.0, 1.0 - (f - 610) / 35.0)
        col = (int(255 * fade) << 24) | 0x00B9C2CE
        for g in _skill_phrase.read(f - 488, [0, 63], half=2.1, balance=True, lead=3):
            g.draw(cv, col)
        cv.restore()
    # the brief page rises; the lines hand over to it
    if f >= 610:
        p_page = st.travel(t, 610 / 60, 655 / 60)
        y = 880 - 640 * p_page
        cv.drawRRect(rr(460, y + 8, 1000, 600, 12), paint(0xFF000000, 90))
        cv.drawRRect(rr(460, y, 1000, 600, 12), paint(PAPER))
    counter(cv, f)


# ---------------------------------------------------------------- S3: the demo
_prompt = "A clerk flips the sign at dawn."


def page_frame(cv, header="SHOT 01 — BRIEF"):
    cv.drawRRect(rr(460, 248, 1000, 600, 12), paint(0xFF000000, 90))
    cv.drawRRect(rr(460, 240, 1000, 600, 12), paint(PAPER))
    hline = lt.shape(REG, header, tracking=0.04)
    hp = hline.place(28, 540, 302, align=0)
    cv.drawPath(hp.path, paint(MUTE))


def s3(cv, t, f):
    cv.clear(INK)
    if f < 850:
        page_frame(cv)
        # typing the prompt f660-745
        n = max(0, min(len(_prompt), int((f - 660) / 3.0)))
        if n > 0:
            pa = 255
            if f >= 762:
                pa = int(255 * (1 - min(1.0, (f - 762) / 26.0)))
            line = lt.shape(REG, _prompt[:n])
            placed = line.place(46, 540, 420, align=0)
            if pa > 0:
                cv.drawPath(placed.path, paint(DARKTXT, pa))
        if f >= 655 and (f // 30) % 2 == 0:
            if n > 0:
                wline = lt.shape(REG, _prompt[:n])
                wp = wline.place(46, 540, 420, align=0)
                cx = wp.ink[2] + 8
            else:
                cx = 548
            cv.drawRect(sk.Rect.MakeXYWH(cx, 384, 3, 44), paint(DARKTXT))
        if f >= 762:
            a = int(255 * min(1.0, (f - 762) / 26.0))
            draw_cover(cv, CARDS["bible"], 620, 330, 680, 440, alpha=a)
    elif f < 1039:
        page_frame(cv, header="CHARACTER BIBLE")
        draw_cover(cv, CARDS["bible"], 620, 330, 680, 440)
        # pencil sweep: a light band crosses the drawing
        if f < 935:
            bx = 620 + 680 * (f - 850) / 85.0
            grad = sk.GradientShader.MakeLinear(
                [sk.Point(bx - 90, 0), sk.Point(bx + 90, 0)],
                [0x00FFFFFF, 0x2EFFFFFF, 0x00FFFFFF], [0.0, 0.5, 1.0],
                sk.TileMode.kClamp)
            pt = sk.Paint()
            pt.setShader(grad)
            cv.save()
            cv.clipRect(sk.Rect.MakeXYWH(620, 330, 680, 440))
            cv.drawRect(sk.Rect.MakeXYWH(620, 330, 680, 440), pt)
            cv.restore()
        else:
            p = min(1.0, (f - 935) / 60.0)
            line = lt.shape(MED, "MIKA — KONBINI CLERK", tracking=0.02)
            placed = line.place(34, 620, 806, align=0)
            cv.save()
            cv.clipRect(sk.Rect.MakeXYWH(620, 770, 680 * p, 60))
            cv.drawPath(placed.path, paint(DARKTXT))
            cv.restore()
    elif f < 1513:
        # storyboard panels on the dark ground
        px = [180 + i * 540 for i in range(3)]
        py = [150, 560]
        pw, ph = 480, 360
        idx = 0
        for r in range(2):
            for c in range(3):
                x, y = px[c], py[r]
                cv.drawRRect(rr(x, y, pw, ph, 8), paint(0xFF151A21))
                cv.drawRRect(rr(x, y, pw, ph, 8),
                             paint(0xFF39424F, 200, style=sk.Paint.kStroke_Style, width=2))
                fill_at = 1100 + idx * 15
                if f >= fill_at:
                    if idx == 4 and f >= 1192:
                        draw_cover(cv, PLATES[4], x, y, pw, ph)
                        panel_flip(cv, x, y, pw, ph, f)
                    else:
                        draw_cover(cv, PLATES[idx], x, y, pw, ph)
                idx += 1
        if f >= 1301:
            line = kt.title(MED, "drawn on twos, counted on ones", size=52, tracking=-0.01)
            cv.save()
            cv.translate(0, 986 - 540)
            ph2 = kt.Phrase(line, ["drawn on twos,", "counted on ones"])
            for g in ph2.read(f - 1301, [0, 26], half=2.0, balance=True, lead=3):
                g.draw(cv, 0xFFB9C2CE)
            cv.restore()
        if f >= 1405:
            p_exp = st.travel(t, 1405 / 60, 1445 / 60)
            if p_exp > 0:
                x = px[1] * (1 - p_exp) + 536 * p_exp
                y = py[1] * (1 - p_exp) + 0 * p_exp
                w = pw + (848 - pw) * p_exp
                h = ph + (1080 - ph) * p_exp
                draw_fit(cv, PLATES[4], x, y, w, h)
                if p_exp >= 1:
                    sign_flip(cv, t, f)
    else:
        # the finished shot: dawn frame, gentle push, copies gather below
        p_push = min(1.0, (f - 1513) / 287.0)
        s = 1.0 + 0.04 * p_push
        cv.save()
        cv.translate(960, 540)
        cv.scale(s, s)
        cv.translate(-960, -540)
        if f < 1560:
            draw_fit(cv, PLATES[4], 536, 0, 848, 1080)
            a = int(255 * (f - 1513) / 47.0)
            draw_fit(cv, PLATES[5], 536, 0, 848, 1080, alpha=a)
        else:
            draw_fit(cv, PLATES[5], 536, 0, 848, 1080)
        cv.restore()
        if f >= 1513 and f < 1560:
            pass
        elif f >= 1560:
            sign_gone = True
        if f >= 1680:
            q = min(1.0, (f - 1680) / 90.0)
            for i in range(6):
                x = 130 + i * 300
                y = 1080 - 190 * q
                draw_fit(cv, PLATES[5], x, y, 260, 330, alpha=int(255 * q))
    counter(cv, f)


def panel_flip(cv, x, y, w, h, f):
    """The sign flip inside panel 5, stepped on twos."""
    sf = f - (f % 2)
    # sign bbox in plate f5 (387x493): (107,200)-(300,345) -> panel cover coords
    s = max(w / 387, h / 493)
    ox = x + (w - 387 * s) / 2
    oy = y + (h - 493 * s) / 2
    x0, y0 = ox + 107 * s, oy + 200 * s
    x1, y1 = ox + 300 * s, oy + 345 * s
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if sf < 1240:
        sy, word = 1.0, "CLOSED"
    elif sf < 1276:
        p = (sf - 1240) / 36.0
        c = np.cos(p * np.pi)
        sy, word = abs(c), ("CLOSED" if c > 0 else "OPEN")
    else:
        sy, word = 1.0, "OPEN"
    cv.save()
    cv.translate(cx, cy)
    cv.scale(1.0, max(0.03, sy))
    cv.translate(-cx, -cy)
    cv.drawRRect(rr(x0, y0, x1 - x0, y1 - y0, 6), paper_paint(x0, y0, x1, y1))
    cv.drawRRect(rr(x0 + 3, y0 + 3, x1 - x0 - 6, y1 - y0 - 6, 4),
                 paint(0xFFB7A67F, 140, style=sk.Paint.kStroke_Style, width=1))
    if sy > 0.3:
        text(cv, word, cx, cy, size=int((x1 - x0) * 0.21), color=DARKTXT)
    cv.restore()




# ---------------------------------------------------------------- S4: departments
NOSTAR = sk.Image.open("work/plates/f6-nostar.png")
DEPTS = [("BIBLE", "bible", 0), ("STAGING", "staging", 1), ("COLOUR", "colour", 2),
         ("MOTION", "motion", 3), ("SOUND", "sound", 4), ("QC", "qc", 5)]
SLOT_X = [100 + i * 297 for i in range(6)]
SLOT_Y, SLOT_W, SLOT_H = 330, 260, 340
ARRIVE = [1935, 2055, 2175, 2295, 2415, 2460]


def s4(cv, t, f):
    cv.clear(INK)
    # slots draw in
    for i, x in enumerate(SLOT_X):
        a = min(1.0, max(0.0, (f - 1800 - i * 8) / 20.0))
        if a <= 0:
            continue
        cv.drawRRect(rr(x, SLOT_Y, SLOT_W, SLOT_H, 8), paint(0xFF151A21, int(255 * a)))
        cv.drawRRect(rr(x, SLOT_Y, SLOT_W, SLOT_H, 8),
                     paint(0xFF39424F, int(200 * a), style=sk.Paint.kStroke_Style, width=2))
        if f >= ARRIVE[i]:
            q = min(1.0, (f - ARRIVE[i]) / 16.0)
            draw_fit(cv, CARDS[DEPTS[i][1]], x, 36, SLOT_W, SLOT_W, alpha=int(255 * q))
            text(cv, DEPTS[i][0], x + SLOT_W / 2, 716, size=34,
                 color=0xFFB9C2CE, alpha=int(255 * q), tracking=0.05)
    # the hero frame travels the line
    if f < 2460:
        if f < 1900:
            p = st.travel(t, 1840 / 60, 1900 / 60)
            x = -300 + (SLOT_X[0] + 300) * p
            draw_cover(cv, PLATES[0], x, SLOT_Y, SLOT_W, SLOT_H)
        else:
            seg = 0
            for i in range(5):
                if f >= ARRIVE[i]:
                    seg = i
            cur = SLOT_X[seg]
            if seg < 5 and f > ARRIVE[seg + 1] - 26:
                p = (f - (ARRIVE[seg + 1] - 26)) / 26.0
                q = min(1.0, p); x = cur + (SLOT_X[seg + 1] - cur) * (q * q * (3 - 2 * q))
            else:
                x = cur
            draw_cover(cv, PLATES[DEPTS[seg][2]], x, SLOT_Y, SLOT_W, SLOT_H)
    else:
        # QC: the wrong frame, the catch, the stamp, the return
        x = SLOT_X[5]
        if f < 2530:
            draw_cover(cv, NOSTAR, x, SLOT_Y, SLOT_W, SLOT_H)
            if f >= 2490:
                q = min(1.0, (f - 2490) / 20.0)
                hx = x + 0.495 * SLOT_W
                hy = SLOT_Y + 0.453 * SLOT_H
                cv.drawCircle(hx, hy, 26, paint(RED, int(255 * q),
                              style=sk.Paint.kStroke_Style, width=4))
        if 2520 <= f < 2600:
            q = min(1.0, (f - 2520) / 10.0)
            r = 90 - 62 * q
            sxp, syp = x + SLOT_W - 34, SLOT_Y + 34
            cv.save()
            cv.translate(sxp, syp)
            cv.rotate(-11)
            cv.translate(-sxp, -syp)
            cv.drawPath(star_path(sxp + 2, syp + 1, r), paint(RED, 80))
            cv.drawPath(star_path(sxp, syp, r), paint(RED, 235))
            cv.drawCircle(sxp, syp, r + 9, paint(RED, 130,
                          style=sk.Paint.kStroke_Style, width=3))
            cv.restore()
        if 2530 <= f < 2600:
            p = st.travel(t, 2530 / 60, 2580 / 60)
            draw_cover(cv, NOSTAR, x, SLOT_Y + 500 * p, SLOT_W, SLOT_H,
                       alpha=int(255 * (1 - p)))
        if f >= 2540:
            p = st.travel(t, 2540 / 60, 2600 / 60)
            y = SLOT_Y - 500 * (1 - p)
            draw_cover(cv, PLATES[5], x, y, SLOT_W, SLOT_H)
            if p >= 1:
                cv.drawPath(star_path(x + 0.495 * SLOT_W, SLOT_Y + 0.453 * SLOT_H, 11),
                            paint(RED))
    if f >= 2620:
        cv.save()
        cv.translate(0, 830 - 540)
        line = kt.title(MED, "DRIFT GETS SENT BACK", size=56, tracking=0.01)
        phr = kt.Phrase(line, ["DRIFT", "GETS SENT BACK"])
        for g in phr.read(f - 2620, [0, 20], half=2.0, balance=True, lead=3):
            g.draw(cv, PAPER)
        cv.restore()
    counter(cv, f)


# ---------------------------------------------------------------- S5: the count
def second_bar(cv, x, y, w=150, alpha=255):
    cv.drawRRect(rr(x, y, w, 26, 5), paint(0xFF1B222C, alpha))
    for i in range(24):
        tx = x + 6 + i * (w - 12) / 24.0
        cv.drawLine(tx, y + 5, tx, y + 21, paint(0xFF39424F, alpha, width=1.5))


def s5(cv, t, f):
    cv.clear(INK)
    if f < 2880:
        # one frame fans out to twenty-four
        draw_cover(cv, PLATES[0], 240, 330, 300, 390)
        text(cv, "x 24", 640, 520, size=64, color=0xFFB9C2CE)
        for i in range(24):
            at = 2760 + i * 4
            if f < at:
                continue
            col, row = i % 8, i // 8
            x = 820 + col * 128
            y = 300 + row * 190
            q = min(1.0, (f - at) / 10.0)
            draw_cover(cv, PLATES[i % 6], x, y, 112, 146, alpha=int(255 * q))
        if f >= 2760:
            cv.save()
            cv.translate(0, 190 - 540)
            line = kt.title(MED, "24 frames = 1 second", size=62, tracking=-0.01)
            phr = kt.Phrase(line, ["24 frames", "= 1 second"])
            for g in phr.read(f - 2760, [0, 24], half=2.0, balance=True, lead=3):
                g.draw(cv, PAPER)
            cv.restore()
    elif f < 2980:
        # the twenty-four compress into one second-bar; the bar multiplies
        p = st.travel(t, 2880 / 60, 2940 / 60)
        for i in range(24):
            col, row = i % 8, i // 8
            tx = 246 + i * (1488 / 24.0)
            x = (820 + col * 128) * (1 - p) + tx * p
            y = (300 + row * 190) * (1 - p) + 330 * p
            if p < 1:
                draw_cover(cv, PLATES[i % 6], x, y,
                           112 * (1 - p) + 52 * p, 146 * (1 - p) + 22 * p)
        if p > 0.45:
            second_bar(cv, 240, 330, w=150 + 1290 * p,
                       alpha=int(255 * (p - 0.45) / 0.55))
        if f >= 2940:
            for s in range(1, 60):
                at = 2940 + s * 1
                if f < at:
                    continue
                col, row = s % 10, s // 10
                second_bar(cv, 135 + col * 165, 430 + row * 68, alpha=120)
    else:
        for s in range(60):
            col, row = s % 10, s // 10
            second_bar(cv, 135 + col * 165, 300 + row * 68, alpha=110)
        second_bar(cv, 240, 330, w=1530)
        cv.save()
        cv.translate(0, 560 - 540)
        line = kt.title(MED, "NOTHING SHIPS UNCHECKED.", size=64, tracking=-0.01)
        phr = kt.Phrase(line, ["NOTHING SHIPS", "UNCHECKED."])
        for g in phr.read(f - 2980, [0, 22], half=2.1, balance=True, lead=3):
            g.draw(cv, PAPER)
        cv.restore()
        q = min(1.0, (f - 3002) / 20.0)
        if q > 0:
            x0, y0, x1, y1 = line.ink
            cv.drawPath(star_path(960 + (x1 - x0) / 2 + 40, 560, 13), paint(RED, int(255 * q)))
    counter(cv, f, size=34 + int(20 * max(0.0, min(1.0, (f - 3120) / 120.0))))


# ---------------------------------------------------------------- S6: the close
def s6(cv, t, f):
    cv.clear(INK)
    if f < 3300:
        a = int(255 * (1 - min(1.0, (f - 3240) / 50.0)))
        if a > 0:
            for s in range(60):
                col, row = s % 10, s // 10
                second_bar(cv, 135 + col * 165, 300 + row * 68, alpha=int(110 * a / 255))
    p = st.travel(t, 3240 / 60, 3300 / 60)
    if p > 0:
        w = 900 + 600 * p
        h = w * 1024 / 2400
        draw_fit(cv, BANNER, 960 - w / 2, 420 - h / 2, w, h, alpha=int(255 * p))
        if f >= 3300:
            q = 0.5 + 0.5 * np.sin((f - 3300) / 9.0)
            cv.drawPath(star_path(960 - w / 2 + 0.433 * w, 420 - h / 2 + 0.412 * h,
                                  12 + 3 * q), paint(RED))
    if f >= 3330:
        cv.save()
        cv.translate(0, 845 - 540)
        line = kt.title(MED, "every frame counted", size=58, tracking=-0.01)
        phr = kt.Phrase(line, ["every frame", "counted"])
        for g in phr.read(f - 3330, [0, 24], half=2.0, balance=True, lead=3):
            g.draw(cv, PAPER)
        cv.restore()
    if f >= 3480:
        text(cv, "github.com/jmanhype/jevmax-anime-studio", 960, 1046,
             size=27, color=MUTE, face=REG)
    if f >= 3420:
        line = lt.shape(MED, f"{min(f, 3600):,}", features={"tnum": True})
        placed = line.place(110, 960, 992, align=0.5)
        cv.drawPath(placed.path, paint(PAPER))
    if f < 3540:
        counter(cv, f)
    elif f < 3600:
        counter(cv, f, alpha=int(200 * (1 - (f - 3540) / 60.0)))


SECTIONS = [(0, s1), (418, s2), (660, s3), (1800, s4), (2700, s5), (3240, s6)]




def scene(t, frame):
    surf = sk.Surface(W, H)
    cv = surf.getCanvas()
    fn = SECTIONS[0][1]
    for start, candidate in SECTIONS:
        if frame >= start:
            fn = candidate
    fn(cv, t, frame)
    gp = sk.Paint(AntiAlias=True, Alphaf=0.5)
    gp.setBlendMode(sk.BlendMode.kOverlay)
    cv.drawImageRect(GRAIN[frame % 4], sk.Rect.MakeWH(W, H), sk.SamplingOptions(sk.FilterMode.kLinear), gp)
    vg = sk.GradientShader.MakeRadial(
        (W / 2, H / 2), 1180,
        [0x00000000, 0x00000000, 0x2E000000], [0.0, 0.62, 1.0],
        sk.TileMode.kClamp)
    vp = sk.Paint(AntiAlias=True)
    vp.setShader(vg)
    cv.drawRect(sk.Rect.MakeWH(W, H), vp)
    return to_array(surf)
