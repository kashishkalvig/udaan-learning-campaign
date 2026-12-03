"""Version B primitives: torn paper, dry brush, handwriting, icons, logo. Builds on geo.py."""
import math, random
from PIL import Image
import geo
from geo import poly, rect, ell, bez, smooth, xf, group, tx, K
C = geo.C
C.clear()
C.update(navy='#2B2D72', purple='#7B61FF', coral='#FF6B6B', yellow='#FFC844', teal='#59C4B0', cream='#F7F5EE', white='#FFFFFF',
         orange='#FF8A3D', paper='#FFFDF8', shadow='#2B2D72', lilac='#ECE7FF', peach='#FCE3D3', sky='#FBEFE6', ink='#1E1F55', grey='#E9E6DF')
MB, MXB, MXBI, MBI, MSB = 'UdaanMontserrat-Bold', 'UdaanMontserrat-ExtraBold', 'UdaanMontserrat-ExtraBoldItalic', 'UdaanMontserrat-BlackItalic', 'UdaanMontserrat-SemiBold'
IR, IM, ISB, KB = 'UdaanInter-Regular', 'UdaanInter-Medium', 'UdaanInter-SemiBold', 'Kalam-Bold'
CR = chr(13)
tw = geo.tw
def path(name, subs, fill=None, stroke=None, sw=0, cap='round', op=1, blur=0, grad=None):
    e = geo.path(name, subs, fill, stroke, sw, cap, op)
    if blur: e['blur'] = blur
    if grad: e['grad'] = dict(angle=grad[0], stops=[(p, C.get(c, c)) for p, c in grad[1]])
    return e
def text(name, s, x, y, size, font, color, track=0, lead=None, just='l', rot=0):
    e = geo.text(name, s, x, y, size, font, color, track, lead, just)
    if rot:
        w = max(tw(l, font, size, track) for l in s.split(CR))
        px = x+w/2 if just == 'l' else x
        e['rot'] = rot; e['pivot'] = (px, y-size*.36)
    return e
def image(name, file, x, y, w, h, clip=None):
    return dict(t='image', name=name, file=file, x=x, y=y, w=w, h=h, clip=clip, fx=None)
ROOTB = 'b/'
_SZ = {}
def isz(f):
    if f not in _SZ: _SZ[f] = Image.open('C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad/'+f).size
    return _SZ[f]
def cover(f, box, focus=(.5, .5), at=(.5, .5), zoom=1.0):
    """Image rect so the photo covers box=(x0,y0,x1,y1); image point `focus` lands at box fraction `at`."""
    iw, ih = isz(f); x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    s = max(bw/iw, bh/ih)*zoom; w, h = iw*s, ih*s
    x = x0+at[0]*bw-focus[0]*w; y = y0+at[1]*bh-focus[1]*h
    x = min(x0, max(x1-w, x)); y = min(y0, max(y1-h, y))
    return x, y, w, h

# ---- torn paper --------------------------------------------------------------
def tear(a, b, rnd, amp, step):
    """Jagged edge from a to b (excluding b)."""
    (x0, y0), (x1, y1) = a, b; L = math.hypot(x1-x0, y1-y0); n = max(2, int(L/step))
    nx, ny = -(y1-y0)/L, (x1-x0)/L; pts = []; drift = 0
    for i in range(n):
        t = i/n; drift = drift*.7+rnd.uniform(-1, 1)*amp*.6
        j = drift+rnd.uniform(-.5, .5)*amp*(2.2 if rnd.random() < .12 else 1)
        if i == 0: j = 0
        pts.append((x0+(x1-x0)*t+nx*j, y0+(y1-y0)*t+ny*j))
    return pts
def torn_quad(q, seed, amp, step, edges=(1, 1, 1, 1)):
    rnd = random.Random(seed); pts = []
    for i in range(4):
        a, b = q[i], q[(i+1) % 4]
        pts += tear(a, b, rnd, amp, step) if edges[i] else [a]
    return poly(pts)
def inset(q, d):
    cx = sum(p[0] for p in q)/4; cy = sum(p[1] for p in q)/4
    return [(x+(cx-x)*d/max(1, math.hypot(cx-x, cy-y))*1.0, y+(cy-y)*d/max(1, math.hypot(cx-x, cy-y))*1.0) for x, y in q]
def strip(name, q, photo, focus, at, zoom, seed, s=1.0, edges=(1, 1, 1, 1), border=None, cx0=None):
    """q = (tl,tr,br,bl). Paper with torn edges, photo clipped inside, soft shadow."""
    amp, step, bd = 7*s, 13*s, (border or 11*s)
    shq = [(x+6*s, y+14*s) for x, y in q]
    paper = torn_quad(q, seed, amp, step, edges)
    inner_q = [(q[0][0]+bd*.6, q[0][1]+bd), (q[1][0]-0, q[1][1]+bd), (q[2][0], q[2][1]-bd*.3), (q[3][0]+bd*.6, q[3][1]-bd*.3)]
    clip = torn_quad(inner_q, seed+99, amp*.8, step*.8, edges)
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x, y, w, h = cover(photo, (cx0 if cx0 else min(xs), min(ys), max(xs), max(ys)), focus, at, zoom)
    return group(name, [path('shadow', torn_quad(shq, seed, amp, step, edges), 'shadow', op=.22, blur=14*s), path('torn paper', paper, 'paper'),
                        image('photo', photo, x, y, w, h, clip)])

# ---- dry brush ----------------------------------------------------------------
def brush(name, x, y, w, h, color, seed=1, ang=-3, op=1):
    """Dry-brush swipe: rough body + bristle streaks at both ends."""
    rnd = random.Random(seed); a = math.radians(ang); cx, cy = x+w/2, y+h/2
    R = lambda px, py: (cx+(px-cx)*math.cos(a)-(py-cy)*math.sin(a), cy+(px-cx)*math.sin(a)+(py-cy)*math.cos(a))
    top = []; bot = []; n = 40
    for i in range(n+1):
        t = i/n; px = x+w*.05+w*.9*t
        top.append(R(px, y+h*.06+rnd.uniform(-.05, .07)*h+math.sin(t*9)*h*.02)); bot.append(R(px, y+h*.94+rnd.uniform(-.07, .05)*h))
    left = [R(x+rnd.uniform(0, .06)*w, y+h*(k/6)) for k in range(6, -1, -1)]
    right = [R(x+w*(1-rnd.uniform(0, .05)), y+h*(k/6)) for k in range(0, 7)]
    body = poly(top+right[1:-1]+bot[::-1]+left[1:-1])
    streaks = []
    for k in range(9):
        sy = y+h*(.08+.84*rnd.random()); th = h*rnd.uniform(.025, .07)
        if rnd.random() < .5: sx0, sx1 = x-w*rnd.uniform(.0, .05), x+w*rnd.uniform(.06, .18)
        else: sx0, sx1 = x+w*rnd.uniform(.82, .94), x+w*rnd.uniform(1.0, 1.05)
        streaks.append(poly([R(sx0, sy), R(sx1, sy-th*.3), R(sx1, sy+th*.6), R(sx0+w*.01, sy+th)]))
    return group(name, [path('brush body', body, color, op=op), path('bristle streaks', streaks, color, op=op)])
def swoosh(name, x0, y0, x1, y1, thick, color, bend=.12, seed=3):
    """Tapered painted underline."""
    rnd = random.Random(seed); n = 30; up = []; dn = []
    for i in range(n+1):
        t = i/n; px = x0+(x1-x0)*t; py = y0+(y1-y0)*t-math.sin(t*math.pi)*(x1-x0)*bend*.25
        wdt = thick*(.35+.65*math.sin(min(1, t*1.4)*math.pi/2))*(1-.6*t**3)+rnd.uniform(-.06, .06)*thick
        up.append((px, py-wdt/2)); dn.append((px, py+wdt/2))
    return path(name, poly(up+dn[::-1]), color)

# ---- handwriting + arrows -------------------------------------------------------
def arrow(name, pts, sw, color='white', head=None):
    (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2-y1, x2-x1); h = head or sw*4
    hd = poly([(x2-h*math.cos(a-.55), y2-h*math.sin(a-.55)), (x2, y2), (x2-h*math.cos(a+.55), y2-h*math.sin(a+.55))], False)
    return group(name, [path('line', smooth(pts, False, .2), None, color, sw), path('head', hd, None, color, sw)])
def scribble_label(word, x, y, size, rot, arrow_pts, sw, color='white'):
    k = [text(word, word, x, y, size, KB, color, rot=rot)]
    if arrow_pts: k.append(arrow('arrow', arrow_pts, sw, color))
    return group('Label / '+word, k)
def burst(name, cx, cy, r0, r1, angles, sw, color):
    return path(name, [poly([(cx+r0*math.cos(math.radians(a)), cy-r0*math.sin(math.radians(a))), (cx+r1*math.cos(math.radians(a)), cy-r1*math.sin(math.radians(a)))], False) for a in angles], None, color, sw)

# ---- icons (100x100 local, line style) ------------------------------------------
def _icon(name, subs, x, y, s, color, sw):
    f = lambda px, py: (x+px*s, y+py*s)
    return path(name, [xf(q, f) for q in subs], None, color, sw)
def ic_rocket(x, y, s, c, sw):
    body = bez([(70, 12, 70, 12, 78, 10), (88, 22, 90, 14, 88, 22), (52, 66, 72, 46, 52, 66), (34, 48, 34, 48, 54, 28)], True)
    return _icon('icon rocket', [body, ell(66, 34, 8), poly([(40, 52), (22, 50), (32, 38), (44, 38)], False), poly([(48, 60), (50, 78), (62, 68), (62, 56)], False), poly([(30, 68), (16, 84)], False), poly([(38, 76), (30, 86)], False), poly([(22, 62), (14, 70)], False)], x, y, s, c, sw)
def ic_people(x, y, s, c, sw):
    return _icon('icon people', [ell(38, 34, 14), bez([(14, 84, 14, 84, 14, 64), (38, 56, 24, 56, 52, 56), (62, 84, 62, 64, 62, 84)], False), bez([(62, 22, 62, 22, 80, 18), (66, 48, 84, 50, 66, 48)], False), bez([(70, 58, 70, 58, 84, 58), (88, 84, 88, 66, 88, 84)], False)], x, y, s, c, sw)
def ic_compass(x, y, s, c, sw):
    return _icon('icon compass', [ell(50, 50, 38), poly([(66, 32), (56, 56), (34, 68), (44, 44)])], x, y, s, c, sw)
def ic_layers(x, y, s, c, sw):
    return _icon('icon layers', [poly([(50, 14), (88, 34), (50, 54), (12, 34)]), poly([(12, 50), (50, 70), (88, 50)], False), poly([(12, 66), (50, 86), (88, 66)], False)], x, y, s, c, sw)
def ic_target(x, y, s, c, sw):
    return _icon('icon target', [ell(48, 52, 34), ell(48, 52, 18), poly([(48, 52), (84, 16)], False), poly([(70, 16), (84, 16), (84, 30)], False)], x, y, s, c, sw)
def ic_arrow(x, y, s, c, sw):
    return _icon('icon arrow', [poly([(22, 78), (78, 22)], False), poly([(40, 22), (78, 22), (78, 60)], False)], x, y, s, c, sw)
def ic_insta(x, y, s, c, sw):
    return _icon('icon camera (social)', [rect(14, 14, 72, 72, 20), ell(50, 50, 17), ell(71, 29, 3)], x, y, s, c, sw)
def ic_monitor(x, y, s, c, sw):
    return _icon('icon monitor', [rect(10, 18, 80, 52, 6), poly([(50, 70), (50, 84)], False), poly([(32, 86), (68, 86)], False)], x, y, s, c, sw)

# ---- logo -----------------------------------------------------------------------
def plane(x, y, s, color='orange'):
    f = lambda px, py: (x+px*s, y+py*s)
    a = xf(poly([(0, 46), (100, 0), (58, 72), (44, 52)]), f); b = xf(poly([(44, 52), (100, 0), (40, 78)]), f)
    return group('paper plane', [path('plane', a, color), path('plane fold', b, '#E0661E' if color == 'orange' else color)])
def logo(x, y, h, color='navy', name='LOGO udaan learning', plane_c='orange', sub=True):
    """h = cap size of 'udaan'. (x, y) = baseline-left of wordmark."""
    w = tw('udaan', MXB, h, -20)
    k = [text('wordmark', 'udaan', x, y, h, MXB, color, track=-20)]
    k.append(plane(x+w+h*.04, y-h*1.22, h*.0050))
    k.append(swoosh('plane trail', x+w-h*.30, y-h*.80, x+w+h*.10, y-h*.92, h*.05, plane_c, bend=-.6))
    if sub:
        k.append(text('descriptor', 'LEARNING', x+h*.32, y+h*.42, h*.20, ISB, color, track=520))
    return group(name, k)
def cta(x, y, h, label, size, fill='navy', fg='white', name='CTA button', arrow_icon=True):
    w = tw(label, ISB, size); pad = h*.42; aw = h*.30 if arrow_icon else 0; gap = h*.22 if arrow_icon else 0
    W = pad+w+gap+aw+pad; cy = y+h/2
    k = [path('pill', rect(x, y, W, h, h/2), fill), text('label', label, x+pad, cy+size*.36, size, ISB, fg)]
    if arrow_icon:
        ax = x+pad+w+gap
        k.append(path('arrow', [poly([(ax, cy+aw/2), (ax+aw, cy-aw/2)], False), poly([(ax+aw*.35, cy-aw/2), (ax+aw, cy-aw/2), (ax+aw, cy+aw*.15)], False)], None, fg, h*.045))
    return group(name, k), W
