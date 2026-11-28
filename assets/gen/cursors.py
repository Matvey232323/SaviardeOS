#!/usr/bin/env python3
# Оригинальный курсор SAVIARDE: python cursors.py <icons_dir>
# Тёмный графит с тёплой светлой обводкой, мягкие скругления; ожидание — янтарная дуга.
import os, sys, math, shutil, subprocess, tempfile
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from icons_core import L, A, C, P, U, RR, ring, path_d
from shapely import affinity

OUT = os.path.join(sys.argv[1], 'Saviarde-Cursor')
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f'{OUT}/cursors')
SIZES = (24, 32, 48, 64)
FILL = (30, 30, 29, 255); EDGE = (246, 241, 232, 255); AMB = (217, 163, 92, 255)
BASE = 32.0   # дизайн в сетке 32x32
TMP = tempfile.mkdtemp()


def render(geom, size, edge_w=1.6, accent=None, shadow=True):
    """geom в сетке 32 -> RGBA size x size (с тенью и обводкой)."""
    ss = 8; k = size * ss / BASE
    im = Image.new('RGBA', (size * ss, size * ss), (0, 0, 0, 0))

    def poly(d, g, col):
        gs = [g] if g.geom_type == 'Polygon' else list(g.geoms)
        for p in gs:
            ext = [(x * k, y * k) for x, y in p.exterior.coords]
            d.polygon(ext, fill=col)
            for hole in p.interiors:
                d.polygon([(x * k, y * k) for x, y in hole.coords], fill=(0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        poly(ImageDraw.Draw(sh), affinity.translate(geom.buffer(edge_w), .6, 1.1), (0, 0, 0, 70))
        from PIL import ImageFilter
        sh = sh.filter(ImageFilter.GaussianBlur(1.2 * k))
        im.alpha_composite(sh)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    poly(d, geom.buffer(edge_w, join_style='round'), EDGE)
    poly(d, geom, FILL)
    if accent is not None:
        g, col = accent
        poly(d, g, col)
    im.alpha_composite(lay)
    return im.resize((size, size), Image.LANCZOS)


def arrow():
    # своя стрелка: короче хвост, скруглённая, с «трафаретной» засечкой
    g = P([(5, 3.5), (5, 23), (10, 18.3), (13.6, 26.2), (17.2, 24.6), (13.7, 16.8), (20.5, 16.5)])
    return g.buffer(.9, join_style='round').buffer(-.5, join_style='round')


def hand():
    palm = RR(9.5, 13, 13, 12.5, 4.5)
    finger = RR(10, 3, 4.6, 13, 2.3)
    k1 = RR(14.6, 10.5, 3.8, 6.5, 1.9); k2 = RR(18.4, 11.5, 3.8, 6, 1.9)
    thumb = affinity.rotate(RR(5.2, 13.5, 4.2, 9, 2.1), -35, origin=(9.4, 16))
    return U(palm, finger, k1, k2, thumb).buffer(.3)


def grab(closed=False):
    palm = RR(9, 12, 14, 13, 5)
    if closed:
        return U(palm, *[RR(9.5 + 3.4 * i, 9.5, 3.3, 5, 1.6) for i in range(4)]).buffer(.3)
    return U(palm, *[RR(9 + 3.6 * i, 5 + (0 if i in (1, 2) else 1.5), 3.4, 9, 1.7) for i in range(4)],
             affinity.rotate(RR(5, 13, 4, 8, 2), -35, origin=(9, 16))).buffer(.3)


def ibeam():
    return U(L([(16, 7), (16, 25)], 2.2), L([(12, 5.5), (14, 6.5), (16, 7), (18, 6.5), (20, 5.5)], 2),
             L([(12, 26.5), (14, 25.5), (16, 25), (18, 25.5), (20, 26.5)], 2))


def dbl(angle):
    g = U(L([(7, 16), (25, 16)], 2.6), P([(3.5, 16), (9.5, 10.5), (9.5, 21.5)]), P([(28.5, 16), (22.5, 10.5), (22.5, 21.5)]))
    return affinity.rotate(g.buffer(.4, join_style='round'), angle, origin=(16, 16))


def move():
    g = U(dbl(0), dbl(90))
    return g


def cross():
    return U(L([(16, 4), (16, 13)], 2.2), L([(16, 19), (16, 28)], 2.2), L([(4, 16), (13, 16)], 2.2), L([(19, 16), (28, 16)], 2.2))


def forbidden():
    return U(ring(16, 16, 9, 3.2), L([(9.8, 22.2), (22.2, 9.8)], 3.2))


def help_():
    q = U(A(23, 20, 3.3, 180, 400, 2.2), L([(23, 23.4), (23, 25)], 2.2), C(23, 28.3, 1.3))
    return U(arrow(), q)


def corner(angle):
    g = U(L([(9, 9), (23, 23)], 2.6), P([(6, 6), (14.5, 6.6), (6.6, 14.5)]), P([(26, 26), (17.5, 25.4), (25.4, 17.5)]))
    return affinity.rotate(g.buffer(.4, join_style='round'), angle, origin=(16, 16))


def side(dir_):
    g = U(L([(16, 9), (16, 26)], 2.6), P([(16, 4.5), (10.5, 11), (21.5, 11)]), L([(9, 27.5), (23, 27.5)], 2.4))
    return affinity.rotate(g.buffer(.4, join_style='round'), {'top': 0, 'right': 90, 'bottom': 180, 'left': 270}[dir_], origin=(16, 16))


def copy_badge(sym):
    b = C(24, 24, 5.6)
    if sym == '+':
        s = U(L([(24, 21), (24, 27)], 1.8), L([(21, 24), (27, 24)], 1.8))
    elif sym == 'link':
        s = U(L([(21.5, 26.5), (26.5, 21.5)], 1.8), L([(23, 21.5), (26.5, 21.5), (26.5, 25)], 1.8))
    else:
        s = L([(21.5, 26.5), (26.5, 21.5)], 1.8)
    return U(arrow(), b), (s, EDGE)


def write_cursor(name, frames, hot, delay=None):
    cfg = os.path.join(TMP, name + '.cfg')
    lines = []
    for fi, (geom, extra) in enumerate(frames):
        for s in SIZES:
            png = os.path.join(TMP, f'{name}-{s}-{fi}.png')
            render(geom, s, accent=extra).save(png)
            hx, hy = round(hot[0] * s / BASE), round(hot[1] * s / BASE)
            lines.append(f'{s} {hx} {hy} {png}' + (f' {delay}' if delay else ''))
    open(cfg, 'w').write('\n'.join(lines) + '\n')
    subprocess.run(['xcursorgen', cfg, f'{OUT}/cursors/{name}'], check=True)


def busy_frames(base_arrow=True, n=12):
    fr = []
    for i in range(n):
        a0 = i * 360 / n
        if base_arrow:
            g = U(arrow(), C(24.5, 24.5, 6.4))
            acc = (A(24.5, 24.5, 4, a0, a0 + 250, 1.9), AMB)
        else:
            g = C(16, 16, 9.5)
            acc = (A(16, 16, 6.2, a0, a0 + 250, 2.8), AMB)
        fr.append((g, acc))
    return fr


write_cursor('left_ptr', [(arrow(), None)], (5, 3.5))
write_cursor('hand2', [(hand(), None)], (12.3, 3.5))
write_cursor('openhand', [(grab(), None)], (16, 12))
write_cursor('closedhand', [(grab(True), None)], (16, 14))
write_cursor('xterm', [(ibeam(), None)], (16, 16))
write_cursor('watch', busy_frames(False), (16, 16), delay=60)
write_cursor('left_ptr_watch', busy_frames(True), (5, 3.5), delay=60)
write_cursor('sb_h_double_arrow', [(dbl(0), None)], (16, 16))
write_cursor('sb_v_double_arrow', [(dbl(90), None)], (16, 16))
write_cursor('fd_double_arrow', [(dbl(45), None)], (16, 16))
write_cursor('bd_double_arrow', [(dbl(-45), None)], (16, 16))
write_cursor('fleur', [(move(), None)], (16, 16))
write_cursor('crosshair', [(cross(), None)], (16, 16))
write_cursor('crossed_circle', [(C(16, 16, 10.5), (U(ring(16, 16, 6.6, 2.4), L([(11.6, 20.4), (20.4, 11.6)], 2.4)), (214, 104, 78, 255)))], (16, 16))
write_cursor('question_arrow', [(help_(), None)], (5, 3.5))
write_cursor('top_left_corner', [(corner(0), None)], (6, 6))
write_cursor('bottom_right_corner', [(corner(0), None)], (26, 26))
write_cursor('top_right_corner', [(corner(90), None)], (26, 6))
write_cursor('bottom_left_corner', [(corner(90), None)], (6, 26))
write_cursor('top_side', [(side('top'), None)], (16, 4.5))
write_cursor('bottom_side', [(side('bottom'), None)], (16, 27.5))
write_cursor('left_side', [(side('left'), None)], (4.5, 16))
write_cursor('right_side', [(side('right'), None)], (27.5, 16))
g, acc = copy_badge('+'); write_cursor('copy', [(g, acc)], (5, 3.5))
g, acc = copy_badge('link'); write_cursor('alias', [(g, acc)], (5, 3.5))
write_cursor('pencil', [(affinity.rotate(U(RR(14, 2, 5, 22, 1.5), P([(14, 24), (19, 24), (16.5, 30)])), 40, origin=(16.5, 30)), None)], (8, 26))

ALIASES = {
    'left_ptr': ['default', 'arrow', 'top_left_arrow', 'X_cursor', 'x-cursor', 'right_ptr', 'context-menu', 'center_ptr', 'draft', 'dnd-none', 'dnd-move', 'move-arrow'],
    'hand2': ['pointer', 'hand1', 'hand', 'pointing_hand', 'e29285e634086352946a0e7090d73106', '9d800788f1b08800ae810202380a0822'],
    'openhand': ['grab', 'all-scroll', '5aca4d189052212118709018842178c0'],
    'closedhand': ['grabbing', 'dnd-grab', '208530c400c041818281048008011002'],
    'xterm': ['text', 'ibeam', 'vertical-text'],
    'watch': ['wait', 'clock'],
    'left_ptr_watch': ['progress', 'half-busy', '00000000000000020006000e7e9ffc3f', '08e8e1c95fe2fc01f976f1e063a24ccd', '3ecb610c1bf2410f44200f48c40d3599'],
    'sb_h_double_arrow': ['ew-resize', 'col-resize', 'h_double_arrow', 'size_hor', 'size-hor', 'split_h', 'e-resize', 'w-resize', '14fef782d02440884392942c1120523', '028006030e0e7ebffc7f7070c0600140'],
    'sb_v_double_arrow': ['ns-resize', 'row-resize', 'v_double_arrow', 'size_ver', 'size-ver', 'split_v', 'n-resize', 's-resize', '00008160000006810000408080010102', '2870a09082c103050810ffdffffe0204'],
    'fd_double_arrow': ['nesw-resize', 'size_bdiag', 'ne-resize', 'sw-resize', 'fcf1c3c7cd4491d801f1e1c78f100000'],
    'bd_double_arrow': ['nwse-resize', 'size_fdiag', 'nw-resize', 'se-resize', 'c7088f0f3e6c8088236ef8e1e3e70000'],
    'fleur': ['move', 'size_all', 'pointer_move', '4498f0e0c1937ffe01fd06f973665830', '9081237383d90e509aa00f00170e968f'],
    'crosshair': ['cross', 'tcross', 'cross_reverse', 'diamond_cross', 'cell', 'plus', 'color-picker', 'target'],
    'crossed_circle': ['not-allowed', 'no-drop', 'forbidden', 'circle', 'dnd-no-drop', 'dnd_no_drop', '03b6e0fcb3499374a867c041f52298f0'],
    'question_arrow': ['help', 'whats_this', 'left_ptr_help', 'dnd-ask', '5c6cd98b3f3ebcb1f9c7f1c204630408', 'd9ce0ab605698f320427677b458ad60b'],
    'top_left_corner': ['ul_angle'], 'top_right_corner': ['ur_angle'], 'bottom_left_corner': ['ll_angle'], 'bottom_right_corner': ['lr_angle'],
    'copy': ['dnd-copy', '1081e37283d90000800003c07f3ef6bf', '6407b0e94181790501fd1e167b474872', 'b66166c04f8c3109214a4fbd64a50fc8'],
    'alias': ['link', 'dnd-link', '3085a0e285430894940527032f8b26df', '640fb0e74195791501fd1ed57b41487f', 'a2a266d0498c3104214a47bd64ab0fc8'],
    'pencil': ['draft_large', 'draft_small'],
}
for tgt, names in ALIASES.items():
    for n in names:
        p = f'{OUT}/cursors/{n}'
        if not os.path.lexists(p):
            os.symlink(tgt, p)
open(f'{OUT}/index.theme', 'w').write('[Icon Theme]\nName=Saviarde Cursor\nComment=SAVIARDE original cursor\n')
open(f'{OUT}/cursor.theme', 'w').write('[Icon Theme]\nName=Saviarde-Cursor\nInherits=Saviarde-Cursor\n')
# лист предпросмотра
prev = Image.new('RGBA', (11 * 72, 3 * 72), (70, 68, 64, 255))
names = ['left_ptr', 'hand2', 'xterm', 'watch', 'left_ptr_watch', 'openhand', 'closedhand', 'fleur', 'sb_h_double_arrow', 'sb_v_double_arrow',
         'fd_double_arrow', 'bd_double_arrow', 'crosshair', 'crossed_circle', 'question_arrow', 'top_side', 'right_side', 'top_left_corner', 'copy', 'alias', 'pencil']
for i, n in enumerate(names):
    im = Image.open(os.path.join(TMP, f'{n}-64-0.png'))
    prev.alpha_composite(im, (4 + (i % 11) * 72, 4 + (i // 11) * 72))
prev.save(os.path.join(TMP, '..', 'saviarde-cursor-preview.png'))
print('cursors:', len(os.listdir(f'{OUT}/cursors')), 'preview:', os.path.abspath(os.path.join(TMP, '..', 'saviarde-cursor-preview.png')))
