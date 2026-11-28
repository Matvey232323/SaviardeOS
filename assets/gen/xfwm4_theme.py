#!/usr/bin/env python3
# Оригинальная тема рамок окон SAVIARDE для xfwm4: python xfwm4_theme.py <themes_dir>
# Кнопки справа: свернуть / развернуть / закрыть. Символы — та же геометрия, что в значках.
# «Закрыть» при наведении — терракотовая скруглённая плашка.
import os, sys, shutil
from PIL import Image, ImageDraw

OUT = os.path.join(sys.argv[1], 'Saviarde-Dark', 'xfwm4')
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
H = 34            # высота заголовка
BW = 38           # ширина кнопки
SS = 4            # суперсэмплинг
BG_A = (36, 36, 35)      # активное окно
BG_I = (30, 30, 29)      # неактивное
EDGE = (58, 57, 54)      # тонкая верхняя кромка
INK_A = (226, 222, 214); INK_I = (120, 117, 112)
mix = lambda c, k: tuple(int(v + (255 - v) * k) for v in c)
HOV = mix(BG_A, .09) + (255,); PRESS = mix(BG_A, .15) + (255,)
CLAY = (201, 92, 66); CLAY_P = (170, 74, 52)


def canvas(w, h, bg, top=True):
    im = Image.new('RGBA', (w * SS, h * SS), bg + (255,))
    if top:
        ImageDraw.Draw(im).rectangle([0, 0, w * SS, SS - 1], fill=EDGE + (255,))
    return im


def save(im, name):
    w, h = im.size
    im.resize((w // SS, h // SS), Image.LANCZOS).save(os.path.join(OUT, name))


def glyph(d, kind, col, cx, cy, s=SS):
    lw = int(1.6 * s); r = 5.2 * s
    if kind == 'close':
        d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=col, width=lw)
        d.line([(cx + r, cy - r), (cx - r, cy + r)], fill=col, width=lw)
        for x, y in ((cx - r, cy - r), (cx + r, cy + r), (cx + r, cy - r), (cx - r, cy + r)):
            d.ellipse([x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2], fill=col)
    elif kind == 'hide':
        d.rounded_rectangle([cx - r, cy - lw / 2, cx + r, cy + lw / 2], radius=lw / 2, fill=col)
    elif kind == 'maximize':
        d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=2.2 * s, outline=col, width=lw)
    elif kind == 'maximize-toggled':
        o = 2.4 * s
        d.rounded_rectangle([cx - r + o, cy - r - o * .2, cx + r + o * .2, cy + r - o], radius=2 * s, outline=col, width=lw)
        d.rounded_rectangle([cx - r - o * .2, cy - r + o, cx + r - o, cy + r + o * .2], radius=2 * s, fill=None, outline=col, width=lw)
    elif kind == 'menu':
        for dx in (-5, 0, 5):
            d.ellipse([cx + dx * s - 1.4 * s, cy - 1.4 * s, cx + dx * s + 1.4 * s, cy + 1.4 * s], fill=col)
    elif kind in ('shade', 'stick'):
        d.line([(cx - r, cy + 2 * s), (cx, cy - 3 * s), (cx + r, cy + 2 * s)], fill=col, width=lw)


def button(kind, state):
    active = state != 'inactive'
    bg = BG_A if active else BG_I
    im = canvas(BW, H, bg)
    d = ImageDraw.Draw(im, 'RGBA')
    x0, y0, x1, y1 = 5 * SS, 5 * SS, (BW - 5) * SS, (H - 5) * SS
    ink = INK_A if active else INK_I
    if state in ('prelight', 'pressed'):
        if kind == 'close':
            d.rounded_rectangle([x0, y0, x1, y1], radius=7 * SS, fill=(CLAY if state == 'prelight' else CLAY_P) + (255,))
            ink = (252, 246, 240)
        else:
            d.rounded_rectangle([x0, y0, x1, y1], radius=7 * SS, fill=HOV if state == 'prelight' else PRESS)
    glyph(d, kind, ink + (255,), BW * SS / 2, H * SS / 2)
    return im


for kind in ('close', 'hide', 'maximize', 'maximize-toggled', 'menu', 'shade', 'stick', 'shade-toggled', 'stick-toggled'):
    base = kind.replace('-toggled', '') if kind.startswith(('shade', 'stick')) else kind
    for st in ('active', 'inactive', 'prelight', 'pressed'):
        save(button(base, st), f'{kind}-{st}.png')

for st, bg in (('active', BG_A), ('inactive', BG_I)):
    for i in range(1, 6):
        save(canvas(4, H, bg), f'title-{i}-{st}.png')
    # верхние углы со скруглением 10 px (picom всё равно скругляет окно целиком)
    for side in ('left', 'right'):
        im = Image.new('RGBA', (12 * SS, H * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0 if side == 'left' else -12 * SS, 0, (24 if side == 'left' else 12) * SS, H * SS + 12 * SS], radius=10 * SS, fill=bg + (255,))
        d.rounded_rectangle([0 if side == 'left' else -12 * SS, 0, (24 if side == 'left' else 12) * SS, H * SS + 12 * SS], radius=10 * SS, outline=EDGE + (255,), width=SS)
        d.rectangle([0, SS, 12 * SS, H * SS], fill=None)
        save(im, f'top-{side}-{st}.png')
    edge = (24, 24, 23)
    for n, (w, h) in (('left', (1, 16)), ('right', (1, 16)), ('bottom', (16, 1)), ('bottom-left', (1, 1)), ('bottom-right', (1, 1))):
        Image.new('RGBA', (w, h), edge + (255,)).save(os.path.join(OUT, f'{n}-{st}.png'))

open(os.path.join(OUT, 'themerc'), 'w').write('''# SAVIARDE window frame (original)
button_offset=4
button_spacing=0
show_app_icon=false
full_width_title=true
title_vertical_offset_active=0
title_vertical_offset_inactive=0
title_horizontal_offset=8
title_shadow_active=false
title_shadow_inactive=false
active_text_color=#E2DED6
inactive_text_color=#7A7772
shadow_delta_height=2
shadow_delta_width=0
shadow_delta_x=0
shadow_delta_y=-5
shadow_opacity=40
''')
print('xfwm4 theme ok:', len(os.listdir(OUT)), 'files')

# ---- кнопки окна в программах GTK3/GTK4 (заменяем картинки темы), 16 и 32 px
for gtk in ('gtk-3.0', 'gtk-4.0'):
    WA = os.path.join(sys.argv[1], 'Saviarde-Dark', gtk, 'windows-assets')
    if not os.path.isdir(WA):
        continue
    for kind, gl in (('close', 'close'), ('maximize', 'maximize'), ('minimize', 'hide'), ('restore', 'maximize-toggled')):
        for st in ('', '-hover', '-active', '-backdrop', '-backdrop-hover'):
            for dark in ('', '-dark'):
                for scale, sz in (('', 16), ('@2', 32)):
                    s2 = 8; im = Image.new('RGBA', (sz * s2, sz * s2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
                    ink = INK_I if st == '-backdrop' else INK_A
                    if st in ('-hover', '-active', '-backdrop-hover'):
                        if kind == 'close':
                            d.rounded_rectangle([0, 0, sz * s2 - 1, sz * s2 - 1], radius=sz * s2 * .3, fill=(CLAY if st != '-active' else CLAY_P) + (255,))
                            ink = (252, 246, 240)
                        else:
                            d.rounded_rectangle([0, 0, sz * s2 - 1, sz * s2 - 1], radius=sz * s2 * .3, fill=(255, 255, 255, 30 if st != '-active' else 46))
                    glyph(d, gl, ink + (255,), sz * s2 / 2, sz * s2 / 2, s=s2 * sz / 22)
                    im.resize((sz, sz), Image.LANCZOS).save(os.path.join(WA, f'titlebutton-{kind}{st}{dark}{scale}.png'))
print('gtk window buttons ok')
