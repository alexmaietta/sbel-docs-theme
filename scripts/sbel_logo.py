import math
import subprocess
import sys
import tempfile
from pathlib import Path

RED = "#bf2026"
INK = "#121212"

BAR_W = 1.0
BAR_L = 2.83
ANGLES = [50.0, 50.0, 32.5, 15.0]


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def bar_corners(p, theta):
    t = math.radians(theta)
    u = (math.sin(t), math.cos(t))
    v = (-math.cos(t), math.sin(t))
    br = (p, 0.0)
    bl = (p + BAR_W * v[0], BAR_W * v[1])
    tl = (bl[0] + BAR_L * u[0], bl[1] + BAR_L * u[1])
    tr = (p + BAR_L * u[0], BAR_L * u[1])
    return [br, tr, tl, bl]


def solve_bars():
    pivots = [0.0] * 4
    for i in range(2, -1, -1):
        tn = math.radians(ANGLES[i + 1])
        ti = math.radians(ANGLES[i])
        height = BAR_L * math.cos(ti)
        s = (height - BAR_W * math.sin(tn)) / math.cos(tn)
        x = pivots[i + 1] - BAR_W * math.cos(tn) + s * math.sin(tn)
        pivots[i] = x - BAR_L * math.sin(ti)
    return [bar_corners(p, a) for p, a in zip(pivots, ANGLES)]


def mark_polys(height):
    bars = solve_bars()
    xs = [x for b in bars for x, _ in b]
    ys = [y for b in bars for _, y in b]
    x0, y1 = min(xs), max(ys)
    k = height / (y1 - min(ys))
    polys = [[((x - x0) * k, (y1 - y) * k) for x, y in b] for b in bars]
    return polys, (max(xs) - x0) * k


def rounded(points, radii):
    n = len(points)
    area = sum(points[i][0] * points[(i + 1) % n][1] - points[(i + 1) % n][0] * points[i][1] for i in range(n))
    out = []
    for i in range(n):
        p0, p1, p2 = points[i - 1], points[i], points[(i + 1) % n]
        r = radii[i] if isinstance(radii, list) else radii
        d1 = (p0[0] - p1[0], p0[1] - p1[1])
        d2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*d1), math.hypot(*d2)
        a = (d1[0] * d2[0] + d1[1] * d2[1]) / (l1 * l2)
        half = math.acos(max(-1.0, min(1.0, a))) / 2
        cut = min(r / math.tan(half), l1 / 2, l2 / 2) if r > 0 else 0
        rr = cut * math.tan(half)
        a_pt = (p1[0] + d1[0] / l1 * cut, p1[1] + d1[1] / l1 * cut)
        b_pt = (p1[0] + d2[0] / l2 * cut, p1[1] + d2[1] / l2 * cut)
        cross = d1[0] * d2[1] - d1[1] * d2[0]
        sweep = 1 if cross < 0 else 0
        out.append((a_pt, b_pt, rr, sweep))
    d = f"M{fmt(out[0][0][0])} {fmt(out[0][0][1])}"
    for i, (a_pt, b_pt, rr, sweep) in enumerate(out):
        if i:
            d += f"L{fmt(a_pt[0])} {fmt(a_pt[1])}"
        if rr > 0:
            d += f"A{fmt(rr)} {fmt(rr)} 0 0 {sweep} {fmt(b_pt[0])} {fmt(b_pt[1])}"
    return d + "Z"


def shift(points, dx):
    return [(x + dx, y) for x, y in points]


RO, RT, RI = 5, 2.5, 1.5

T = 21
V = 22
M0 = (100 - T) / 2
M1 = M0 + T
B0 = 100 - T

LETTERS = {
    "S": (75, [
        ([(0, 0), (75, 0), (75, T), (V, T), (V, M0), (75, M0), (75, 100), (0, 100), (0, B0), (75 - V, B0), (75 - V, M1), (0, M1)],
         [RO, RO, RT, RI, RI, RO, RO, RO, RT, RI, RI, RO]),
    ]),
    "B": (77, [
        ([(0, 0), (74, 0), (74, 49), (77, 52), (77, 100), (0, 100)], [RO, RO, RI, RI, RO, RO]),
        ([(V, T), (74 - V, T), (74 - V, M0), (V, M0)], RI),
        ([(V, M1), (77 - V, M1), (77 - V, B0), (V, B0)], RI),
    ]),
    "E": (70, [
        ([(0, 0), (70, 0), (70, T), (V, T), (V, M0), (60, M0), (60, M1), (V, M1), (V, B0), (70, B0), (70, 100), (0, 100)],
         [RO, RO, RT, RI, RI, RT, RT, RI, RI, RT, RO, RO]),
    ]),
    "L": (63, [
        ([(0, 0), (V, 0), (V, B0), (63, B0), (63, 100), (0, 100)], [RO, RO, RI, RT, RO, RO]),
    ]),
}
TRACK = 11


def wordmark(x0, y0, scale):
    paths = []
    x = 0.0
    for ch in "SBEL":
        width, shapes = LETTERS[ch]
        d = ""
        for pts, radii in shapes:
            pts = [(x0 + (px + x) * scale, y0 + py * scale) for px, py in pts]
            radii = [r * scale for r in radii] if isinstance(radii, list) else radii * scale
            d += rounded(pts, radii)
        paths.append(d)
        x += width + TRACK
    return paths, (x - TRACK) * scale


def mark_paths(x0, y0, height):
    polys, width = mark_polys(height)
    r = height * 0.025
    return [rounded([(x + x0, y + y0) for x, y in p], r) for p in polys], width


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{body}</svg>\n")


def group(paths, fill, rule=""):
    rule = f' fill-rule="{rule}"' if rule else ""
    return f'<path fill="{fill}"{rule} d="{"".join(paths)}"/>'


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    mh = 100.0
    marks, mw = mark_paths(0, 0, mh)
    (out / "mark.svg").write_text(svg(mw, mh, group(marks, RED), "SBEL"))

    cap = 96.0
    gap = 40.0
    words, ww = wordmark(mw + gap, (mh - cap) / 2, cap / 100)
    total = mw + gap + ww
    for name, ink in (("logo.svg", INK), ("logo-white.svg", "#ffffff")):
        body = group(marks, RED) + group(words, ink, "evenodd")
        (out / name).write_text(svg(total, mh, body, "SBEL, Simulation Based Engineering Lab"))

    inline_marks, imw = mark_paths(0, 0, mh)
    inline_words, iww = wordmark(imw + gap, (mh - cap) / 2, cap / 100)
    inline = (f'<svg class="sbel-logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(imw + gap + iww)} {fmt(mh)}" aria-hidden="true" focusable="false">'
              f'<path class="sbel-logo__mark" d="{"".join(inline_marks)}"/>'
              f'<path class="sbel-logo__word" fill-rule="evenodd" d="{"".join(inline_words)}"/></svg>\n')
    (out / "sbel-logo.html").write_text(inline)

    size = 512.0
    pad = 0.1 * size
    tile_marks_h = (size - 2 * pad) * mh / mw
    tm, tw = mark_paths(pad, (size - tile_marks_h) / 2, tile_marks_h)
    tile = f'<rect width="{fmt(size)}" height="{fmt(size)}" rx="{fmt(size * 0.22)}" fill="{RED}"/>'
    (out / "icon.svg").write_text(svg(size, size, tile + group(tm, "#ffffff"), "SBEL"))
    square = '<rect width="{0}" height="{0}" fill="{1}"/>'.format(fmt(size), RED)
    export(out, svg(size, size, square + group(tm, "#ffffff"), "SBEL"))


def png(source, target, width):
    subprocess.run(["inkscape", str(source), "--export-type=png", f"--export-filename={target}", f"--export-width={width}"],
                   check=True, capture_output=True)


def export(out, square_svg):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        square = tmp / "square.svg"
        square.write_text(square_svg)
        png(out / "icon.svg", out / "favicon-32.png", 32)
        png(square, out / "apple-touch-icon.png", 180)
        sizes = []
        for width in (16, 32, 48):
            target = tmp / f"icon-{width}.png"
            png(out / "icon.svg", target, width)
            sizes.append(str(target))
        subprocess.run(["magick", *sizes, str(out / "favicon.ico")], check=True)


if __name__ == "__main__":
    main(sys.argv[1])
