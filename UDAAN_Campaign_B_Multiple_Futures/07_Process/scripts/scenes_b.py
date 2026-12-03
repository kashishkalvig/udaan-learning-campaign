"""Version B scenes: Master KV + adaptations. python scenes_b.py [names] -> b/build/*.json + previews"""
import json, sys, math
from geo2 import *
P = 'b/ph/'
FOC = dict(astro_c=(.5, .42), astro_b=(.66, .42), paint=(.55, .5), camera=(.56, .5), basket=(.53, .45), laptop=(.5, .55), story=(.5, .62), drone=(.5, .5), peak=(.5, .58))

def fit(s, font, width, track=0): return width/tw(s, font, 1, track)
def bg(W, H, name='BACKGROUND sky'):
    return group(name, [path('sky gradient', rect(0, 0, W, H), 'cream', grad=(90, [(0, '#F4EFF3'), (.55, '#FBEDE4'), (1, '#FCE2D2')])),
                        path('glow', ell(W*.42, H*.22, W*.20, H*.20), 'white', op=.55, blur=W*.05)])

def strips(specs, x1, slope, s):
    """specs: (photo, Lx, T, H, at, zoom, seed). Drawn top to bottom so each lower strip overlaps the one above."""
    k = []
    for sp in specs:
        photo, Lx, T, Hh, at, zoom, seed, name = sp[:8]; cx0 = sp[8] if len(sp) > 8 else None
        dy = slope*(x1-Lx)
        q = [(Lx, T), (x1, T-dy), (x1, T+Hh-dy), (Lx-Hh*.12, T+Hh+Hh*.02)]
        k.append(strip('Strip / '+name, q, P+photo+'.jpg', FOC.get(photo, (.5, .5)), at, zoom, seed, s, edges=(1, 0, 0, 1), cx0=cx0))
    return group('TORN STRIPS (futures)', k)

def headline(x, y1, y2, y3, w1, w23, s, name='HEADLINE'):
    a = fit('The Future Is Not', MXB, w1, -10); b = fit('One-Size-', MBI, w23, -10)
    k = [brush('yellow brush 1', x-.04*w23, y2-b*.86, w23*1.10, b*1.02, 'yellow', 4, -3), brush('yellow brush 2', x+.02*w23, y3-b*.86, w23*.93, b*1.02, 'yellow', 9, -4),
         text('The Future Is Not', 'The Future Is Not', x, y1, a, MXB, 'navy', -10),
         text('One-Size-', 'One-Size-', x+.01*w23, y2, b, MBI, 'navy', -10), text('Fits-All.', 'Fits-All.', x+.06*w23, y3, b, MBI, 'navy', -10),
         swoosh('purple underline', x+w23*.40, y3+b*.34, x+w23*.88, y3+b*.24, b*.16, 'purple', .3)]
    return group(name, k)

def icon_row(x, y, colw, isz, lsz, s=1):
    items = [(ic_rocket, 'Personalised'+CR+'Learning'), (ic_people, 'Expert'+CR+'Mentorship'), (ic_compass, 'Career'+CR+'Exploration'), (ic_layers, 'Skill'+CR+'Development')]
    k = []
    for i, (f, lab) in enumerate(items):
        cx = x+colw*i+colw/2
        k.append(group('Benefit / '+lab.replace(CR, ' '), [f(cx-isz/2, y, isz/100, 'navy', isz*.045), group('label', [text('label line '+str(j+1), ln, cx, y+isz+lsz*1.25+j*lsz*1.18, lsz, IM, 'navy', just='c') for j, ln in enumerate(lab.split(CR))])]))
        if i: k.append(path('divider', rect(x+colw*i-1.5*s, y+isz*.05, 3*s, isz+lsz*2.4), 'navy', op=.28))
    return group('BENEFIT ICONS', k)

def kv():
    W, H = 3840, 2160; s = 1.0
    st = strips([('astro_c', 2560, -60, 560, (.50, .42), 1.0, 11, 'Explore'), ('paint', 2330, 400, 540, (.62, .48), 1.15, 12, 'Create'),
                 ('camera', 2250, 860, 540, (.64, .5), 1.1, 13, 'Capture'), ('basket', 2200, 1320, 540, (.66, .40), 1.0, 14, 'Compete'),
                 ('laptop', 2150, 1780, 700, (.80, .45), 1.3, 15, 'Build')], 3900, .20, 2.2)
    labels = group('HANDWRITTEN LABELS', [
        scribble_label('Explore', 3330, 200, 140, -13, [(3330, 250), (3260, 270), (3215, 330)], 9),
        scribble_label('Create', 2560, 680, 125, -12, [(2830, 640), (2900, 610), (2950, 560)], 9),
        scribble_label('Capture', 3430, 1010, 125, -12, [(3440, 1050), (3370, 1075), (3330, 1130)], 9),
        scribble_label('Compete', 3420, 1420, 120, -12, [(3430, 1460), (3370, 1480), (3330, 1530)], 9),
        scribble_label('Build', 3560, 1860, 120, -12, [(3570, 1900), (3510, 1920), (3470, 1975)], 9)])
    girl = image('HERO student (cut-out)', P+'hero_c_fx.png', 1060, 2160-2471*.68, 3330*.68, 2471*.68)
    bl = burst('burst lines', 1870, 470, 110, 210, [120, 142, 164], 12, 'navy')
    left = [logo(205, 300, 190), group('KICKER', [path('dash', rect(205, 498, 60, 7), 'navy'), text('PROJECT UDAAN', 'PROJECT UDAAN', 292, 522, 52, ISB, 'navy', 40)]),
            headline(205, 735, 965, 1190, 1230, 1060, s),
            text('SUPPORTING COPY', CR.join(['Personalised learning to', 'help every student discover,', 'build and grow their unique path.']), 207, 1370, 62, IR, 'navy', lead=80),
            icon_row(190, 1600, 240, 96, 35), cta(205, 1925, 150, 'Discover Your Potential', 58)[0]]
    return dict(name='UDAAN_B_Master_KV', w=W, h=H, kids=[bg(W, H), st, labels, group('HERO', [girl, bl])]+left)

ALL = lambda: [kv()]
if __name__ == '__main__':
    from svg import write
    names = sys.argv[1:]
    for sc in ALL():
        if names and sc['name'] not in names: continue
        json.dump(sc, open(f'b/build/{sc["name"]}.json', 'w')); write(sc, f'b/build/{sc["name"]}.svg')
