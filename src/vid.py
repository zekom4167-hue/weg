# -*- coding: utf-8 -*-
"""vid.py <version> — فيديو برومو 1080x1920 من صور الشاشات.
قاعدة: ممنوع خلط عربي ولاتيني في سطر واحد (الخط العربي مفيهوش حروف لاتينية).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

V = sys.argv[1] if len(sys.argv) > 1 else '6.6'
KEY = V.replace('.', '')
W, H, FPS = 1080, 1920, 25
SHOTS = f'/downloads/shots/v{KEY}'
OUT = f'/downloads/weg/vid{KEY}/frames'
AR = '/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf'
ARR = '/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
LATR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
DARK = (14, 15, 18)
RED = (224, 62, 62)
GOLD = (242, 183, 5)
GOLD2 = (240, 217, 168)
INK = (244, 245, 247)
MUT = (154, 162, 177)

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))


def bg_layer():
    img = Image.new('RGB', (W, H), DARK)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(14 + 9 * t), int(15 + 8 * t), int(18 + 11 * t)))
    glow = Image.new('RGB', (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-420, -700, 820, 420], fill=(126, 28, 28))
    gd.ellipse([520, 1520, 1420, 2260], fill=(66, 50, 6))
    glow = glow.filter(ImageFilter.GaussianBlur(200))
    img = Image.blend(img, glow, 0.5)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 9], fill=RED)
    d.rectangle([0, 9, W, 12], fill=GOLD)
    return img


BASE = bg_layer()


def f_ar(size):
    return ImageFont.truetype(AR, size)


def f_arr(size):
    return ImageFont.truetype(ARR, size)


def f_lat(size, bold=True):
    return ImageFont.truetype(LAT if bold else LATR, size)


def ar(img, y, text, size, fill, maxw=940, reg=False, shadow=False):
    """سطر عربي فقط — نص لاصق في النص (anchor ma)."""
    d = ImageDraw.Draw(img)
    path = ARR if reg else AR
    f = ImageFont.truetype(path, size)
    while size > 20 and d.textlength(text, font=f, direction='rtl') > maxw:
        size -= 3
        f = ImageFont.truetype(path, size)
    if shadow:
        d.text((W // 2 + 2, y + 4), text, font=f, fill=(0, 0, 0), anchor='ma', direction='rtl')
    d.text((W // 2, y), text, font=f, fill=fill, anchor='ma', direction='rtl')


def lat(img, y, text, size, fill, bold=True, spacing=0):
    d = ImageDraw.Draw(img)
    f = f_lat(size, bold)
    if spacing:
        total = sum(d.textlength(c, font=f) + spacing for c in text) - spacing
        x = (W - total) / 2
        for c in text:
            d.text((x, y), c, font=f, fill=fill, anchor='la')
            x += d.textlength(c, font=f) + spacing
    else:
        d.text((W // 2, y), text, font=f, fill=fill, anchor='ma')


def mm_mark(img, cx, cy, size):
    """علامة MM زي اللي في التطبيق: مربع داكن + حد ذهبي + حرفين M."""
    d = ImageDraw.Draw(img)
    s = size
    x0, y0 = cx - s / 2, cy - s / 2
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=s * 0.26, fill=(21, 22, 27),
                        outline=GOLD2, width=max(2, int(s * 0.042)))
    lw = max(2, int(s * 0.055))
    u = s / 64.0
    for dx in (0, 20):
        pts = [(x0 + (13 + dx) * u, y0 + 45 * u), (x0 + (13 + dx) * u, y0 + 21 * u),
               (x0 + (22 + dx) * u, y0 + 34 * u), (x0 + (31 + dx) * u, y0 + 21 * u),
               (x0 + (31 + dx) * u, y0 + 45 * u)]
        d.line(pts, fill=GOLD2, width=lw, joint='curve')


def rounded(im, r):
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=r, fill=255)
    out = im.convert('RGBA')
    out.putalpha(mask)
    return out


def phone(shot_path, h=1120):
    im = Image.open(shot_path).convert('RGB')
    w = int(im.size[0] * h / im.size[1])
    im = im.resize((w, h), Image.LANCZOS)
    im = rounded(im, 44)
    frame = Image.new('RGBA', (w + 18, h + 18), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([0, 0, w + 17, h + 17], radius=54, fill=(32, 34, 40, 255),
                         outline=(84, 72, 44, 255), width=3)
    frame.paste(im, (9, 9), im)
    sh = Image.new('RGBA', (w + 140, h + 140), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([70, 70, w + 70, h + 70], radius=54, fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(34))
    return frame, sh


def intro_card():
    img = BASE.copy()
    mm_mark(img, W // 2, 700, 250)
    lat(img, 880, 'WEG', 96, INK, spacing=10)
    ar(img, 1020, 'النسخة تمانية وتسعة', 76, GOLD2)
    ar(img, 1150, 'دروس جديدة وأفعال أكتر', 42, MUT, reg=True)
    return img


def shot_frame(shot, caption, i):
    img = BASE.copy()
    frame, sh = phone(shot)
    x = (W - frame.size[0]) // 2
    k = min(1.0, i / 14.0)
    y = int(400 + (1 - k) * 70)
    img.paste(sh, (x - 61, y - 61), sh)
    img.paste(frame, (x, y), frame)
    ar(img, 190, caption, 58, INK, 980, shadow=True)
    lat(img, 300, 'WEG  v' + V, 34, GOLD, spacing=2)
    return img


def outro():
    img = BASE.copy()
    mm_mark(img, W // 2, 560, 230)
    ar(img, 750, 'كورس ألماني كامل بالعربي', 62, INK)
    lat(img, 862, 'A1  -  C2', 46, GOLD)
    ar(img, 950, 'مجاني بالكامل، بدون أي اشتراك', 42, GOLD2)
    ar(img, 1120, 'محمد ماجد، مالك ومطوّر', 42, INK, reg=True)
    lat(img, 1195, 'MOHAMED MAGED  /  OWNER & DEVELOPER', 26, MUT, bold=False)
    return img


SEGS = [
    ('card', None, 3.0),
    ('shot', f'{SHOTS}/82-lesson-a2-16.png', 5.5),
    ('shot', f'{SHOTS}/83-lesson-b1-16-grammar.png', 5.5),
    ('shot', f'{SHOTS}/84-verbs.png', 5.0),
    ('shot', f'{SHOTS}/85-vprep.png', 5.0),
    ('outro', None, 4.0),
]
CAPS = {
    f'{SHOTS}/82-lesson-a2-16.png': 'درس جديد عن المناسبات والحفلات',
    f'{SHOTS}/83-lesson-b1-16-grammar.png': 'درس جديد عن النادي والعمل التطوعي',
    f'{SHOTS}/84-verbs.png': 'جدول تصريف أربعين فعل',
    f'{SHOTS}/85-vprep.png': 'أربعين فعل بحرف الجر الصح',
}

total = sum(int(s[2] * FPS) for s in SEGS)
n = 0
for kind, a, dur in SEGS:
    frames = int(dur * FPS)
    if kind == 'card':
        base = intro_card()
        for i in range(frames):
            img = base.copy()
            ImageDraw.Draw(img).rectangle([0, H - 8, int(W * (n + i) / total), H], fill=RED)
            img.save(f'{OUT}/f{n + i:05d}.png')
    elif kind == 'outro':
        base = outro()
        for i in range(frames):
            img = base.copy()
            ImageDraw.Draw(img).rectangle([0, H - 8, int(W * (n + i) / total), H], fill=RED)
            img.save(f'{OUT}/f{n + i:05d}.png')
    else:
        for i in range(frames):
            img = shot_frame(a, CAPS[a], i)
            ImageDraw.Draw(img).rectangle([0, H - 8, int(W * (n + i) / total), H], fill=RED)
            img.save(f'{OUT}/f{n + i:05d}.png')
    n += frames
print('frames', n)
