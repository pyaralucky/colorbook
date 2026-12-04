"""Bitmap line art -> clean vector paths (pure black fill), no external tracer.

Used for books whose line art is drawn as a bitmap (e.g. AI-assisted
illustrations): the bitmap is thresholded to pure black/white, the ink
outlines are traced on the pixel grid, de-staircased, simplified and
emitted as smooth quadratic curves. The result is resolution-independent
vector art that passes the same pure black-and-white QC as hand-coded art.

    python3 linetrace.py in.png out.svgfrag      # writes an SVG <path> fragment
"""
import sys
import numpy as np
from PIL import Image

THRESH = 140        # grey level below which a pixel counts as ink
MIN_AREA = 40       # drop specks / pinholes smaller than this (px^2)
EPS = 0.9           # Douglas-Peucker tolerance (px)


def load_binary(path, thresh=THRESH, crop=True):
    im = Image.open(path).convert("L")
    a = np.asarray(im) < thresh
    if crop:
        ys, xs = np.nonzero(a)
        if len(xs):
            m = 4
            y0, y1 = max(ys.min() - m, 0), min(ys.max() + m + 1, a.shape[0])
            x0, x1 = max(xs.min() - m, 0), min(xs.max() + m + 1, a.shape[1])
            a = a[y0:y1, x0:x1]
    return a


def trace_loops(a):
    """Closed boundary loops on the pixel-corner lattice (ink kept on the right)."""
    p = np.pad(a, 1)
    ink = p[1:-1, 1:-1]
    H, W = ink.shape
    out = {}

    def add(mask, dx0, dy0, dx1, dy1):
        ys, xs = np.nonzero(mask)
        for x, y in zip(xs.tolist(), ys.tolist()):
            out.setdefault((x + dx0, y + dy0), []).append((x + dx1, y + dy1))

    add(ink & ~p[:-2, 1:-1], 0, 0, 1, 0)      # top     (x,y)->(x+1,y)
    add(ink & ~p[1:-1, 2:], 1, 0, 1, 1)       # right   (x+1,y)->(x+1,y+1)
    add(ink & ~p[2:, 1:-1], 1, 1, 0, 1)       # bottom  (x+1,y+1)->(x,y+1)
    add(ink & ~p[1:-1, :-2], 0, 1, 0, 0)      # left    (x,y+1)->(x,y)

    loops = []
    while out:
        start = next(iter(out))
        loop = [start]
        cur = start
        prev_dir = None
        while True:
            nxt_list = out.get(cur)
            if not nxt_list:
                break
            if len(nxt_list) > 1 and prev_dir is not None:
                # saddle: take the right-hand turn so diagonal pixels stay separate
                rx, ry = -prev_dir[1], prev_dir[0]
                pick = 0
                for i, n in enumerate(nxt_list):
                    if (n[0] - cur[0], n[1] - cur[1]) == (rx, ry):
                        pick = i
                nxt = nxt_list.pop(pick)
            else:
                nxt = nxt_list.pop()
            if not nxt_list:
                del out[cur]
            prev_dir = (nxt[0] - cur[0], nxt[1] - cur[1])
            cur = nxt
            if cur == start:
                break
            loop.append(cur)
        if len(loop) >= 4:
            loops.append(np.array(loop, dtype=float))
    return loops


def area(pts):
    x, y = pts[:, 0], pts[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def dp(pts, eps):
    """Douglas-Peucker on an open polyline (iterative)."""
    n = len(pts)
    if n < 3:
        return pts
    keep = np.zeros(n, bool)
    keep[0] = keep[-1] = True
    stack = [(0, n - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        a, b = pts[i], pts[j]
        seg = pts[i + 1:j] - a
        d = b - a
        L = np.hypot(*d)
        if L == 0:
            dist = np.hypot(seg[:, 0], seg[:, 1])
        else:
            dist = np.abs(seg[:, 0] * d[1] - seg[:, 1] * d[0]) / L
        k = int(np.argmax(dist))
        if dist[k] > eps:
            m = i + 1 + k
            keep[m] = True
            stack.append((i, m))
            stack.append((m, j))
    return pts[keep]


def smooth_loop(pts, eps=EPS):
    # edge midpoints remove the pixel staircase
    mid = (pts + np.roll(pts, -1, axis=0)) / 2
    # light 3-tap smoothing
    mid = (np.roll(mid, 1, axis=0) + 2 * mid + np.roll(mid, -1, axis=0)) / 4
    # split the closed loop at its first point and its farthest point for DP
    far = int(np.argmax(np.hypot(*(mid - mid[0]).T)))
    a = dp(mid[:far + 1], eps)
    b = dp(np.vstack([mid[far:], mid[:1]]), eps)
    return np.vstack([a[:-1], b[:-1]])


def loop_path(pts, s, ox, oy):
    """Closed quadratic B-spline through the simplified points."""
    pts = pts * s + (ox, oy)
    n = len(pts)
    if n < 3:
        return ""
    m = (pts + np.roll(pts, -1, axis=0)) / 2
    d = [f"M{m[-1][0]:.1f},{m[-1][1]:.1f}"]
    for i in range(n):
        c, e = pts[i], m[i]
        d.append(f"Q{c[0]:.1f},{c[1]:.1f} {e[0]:.1f},{e[1]:.1f}")
    return "".join(d) + "Z"


def trace(path, box_w=1000, box_h=1150, thresh=THRESH, min_area=MIN_AREA, eps=EPS):
    a = load_binary(path, thresh)
    h, w = a.shape
    s = min(box_w / w, box_h / h)
    ox, oy = (box_w - w * s) / 2, (box_h - h * s) / 2
    parts = []
    for lp in trace_loops(a):
        if abs(area(lp)) < min_area:
            continue
        sm = smooth_loop(lp, eps)
        parts.append(loop_path(sm, s, ox, oy))
    return f'<path fill="#000" fill-rule="evenodd" d="{"".join(parts)}"/>'


if __name__ == "__main__":
    frag = trace(sys.argv[1])
    open(sys.argv[2], "w").write(frag)
    print(len(frag) // 1024, "KB")
