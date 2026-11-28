# SAVIARDE icon system — core geometry and SVG builders.
# All icons are original: built from simple primitives (lines, arcs, rounded
# rectangles), buffered into filled outlines with shapely.  The signature of
# the family is the "stencil gap": every glyph is drawn with an even heavy
# stroke and small cuts, like the S in the SAVIARDE logo.
import math
from shapely.geometry import LineString, Polygon, Point, box, MultiPolygon, GeometryCollection
from shapely.ops import unary_union
from shapely import affinity

CAP = dict(cap_style='round', join_style='round')
FLAT = dict(cap_style='flat', join_style='mitre')


def arc_pts(cx, cy, r, a0, a1, n=None):
    """Points on an arc, angles in degrees, screen coords (y down), clockwise positive."""
    if n is None:
        n = max(8, int(abs(a1 - a0) / 4))
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def L(pts, w, flat=False):
    return LineString(pts).buffer(w / 2, **(FLAT if flat else CAP))


def A(cx, cy, r, a0, a1, w, flat=False):
    return L(arc_pts(cx, cy, r, a0, a1), w, flat)


def C(cx, cy, r):
    return Point(cx, cy).buffer(r, 64)


def ring(cx, cy, r, w):
    return C(cx, cy, r + w / 2).difference(C(cx, cy, r - w / 2))


def RR(x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    if r <= 0:
        return box(x, y, x + w, y + h)
    return box(x + r, y + r, x + w - r, y + h - r).buffer(r, 32)


def RRo(x, y, w, h, r, sw):
    outer = RR(x - sw / 2, y - sw / 2, w + sw, h + sw, r + sw / 2)
    inner = RR(x + sw / 2, y + sw / 2, w - sw, h - sw, max(0.0, r - sw / 2))
    return outer.difference(inner)


def P(pts):
    return Polygon(pts)


def U(*g):
    return unary_union([x for x in g if x is not None])


def gap(geom, cuts):
    """Stencil cuts: list of (x, y, w, h, angle_deg)."""
    for c in cuts:
        x, y, w, h = c[:4]
        ang = c[4] if len(c) > 4 else 0
        r = box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        if ang:
            r = affinity.rotate(r, ang, origin=(x, y))
        geom = geom.difference(r)
    return geom


def path_d(geom, nd=2):
    """Shapely (Multi)Polygon -> SVG path data (even-odd)."""
    if geom.is_empty:
        return ''
    polys = []
    if isinstance(geom, Polygon):
        polys = [geom]
    elif isinstance(geom, (MultiPolygon, GeometryCollection)):
        polys = [g for g in geom.geoms if isinstance(g, Polygon)]
    out = []
    f = lambda v: f'{v:.{nd}f}'.rstrip('0').rstrip('.')
    for p in polys:
        for ring_ in [p.exterior] + list(p.interiors):
            cs = list(ring_.coords)
            if len(cs) < 3:
                continue
            out.append('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in cs[:-1]) + 'Z')
    return ''.join(out)


def scale_to(geom, box_size, target):
    """Scale geometry designed in a `box_size` square to a `target` (x, y, size) square."""
    x, y, s = target
    k = s / box_size
    g = affinity.scale(geom, k, k, origin=(0, 0))
    return affinity.translate(g, x, y)


# ---------------------------------------------------------------- palette
PAL = {
    'amber':    ('#E7B46E', '#B97E3B', '#FBF6EE'),
    'graphite': ('#4D4C4A', '#252524', '#F2EEE7'),
    'sand':     ('#E6D9BE', '#BCA67E', '#2C2722'),
    'slate':    ('#7598BA', '#3F5E7E', '#F7F4EE'),
    'sage':     ('#93B58D', '#567752', '#F7F5EF'),
    'clay':     ('#DE8167', '#A84B36', '#FBF4EF'),
    'plum':     ('#A486BB', '#664A7E', '#F8F4F9'),
    'teal':     ('#74BAB3', '#3B7C76', '#F4F9F8'),
    'ink':      ('#46566B', '#202935', '#F1EEE8'),
    'cream':    ('#F6F1E8', '#D9D0C1', '#2B2621'),
}
AMBER = '#D9A35C'


def tile_svg(glyph, color, accent=None, glyph_box=100):
    """App icon: rounded tile + gradient + soft top light + inner rim + glyph with drop."""
    c1, c2, ink = PAL[color]
    d = path_d(glyph)
    acc = ''
    if accent is not None:
        g2, col = accent
        acc = f'<path d="{path_d(g2)}" fill="{col}" fill-rule="evenodd"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">
<defs>
<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<rect x="7" y="8.6" width="86" height="86" rx="23" fill="#000" opacity=".28"/>
<rect x="7" y="7" width="86" height="86" rx="23" fill="url(#b)"/>
<rect x="7" y="7" width="86" height="86" rx="23" fill="url(#h)"/>
<rect x="7.6" y="7.6" width="84.8" height="84.8" rx="22.4" fill="none" stroke="#fff" stroke-opacity=".13" stroke-width="1.2"/>
<path d="{d}" fill="#000" fill-opacity=".22" fill-rule="evenodd" transform="translate(0 1.4)"/>
<path d="{d}" fill="{ink}" fill-rule="evenodd"/>{acc}
</svg>'''


def symbolic_svg(geom, size=16):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}"><path d="{path_d(geom, 3)}" fill="#bebebe" fill-rule="evenodd"/></svg>'''
