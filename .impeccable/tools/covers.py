"""Generate schematic project covers (illustrations, not data) for harshit.quest.

Usage (from the site root): python3 -I .impeccable/tools/covers.py assets/covers
"""
import math
import random
import sys
from pathlib import Path

BG = "#1C1C1A"
GRID = "#2A2A28"
LINE = "#4D4639"
MUTED = "#998F80"
INK = "#D0C5B4"
GOLD = "#F2CE85"
SALMON = "#FFB4AB"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def poly(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f"<title>{title}</title>"
        f'<rect width="{w}" height="{h}" fill="{BG}"/>{body}</svg>\n'
    )


def sera():
    rng = random.Random(7)
    w, h = 800, 600
    regimes = [("h", 46), ("l", 72), ("h", 28), ("s", 64), ("h", 36), ("l", 74)]
    n = sum(k for _, k in regimes)
    drift = {"h": 0.0, "l": 0.42, "s": -0.46}
    states, price, p = [], [], 0.0
    for r, k in regimes:
        for _ in range(k):
            p += drift[r] + rng.gauss(0, 1.25)
            states.append(r)
            price.append(p)
    # local-level Kalman filter: the "smoothed price" line
    est, var, q, rr, smooth = price[0], 1.0, 0.08, 2.5, []
    for z in price:
        var += q
        k = var / (var + rr)
        est += k * (z - est)
        var *= 1 - k
        smooth.append(est)
    lo, hi = min(price), max(price)
    x0, x1, y0, y1 = 48, 752, 96, 456
    X = lambda i: x0 + (x1 - x0) * i / (n - 1)
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    out = []
    for gy in (96, 186, 276, 366, 456):
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{gy}" y2="{gy}" stroke="{GRID}" stroke-width="1"/>')
    i = 0
    for r, k in regimes:
        if r != "h":
            color, op = (GOLD, 0.1) if r == "l" else (SALMON, 0.08)
            out.append(f'<rect x="{f(X(i))}" y="72" width="{f(X(i + k - 1) - X(i))}" height="408" fill="{color}" opacity="{op}"/>')
        i += k
    out.append(f'<polyline points="{poly((X(j), Y(v)) for j, v in enumerate(price))}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{poly((X(j), Y(v)) for j, v in enumerate(smooth))}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
    # regime strip: one cell per step, as a decision tape
    i = 0
    for r, k in regimes:
        color = {"h": LINE, "l": GOLD, "s": SALMON}[r]
        out.append(f'<rect x="{f(X(i))}" y="508" width="{f(X(i + k - 1) - X(i) - 4)}" height="12" rx="2" fill="{color}"/>')
        i += k
    return svg(w, h, "".join(out), "Sera: schematic of a price series, its smoothed trend and Hold/Long/Short regimes (illustration)")


def ceres():
    rng = random.Random(11)
    w, h = 600, 800
    n = 240
    bursts = [(34, 70, 2.5, 12), (92, 34, 2, 9), (146, 150, 3, 18), (206, 26, 2, 8)]

    def model(t):
        v = 30 + 4 * math.sin(t / 37)
        for t0, a, rise, decay in bursts:
            d = t - t0
            v += a * (math.exp(-d * d / (2 * rise * rise)) if d < 0 else math.exp(-d / decay))
        return v

    counts = [model(t) + rng.gauss(0, 0.9 * math.sqrt(model(t))) for t in range(n)]
    win = 41
    base = []
    for t in range(n):
        seg = sorted(counts[max(0, t - win // 2): t + win // 2 + 1])
        base.append(seg[int(0.2 * (len(seg) - 1))])
    resid = sorted(abs(c - b) for c, b in zip(counts, base))
    mad = resid[len(resid) // 2]
    hot = [c > b + 6 * mad for c, b in zip(counts, base)]
    for i in range(1, n - 4):  # close gaps of a few bins inside one burst
        if hot[i - 1] and not hot[i] and any(hot[i + 1:i + 5]):
            hot[i] = True
    x0, x1 = 48, 552
    X = lambda t: x0 + (x1 - x0) * t / (n - 1)
    top, bot = 80, 392
    cmax = max(counts) * 1.04
    Y = lambda v: bot - (bot - top) * v / cmax
    out = [f'<line x1="{x0}" x2="{x1}" y1="{bot}" y2="{bot}" stroke="{LINE}" stroke-width="1"/>']
    t = 0
    while t < n:
        if hot[t]:
            s = t
            while t < n and hot[t]:
                t += 1
            out.append(f'<rect x="{f(X(s) - 3)}" y="{top - 16}" width="{f(X(t - 1) - X(s) + 6)}" height="{bot - top + 16}" fill="{GOLD}" opacity="0.12"/>')
            out.append(f'<rect x="{f(X(s) - 3)}" y="{top - 16}" width="{f(X(t - 1) - X(s) + 6)}" height="3" fill="{GOLD}"/>')
        t += 1
    out.append(f'<polyline points="{poly((X(i), Y(b)) for i, b in enumerate(base))}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5 5"/>')
    out.append(f'<polyline points="{poly((X(i), Y(c)) for i, c in enumerate(counts))}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>')
    # zoom panel on the largest burst, with its Gaussian-rise / exponential-decay fit
    z0, z1 = 134, 196
    ztop, zbot = 488, 736
    zmax = max(counts[z0:z1]) * 1.06
    ZX = lambda t: x0 + (x1 - x0) * (t - z0) / (z1 - z0)
    ZY = lambda v: zbot - (zbot - ztop) * v / zmax
    out.append(f'<path d="M{f(X(z0))} {bot} L{x0} {ztop - 24} M{f(X(z1))} {bot} L{x1} {ztop - 24}" stroke="{LINE}" stroke-width="1" stroke-dasharray="3 4" fill="none"/>')
    out.append(f'<rect x="{x0}" y="{ztop - 24}" width="{x1 - x0}" height="{zbot - ztop + 40}" rx="6" fill="none" stroke="{LINE}" stroke-width="1"/>')
    for t in range(z0, z1):
        out.append(f'<circle cx="{f(ZX(t))}" cy="{f(ZY(counts[t]))}" r="2.6" fill="{INK}"/>')
    fit = [(ZX(z0 + k / 4), ZY(model(z0 + k / 4))) for k in range((z1 - z0) * 4)]
    out.append(f'<polyline points="{poly(fit)}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
    return svg(w, h, "".join(out), "CeresAstro: schematic X-ray light curve with a rolling baseline, flagged burst windows and a pulse fit (illustration)")


def ecocell():
    rng = random.Random(3)
    w, h = 800, 600
    out = []
    hx0, hx1, hy0, hy1 = 40, 760, 176, 384
    cy = (hy0 + hy1) / 2
    out.append(f'<rect x="{hx0}" y="{hy0}" width="{hx1 - hx0}" height="{hy1 - hy0}" rx="10" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    mods = [("pre", 52), ("sep", 74), ("str", 60), ("esp", 150), ("carb", 76), ("fine", 60), ("fan", 112)]
    gap = (hx1 - hx0 - 24 - sum(m[1] for m in mods)) / (len(mods) - 1)
    x = hx0 + 12
    spans = {}
    for name, mw in mods:
        spans[name] = (x, x + mw)
        x += mw + gap
    t, b = hy0 + 18, hy1 - 18
    # particles thin out after the ESP cassette
    esp_x = spans["esp"][0]
    for _ in range(170):
        px = rng.uniform(hx0 - 26, hx1 - 10)
        if px > esp_x + 150 and rng.random() < 0.85:
            continue
        py = rng.uniform(t + 6, b - 6)
        out.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(rng.uniform(1, 2.2))}" fill="{MUTED}" opacity="0.55"/>')
    a, z = spans["pre"]
    for k in range(8):
        yy = t + 22 + (b - t - 22) * k / 7
        out.append(f'<line x1="{f(a)}" x2="{f(z)}" y1="{f(yy)}" y2="{f(yy - 22)}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    a, z = spans["sep"]
    for k in range(6):
        yy = t + 14 + (b - t - 28) * k / 5
        out.append(f'<path d="M{f(a + 8)} {f(yy)} q{f((z - a) / 2 - 8)} -16 {f(z - a - 16)} 0" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    a, z = spans["str"]
    for k in range(1, 6):
        xx = a + (z - a) * k / 6
        out.append(f'<line x1="{f(xx)}" x2="{f(xx)}" y1="{t}" y2="{b}" stroke="{INK}" stroke-width="1.2"/>')
    for k in range(1, 8):
        yy = t + (b - t) * k / 8
        out.append(f'<line x1="{f(a)}" x2="{f(z)}" y1="{f(yy)}" y2="{f(yy)}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    # ESP cassette, drawn slid half out of the housing: the serviceable part
    a, z = spans["esp"]
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.6"/>')
    dy = 118
    out.append(f'<rect x="{f(a)}" y="{t + dy}" width="{f(z - a)}" height="{b - t}" rx="4" fill="{BG}" stroke="{GOLD}" stroke-width="2.5"/>')
    for k in range(1, 8):
        xx = a + (z - a) * k / 8
        if k % 2:
            out.append(f'<line x1="{f(xx)}" x2="{f(xx)}" y1="{t + dy + 14}" y2="{b + dy - 14}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>')
        else:
            out.append(f'<line x1="{f(xx)}" x2="{f(xx)}" y1="{t + dy + 22}" y2="{b + dy - 22}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="2 5"/>')
    mid = (a + z) / 2
    out.append(f'<rect x="{f(mid - 26)}" y="{b + dy - 2}" width="52" height="14" rx="7" fill="none" stroke="{GOLD}" stroke-width="2.5"/>')
    a, z = spans["carb"]
    for k in range(70):
        out.append(f'<circle cx="{f(rng.uniform(a + 6, z - 6))}" cy="{f(rng.uniform(t + 6, b - 6))}" r="{f(rng.uniform(1.6, 3.2))}" fill="{INK}" opacity="0.8"/>')
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    a, z = spans["fine"]
    pts, k = [], 0
    for yy in range(int(t), int(b) + 1, 10):
        pts.append((a + 8 if k % 2 else z - 8, yy))
        k += 1
    out.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>')
    out.append(f'<rect x="{f(a)}" y="{t}" width="{f(z - a)}" height="{b - t}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    a, z = spans["fan"]
    fx, r = (a + z) / 2, (z - a) / 2 - 4
    out.append(f'<circle cx="{f(fx)}" cy="{f(cy)}" r="{f(r)}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for k in range(7):
        ang = 2 * math.pi * k / 7
        ex, ey = fx + r * 0.82 * math.cos(ang), cy + r * 0.82 * math.sin(ang)
        cx2, cy2 = fx + r * 0.7 * math.cos(ang + 0.7), cy + r * 0.7 * math.sin(ang + 0.7)
        out.append(f'<path d="M{f(fx)} {f(cy)} Q{f(cx2)} {f(cy2)} {f(ex)} {f(ey)}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')
    out.append(f'<circle cx="{f(fx)}" cy="{f(cy)}" r="7" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    # flow chevrons above the housing, and PM sensors at inlet and outlet
    for k in range(9):
        xx = hx0 + 30 + (hx1 - hx0 - 60) * k / 8
        out.append(f'<path d="M{f(xx - 5)} 132 l8 8 l-8 8" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    for sx, color in ((hx0 + 12, MUTED), (hx1 - 12, GOLD)):
        out.append(f'<circle cx="{sx}" cy="{hy0}" r="6" fill="{BG}" stroke="{color}" stroke-width="2"/>')
        out.append(f'<circle cx="{sx}" cy="{hy0}" r="13" fill="none" stroke="{color}" stroke-width="1" opacity="0.5"/>')
    return svg(w, h, "".join(out), "EcoCell: schematic of the airflow chain with the ESP cassette slid out for servicing (illustration)")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in (("sera", sera), ("ceresastro", ceres), ("ecocell", ecocell)):
        data = fn()
        assert data.count("<svg") == 1 and "NaN" not in data, name
        (out / f"{name}.svg").write_text(data)
        print(name, len(data))
