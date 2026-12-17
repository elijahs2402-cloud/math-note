"""직육면체 겨냥도·전개도·상자 그림(SVG).

꼭짓점 이름은 교과서와 같게 정한다.
  위 면:  ㄱ(뒤 왼쪽) ㄴ(앞 왼쪽) ㄷ(앞 오른쪽) ㄹ(뒤 오른쪽)
  아래 면: ㅁ(뒤 왼쪽) ㅂ(앞 왼쪽) ㅅ(앞 오른쪽) ㅇ(뒤 오른쪽)
겨냥도는 오른쪽 위로 비스듬히 그리므로 ㅁ이 보이지 않는 꼭짓점이다.
"""

import math

FONT = "'Noto Sans CJK KR', 'Noto Sans KR', sans-serif"
G = "#1d6b4f"
RED = "#c0392b"
SHADE = "#c9c9c9"

# 3D 좌표(가로 x, 높이 y, 깊이 z; 앞면이 z=0)
NAMES = ["ㄱ", "ㄴ", "ㄷ", "ㄹ", "ㅁ", "ㅂ", "ㅅ", "ㅇ"]


def vert3(w, h, d):
    return {
        "ㄱ": (0, h, d), "ㄴ": (0, h, 0), "ㄷ": (w, h, 0), "ㄹ": (w, h, d),
        "ㅁ": (0, 0, d), "ㅂ": (0, 0, 0), "ㅅ": (w, 0, 0), "ㅇ": (w, 0, d),
    }


FACES = {
    "top": "ㄱㄴㄷㄹ", "front": "ㄴㅂㅅㄷ", "right": "ㄷㅅㅇㄹ",
    "back": "ㄱㅁㅇㄹ", "left": "ㄱㄴㅂㅁ", "bottom": "ㅁㅂㅅㅇ",
}
OPPOSITE = {"top": "bottom", "bottom": "top", "front": "back", "back": "front", "left": "right", "right": "left"}
EDGES = ["ㄱㄴ", "ㄴㄷ", "ㄷㄹ", "ㄹㄱ", "ㅁㅂ", "ㅂㅅ", "ㅅㅇ", "ㅇㅁ", "ㄱㅁ", "ㄴㅂ", "ㄷㅅ", "ㄹㅇ"]
HIDDEN_V = "ㅁ"


def face_set(name):
    return set(FACES[name])


def perpendicular(name):
    """한 면과 수직인 면 4개(평행한 면과 자기 자신을 뺀 나머지)."""
    return [f for f in FACES if f not in (name, OPPOSITE[name])]


class Proj:
    """3D → 2D 비스듬한 투영. s = 1 cm의 픽셀, k = 깊이 줄임 비율."""

    def __init__(self, s=14, k=0.5, ang=35, ox=0, oy=0):
        self.s, self.k = s, k
        self.c, self.n = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        self.ox, self.oy = ox, oy

    def __call__(self, p):
        x, y, z = p
        return (self.ox + (x + z * self.k * self.c) * self.s, self.oy - (y + z * self.k * self.n) * self.s)


def _line(a, b, dash=False, sw=1.4, col="#000"):
    da = ' stroke-dasharray="4,3"' if dash else ""
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" stroke-width="{sw}"{da}/>'


def _text(x, y, t, size=13, anchor="middle", col="#000", weight="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{col}" '
            f'font-weight="{weight}" font-family="{FONT}">{t}</text>')


def _svg(parts, w, h, scale=1.0):
    return (f'<svg viewBox="0 0 {w:.0f} {h:.0f}" width="{w * scale:.0f}" height="{h * scale:.0f}" '
            f'xmlns="http://www.w3.org/2000/svg">' + "".join(parts) + "</svg>")


def cuboid(w, h, d, s=14, k=0.5, labels=False, shade=(), dims=None, hidden=True, scale=1.0,
           label_col=None, extra=None, pad=26):
    """직육면체 겨냥도.
    labels: True면 ㄱ~ㅇ 모두, 문자열이면 그 꼭짓점만.
    shade: 색칠할 면 이름들. dims: {'w': '9 cm', 'h': .., 'd': ..} (그 모서리 옆에 길이).
    label_col: {꼭짓점: 색}. extra(P) -> svg 조각 목록(같은 투영으로 더 그리기).
    """
    P0 = Proj(s, k)
    V = vert3(w, h, d)
    pts = {n: P0(V[n]) for n in V}
    minx = min(p[0] for p in pts.values()); maxx = max(p[0] for p in pts.values())
    miny = min(p[1] for p in pts.values()); maxy = max(p[1] for p in pts.values())
    padl = pad + (14 if dims and dims.get("h_left") else 0)
    P = Proj(s, k, ox=padl - minx, oy=pad - miny)
    pts = {n: P(V[n]) for n in V}
    W = maxx - minx + padl + pad + (22 if dims else 0)
    H = maxy - miny + 2 * pad + (6 if dims else 0)
    out = []
    for f in shade:
        poly = " ".join(f"{pts[n][0]:.1f},{pts[n][1]:.1f}" for n in FACES[f])
        out.append(f'<polygon points="{poly}" fill="{SHADE}" stroke="none"/>')
    for e in EDGES:
        a, b = e[0], e[1]
        hid = HIDDEN_V in e
        if hid and not hidden:
            continue
        out.append(_line(pts[a], pts[b], dash=hid, sw=1.1 if hid else 1.5))
    if extra:
        out.extend(extra(P))
    if labels:
        which = NAMES if labels is True else list(labels)
        cx = sum(p[0] for p in pts.values()) / 8
        cy = sum(p[1] for p in pts.values()) / 8
        for n in which:
            x, y = pts[n]
            if n == HIDDEN_V:
                lx, ly = x + 9, y + 15
            else:
                vx, vy = x - cx, y - cy
                L = math.hypot(vx, vy) or 1
                lx, ly = x + vx / L * 13, y + vy / L * 13 + 5
            col = (label_col or {}).get(n, "#000")
            out.append(_text(lx, ly, n, 13, col=col, weight="bold" if col != "#000" else "normal"))
    if dims:
        if dims.get("w"):
            a, b = pts["ㅂ"], pts["ㅅ"]
            out.append(_text((a[0] + b[0]) / 2, a[1] + 17, dims["w"], 12))
        if dims.get("h"):
            a, b = pts["ㅇ"], pts["ㄹ"]
            out.append(_text(a[0] + 6, (a[1] + b[1]) / 2 + 4, dims["h"], 12, anchor="start"))
        if dims.get("h_left"):
            a, b = pts["ㅂ"], pts["ㄴ"]
            out.append(_text(a[0] - 6, (a[1] + b[1]) / 2 + 4, dims["h_left"], 12, anchor="end"))
        if dims.get("d"):
            a, b = pts["ㅅ"], pts["ㅇ"]
            out.append(_text((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2 + 14, dims["d"], 12, anchor="start"))
    return _svg(out, W, H, scale)


def giftbox(w, h, d, s=9, dims=None, scale=1.0):
    """끈으로 열십자로 묶은 상자(가로 방향 한 바퀴 + 세로 방향 한 바퀴 + 매듭)."""
    def bands(P):
        o = []
        col, sw = "#555", 3
        # 가로 방향 끈(z = d/2): 위, 오른쪽 면이 보임 / 아래, 왼쪽은 숨음
        z = d / 2
        seg_v = [((0, h, z), (w, h, z)), ((w, h, z), (w, 0, z))]
        seg_h = [((w, 0, z), (0, 0, z)), ((0, 0, z), (0, h, z))]
        # 세로 방향 끈(x = w/2): 앞, 위가 보임 / 뒤, 아래는 숨음
        x = w / 2
        seg_v += [((x, 0, 0), (x, h, 0)), ((x, h, 0), (x, h, d))]
        seg_h += [((x, h, d), (x, 0, d)), ((x, 0, d), (x, 0, 0))]
        for a, b in seg_h:
            o.append(_line(P(a), P(b), dash=True, sw=1.6, col="#777"))
        for a, b in seg_v:
            o.append(_line(P(a), P(b), sw=sw, col=col))
        cx, cy = P((w / 2, h, d / 2))
        o.append(f'<path d="M{cx:.1f},{cy:.1f} c-14,-14 -26,-4 -16,4 c6,5 12,0 16,-4 z" fill="none" stroke="{col}" stroke-width="2.2"/>')
        o.append(f'<path d="M{cx:.1f},{cy:.1f} c14,-14 26,-4 16,4 c-6,5 -12,0 -16,-4 z" fill="none" stroke="{col}" stroke-width="2.2"/>')
        o.append(f'<path d="M{cx:.1f},{cy:.1f} l-8,14 M{cx:.1f},{cy:.1f} l9,13" stroke="{col}" stroke-width="2.2" fill="none"/>')
        return o
    return cuboid(w, h, d, s=s, dims=dims, extra=bands, scale=scale, pad=30)


# ---------------- 전개도 ----------------
class Net:
    """전개도. 면은 (x, y, w, h) 직사각형(단위 cm, y는 아래로).
    corners: 면마다 꼭짓점 이름 (왼위, 오른위, 오른아래, 왼아래) — check()로 접었을 때 맞는지 확인한다.
    """

    def __init__(self, rects, corners=None, s=12):
        self.rects, self.corners, self.s = rects, corners, s

    def segments(self):
        segs = {}
        for (x, y, w, h) in self.rects:
            for a, b in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)),
                         ((x, y + h), (x + w, y + h)), ((x, y), (x, y + h))):
                key = (min(a, b), max(a, b))
                segs[key] = segs.get(key, 0) + 1
        return segs

    def folds(self):
        return sum(1 for v in self.segments().values() if v == 2)

    def point_labels(self):
        """전개도 위 점 좌표 → 꼭짓점 이름."""
        lab = {}
        for (x, y, w, h), c in zip(self.rects, self.corners):
            for p, n in zip(((x, y), (x + w, y), (x + w, y + h), (x, y + h)), c):
                assert lab.get(p, n) == n, (p, lab.get(p), n)
                lab[p] = n
        return lab

    def check(self, w, h, d):
        """면마다 네 꼭짓점이 직육면체의 한 면이고, 변의 길이가 모서리 길이와 같은지, 여섯 면이 모두 다른지."""
        V = vert3(w, h, d)
        seen = set()
        for (x, y, rw, rh), c in zip(self.rects, self.corners):
            fs = frozenset(c)
            assert fs in {frozenset(v) for v in FACES.values()}, c
            seen.add(fs)
            for (a, b), L in (((c[0], c[1]), rw), ((c[1], c[2]), rh), ((c[3], c[2]), rw), ((c[0], c[3]), rh)):
                assert math.dist(V[a], V[b]) == L, (c, a, b, L)
        assert len(seen) == 6 and len(self.rects) == 6
        assert self.folds() == 5
        self.point_labels()
        return True

    def svg(self, show=(), boxes=(), dims=(), shade=(), scale=1.0, pad=26, grid=False, label_size=13,
            face_text=(), notes=()):
        """face_text: (면 번호, 글자) 면 가운데 글자. notes: (x, y, 글자, dx, dy, 색) 아무 곳에 글자."""
        if dims:
            pad += 16
        """show: 이름을 쓸 점 좌표들, boxes: 빈칸(□)을 둘 점 좌표들.
        dims: (x1, y1, x2, y2, 글자, 바깥쪽 방향(+1/-1)) 점선 호.
        """
        s = self.s
        xs = [x for r in self.rects for x in (r[0], r[0] + r[2])]
        ys = [y for r in self.rects for y in (r[1], r[1] + r[3])]
        mx, my = min(xs), min(ys)
        W = (max(xs) - mx) * s + 2 * pad
        H = (max(ys) - my) * s + 2 * pad
        X = lambda x: pad + (x - mx) * s
        Y = lambda y: pad + (y - my) * s
        out = []
        if grid:
            for gx in range(int(mx) - 1, int(max(xs)) + 2):
                out.append(_line((X(gx), Y(my - 1)), (X(gx), Y(max(ys) + 1)), sw=0.5, col="#ccc"))
            for gy in range(int(my) - 1, int(max(ys)) + 2):
                out.append(_line((X(mx - 1), Y(gy)), (X(max(xs) + 1), Y(gy)), sw=0.5, col="#ccc"))
        for i in shade:
            x, y, w, h = self.rects[i]
            out.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w * s:.1f}" height="{h * s:.1f}" fill="{SHADE}"/>')
        for (a, b), cnt in self.segments().items():
            out.append(_line((X(a[0]), Y(a[1])), (X(b[0]), Y(b[1])), dash=cnt == 2, sw=1.1 if cnt == 2 else 1.6))
        cx = (min(xs) + max(xs)) / 2
        cy = (min(ys) + max(ys)) / 2
        lab = self.point_labels() if self.corners else {}

        def outward(p):
            # 점이 닿은 면들의 바깥쪽으로 글자를 민다
            dx = dy = 0
            for (x, y, w, h) in self.rects:
                if x <= p[0] <= x + w and y <= p[1] <= y + h:
                    dx += p[0] - (x + w / 2)
                    dy += p[1] - (y + h / 2)
            if dx == 0 and dy == 0:
                dx, dy = p[0] - cx, p[1] - cy
            L = math.hypot(dx, dy) or 1
            return dx / L, dy / L

        for p in show:
            ux, uy = outward(p)
            out.append(_text(X(p[0]) + ux * 11, Y(p[1]) + uy * 11 + 5, lab[p], label_size))
        for p in boxes:
            ux, uy = outward(p)
            bx, by = X(p[0]) + ux * 15, Y(p[1]) + uy * 15
            out.append(f'<rect x="{bx - 9:.1f}" y="{by - 9:.1f}" width="18" height="18" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        for i, t in face_text:
            x, y, w, h = self.rects[i]
            out.append(_text(X(x + w / 2), Y(y + h / 2) + 4, t, 11, col="#555"))
        for (x, y, t, dx, dy, col) in notes:
            out.append(_text(X(x) + dx, Y(y) + dy, t, 11.5, col=col))
        for (x1, y1, x2, y2, t, side) in dims:
            a = (X(x1), Y(y1)); b = (X(x2), Y(y2))
            mxp, myp = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            vx, vy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(vx, vy)
            nx, ny = -vy / L * side, vx / L * side
            bulge = min(22, 6 + L * 0.12)
            c = (mxp + nx * bulge * 2, myp + ny * bulge * 2)
            out.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" '
                       f'stroke="#555" stroke-width="1" stroke-dasharray="2,2"/>')
            tx, ty = mxp + nx * (bulge + 12), myp + ny * (bulge + 12) + 5
            out.append(_text(tx, ty, t, 12.5))
        return _svg(out, W, H, scale)


def circled(t):
    return {"ㄱ": "㉠", "ㄴ": "㉡", "ㄷ": "㉢"}.get(t, t)


def cube_net_pattern(cells, s=26, marks=None, scale=1.0):
    """정육면체 전개도(칸 좌표 목록)."""
    rects = [(c, r, 1, 1) for c, r in cells]
    n = Net(rects, None, s)
    return n.svg(scale=scale)


# ---------------- 이 세트에서 쓰는 전개도 ----------------
def net13(w=6, h=5, d=2, s=13):
    """시험 13번 모양: 왼쪽 면-앞면-오른쪽 면-뒷면 띠, 앞면 위에 윗면, 오른쪽 면 아래에 밑면."""
    D, W, H = d, w, h
    rects = [(0, D, D, H), (D, D, W, H), (D, 0, W, D), (D + W, D, D, H), (2 * D + W, D, W, H), (D + W, D + H, D, W)]
    corners = ["ㄱㄴㅂㅁ", "ㄴㄷㅅㅂ", "ㄱㄹㄷㄴ", "ㄷㄹㅇㅅ", "ㄹㄱㅁㅇ", "ㅅㅇㅁㅂ"]
    return Net(rects, corners, s)


def net16(w=5, d=7, h=8, s=8):
    """시험 16번 모양: 앞면-오른쪽 면-뒷면-왼쪽 면 띠, 왼쪽 면 위에 윗면, 앞면 아래에 밑면(색칠)."""
    rects = [(0, w, w, h), (w, w, d, h), (w + d, w, w, h), (2 * w + d, w, d, h),
             (2 * w + d, 0, d, w), (0, w + h, w, d)]
    corners = ["ㄴㄷㅅㅂ", "ㄷㄹㅇㅅ", "ㄹㄱㅁㅇ", "ㄱㄴㅂㅁ", "ㄹㄷㄴㄱ", "ㅂㅅㅇㅁ"]
    return Net(rects, corners, s)


def netB(w=5, h=3, d=2, s=13):
    """십자 모양: 왼쪽 면-앞면-오른쪽 면-뒷면 띠, 앞면 위에 윗면, 앞면 아래에 밑면."""
    rects = [(d, 0, w, d), (0, d, d, h), (d, d, w, h), (d + w, d, d, h), (2 * d + w, d, w, h), (d, d + h, w, d)]
    corners = ["ㄱㄹㄷㄴ", "ㄱㄴㅂㅁ", "ㄴㄷㅅㅂ", "ㄷㄹㅇㅅ", "ㄹㄱㅁㅇ", "ㅂㅅㅇㅁ"]
    return Net(rects, corners, s)


def netC(w=4, h=3, d=2, s=13):
    """앞면-오른쪽 면-뒷면-왼쪽 면 띠, 오른쪽 면 위에 윗면(세로로 김), 뒷면 아래에 밑면."""
    rects = [(0, w, w, h), (w, w, d, h), (w + d, w, w, h), (2 * w + d, w, d, h), (w, 0, d, w), (w + d, w + h, w, d)]
    corners = ["ㄴㄷㅅㅂ", "ㄷㄹㅇㅅ", "ㄹㄱㅁㅇ", "ㄱㄴㅂㅁ", "ㄴㄱㄹㄷ", "ㅇㅁㅂㅅ"]
    return Net(rects, corners, s)


def cube_cross(a=3, s=12):
    rects = [(a, 0, a, a), (0, a, a, a), (a, a, a, a), (2 * a, a, a, a), (3 * a, a, a, a), (a, 2 * a, a, a)]
    corners = ["ㄱㄹㄷㄴ", "ㄱㄴㅂㅁ", "ㄴㄷㅅㅂ", "ㄷㄹㅇㅅ", "ㄹㄱㅁㅇ", "ㅂㅅㅇㅁ"]
    return Net(rects, corners, s)
