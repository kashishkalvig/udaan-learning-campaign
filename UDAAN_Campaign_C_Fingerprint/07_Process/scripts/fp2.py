"""Fingerprint model v2: realistic fingertip ridges, escaping ridges become paths. Overrides fp.fingerprint."""
import math, random
import fp
from fp import P, cubic, tail, glyph, ridge_pt
from geo import smooth, path, group

def polylines(cx, cy, R0, n, seed):
    """Return list of ridges: dict(idx, pts[list of (x,y)], kind). Index grows outward."""
    rnd = random.Random(seed); gap = R0/n; out = []
    kw = int(n*0.74)                       # whorl ridges
    bottom = cy + R0*0.98                  # crease line
    for k in range(1, n+1):
        r = gap*(k+0.6)
        if k <= 3:
            a0, a1 = math.radians(-20+7*k), math.radians(200-7*k)
            pts = [ridge_pt(cx, cy, r, a0+(a1-a0)*i/40, k, R0) for i in range(41)]
        elif k <= kw:
            m = 110; pts = [ridge_pt(cx, cy, r, math.radians(-90)+2*math.pi*i/m, k, R0) for i in range(m+1)]
        else:
            # inverted U: left bottom -> over the top -> right bottom
            top = [ridge_pt(cx, cy, r, math.radians(200-220*i/70), k, R0) for i in range(71)]
            L0, R1 = top[0], top[-1]
            def side(p, sgn):
                q = []; steps = 14
                for j in range(1, steps+1):
                    t = j/steps; y = p[1]+(bottom-p[1])*t
                    x = p[0]+sgn*(r*0.035)*math.sin(t*math.pi*0.9)+sgn*r*0.02*t
                    q.append((x, y))
                return q
            pts = side(L0, -1)[::-1]+top+side(R1, 1)
            # rounded base: outer ridges stop higher, like the curve of a fingertip
            rw = R0*0.95
            pts = [p for p in pts if p[1] <= bottom - R0*0.30*min(1, abs(p[0]-cx)/rw)**3]
        out.append(dict(idx=k, pts=pts, r=r))
    # arches below the whorl
    inner = out[kw]['pts']
    yb0 = cy + gap*(kw+0.6)*0.92
    j = 0; y = yb0 + gap
    while y < bottom - gap*0.4:
        xs = [p[0] for p in inner if abs(p[1]-y) < gap*0.8]
        if len(xs) >= 2:
            xl, xr = min(xs)+gap*0.6, max(xs)-gap*0.6
            pts = [(xl+(xr-xl)*i/30, y - gap*(1.6-j*0.12)*math.sin(math.pi*i/30) + gap*0.10*math.sin(i*0.9+j)) for i in range(31)]
            out.append(dict(idx=0, pts=pts, r=0))
        y += gap; j += 1
    # natural ridge endings
    for rd in out:
        if rd['idx'] > 3 and rnd.random() < 0.55 and len(rd['pts']) > 30:
            i = rnd.randrange(8, len(rd['pts'])-8); rd.setdefault('cuts', []).append((i, i+rnd.choice([2, 3])))
    return out

def split(pts, keep):
    segs, cur = [], []
    for p, k in zip(pts, keep):
        if k: cur.append(p)
        elif cur:
            if len(cur) > 1: segs.append(cur)
            cur = []
    if len(cur) > 1: segs.append(cur)
    return segs

def fingerprint(cx, cy, R0, n, sw, escapes, seed=7, ridge_col=None):
    rid = polylines(cx, cy, R0, n, seed)
    byk = {r['idx']: r for r in rid if r['idx']}
    tails, icons, own, tail_samples = [], [], [], []
    for e in escapes:
        rd = byk[e['k']]; t = math.radians(e['th'])
        # break point: ridge point closest to the ray from centre at angle th
        dx, dy = math.cos(t), -math.sin(t)
        b = max(range(len(rd['pts'])), key=lambda i: ((rd['pts'][i][0]-cx)*dx+(rd['pts'][i][1]-cy)*dy)/(math.hypot(rd['pts'][i][0]-cx, rd['pts'][i][1]-cy)+1e-6))
        e['_b'] = b; p0 = rd['pts'][b]
        tl = tail(p0, t, e, sw); tails.append(tl)
        # samples of the tail's centre line for cutting crossings
        dxp, dyp = e['dest']; side = 1 if dxp > p0[0] else -1; ix = dxp-side*e.get('iconr', sw*4.2)
        L = math.hypot(ix-p0[0], dyp-p0[1]); out_ = (math.cos(t), -math.sin(t))
        tail_samples.append((e['k'], [(x, y) for x, y, _, _ in cubic(p0, (p0[0]+out_[0]*L*.38, p0[1]+out_[1]*L*.38), (ix-side*L*.42, dyp), (ix, dyp), 160)]))
        icons.append(glyph(e, sw))
    cut = sw*2.3
    neutral_outer, neutral_core = [], []
    for rd in rid:
        pts = rd['pts']; keep = [True]*len(pts)
        for a, b2 in rd.get('cuts', []):
            for i in range(a, min(b2, len(pts))): keep[i] = False
        for k, smp in tail_samples:
            if rd['idx'] == k: continue
            for i, p in enumerate(pts):
                if keep[i] and any((p[0]-q[0])**2+(p[1]-q[1])**2 < cut*cut for q in smp[2:]): keep[i] = False
        e = next((x for x in escapes if x['k'] == rd['idx']), None)
        if e:
            b = e['_b']; m = max(6, int(len(pts)*0.22))
            # ridge opens at b: colored run leads into the tail; small gap after b
            for i in range(b+1, min(b+4, len(pts))): keep[i] = False
            col_keep = [keep[i] and b-m <= i <= b for i in range(len(pts))]
            neu_keep = [keep[i] and not (b-m < i <= b) for i in range(len(pts))]
            own.append(path(f'Ridge {rd["idx"]} breaking out ({e["label"].title() or e["icon"]})', [smooth(s, False, 1/6) for s in split(pts, col_keep)], None, e['col'], sw))
            (neutral_outer if rd['idx'] > 6 else neutral_core).extend(split(pts, neu_keep))
        else:
            (neutral_core if 0 < rd['idx'] <= 6 else neutral_outer).extend(split(pts, keep))
    rg = [path('Ridges', [smooth(s, False, 1/6) for s in neutral_outer], None, ridge_col or P['ridge'], sw),
          path('Ridges core', [smooth(s, False, 1/6) for s in neutral_core], None, P['ridge2'], sw)] + own
    return group('FINGERPRINT (ridges)', rg), group('PATHS OUT (one per future)', tails), group('DESTINATIONS', icons)

fp.fingerprint = fingerprint
