"""Version B adaptations: post, story, banner."""
import json, sys, math
from geo2 import *
import scenes_b as K
P = 'b/ph/'

def flat_strip(name, q, fill, seed, s, edges=(1, 0, 0, 1), kids=()):
    shq = [(x+6*s, y+14*s) for x, y in q]
    return group(name, [path('shadow', torn_quad(shq, seed, 7*s, 13*s, edges), 'shadow', op=.22, blur=14*s), path('torn paper', torn_quad(q, seed, 7*s, 13*s, edges), 'paper'),
                        path('colour', torn_quad([(q[0][0]+8*s, q[0][1]+10*s), q[1], q[2], q[3]], seed+5, 5*s, 11*s, edges), fill)]+list(kids))

def rocket_sketch(x, y, s, c='navy', sw=3):
    f = lambda px, py: (x+px*s, y+py*s)
    body = bez([(50, 0, 50, 0, 72, 22), (64, 78, 76, 40, 64, 78), (36, 78, 36, 78, 36, 78), (28, 22, 24, 40, 28, 22)], True)
    parts = [body, ell(50, 34, 9), poly([(36, 64), (18, 84), (38, 80)], False), poly([(64, 64), (82, 84), (62, 80)], False), poly([(42, 82), (50, 100), (58, 82)], False),
             poly([(10, 96), (30, 92)], False), poly([(70, 98), (92, 92)], False), poly([(4, 60), (16, 58)], False), poly([(86, 50), (98, 46)], False)]
    hatch = [poly([(40+i*4, 50), (44+i*4, 46)], False) for i in range(5)]
    return path('rocket sketch', [xf(p, f) for p in parts+hatch], None, c, sw)

def post():
    W = H = 1080; s = 1080/3840*1.6
    st = K.strips([('astro_c', 640, -20, 300, (.5, .42), 1.0, 21, 'Explore'), ('camera', 600, 250, 280, (.62, .5), 1.1, 22, 'Capture'),
                   ('m_hoop', 590, 500, 300, (.70, .45), 1.0, 23, 'Compete')], 1110, .22, .8)
    labels = group('HANDWRITTEN LABELS', [scribble_label('Explore', 905, 95, 50, -14, [(905, 112), (880, 120), (865, 140)], 3.5),
                                          scribble_label('Capture', 920, 330, 46, -14, None, 3.5)])
    girl = image('HERO student (cut-out)', P+'hero_c_fx.png', 300, 1080-2471*.27, 3330*.27, 2471*.27)
    h = K.headline(64, 300, 520, 625, 470, 420, s)
    # split the first line onto two lines for the square format
    h['kids'][2] = group('The Future / Is Not', [text('The Future', 'The Future', 64, 300, 86, MXB, 'navy', -10), text('Is Not', 'Is Not', 64, 395, 86, MXB, 'navy', -10)])
    return dict(name='UDAAN_B_Instagram_Post_1080x1080', w=W, h=H, kids=[K.bg(W, H), st, labels, group('HERO', [girl]), h, logo(66, 150, 84)])

def story():
    W, H = 1080, 1920
    ph = flat = None
    q = [(-40, 1010), (1120, 930), (1120, 1960), (-40, 1960)]
    photo = strip('PHOTO girl at sunset (torn top)', q, P+'story.jpg', (.5, .55), (.5, .55), 1.0, 31, .9, edges=(1, 0, 0, 0))
    a = 110; b = 140
    h = group('HEADLINE', [text('One Platform.', 'One Platform.', 84, 560, a, MXB, 'navy', -10),
                           brush('yellow brush 1', 64, 600, 640, 160, 'yellow', 5, -3), brush('yellow brush 2', 90, 760, 650, 160, 'yellow', 8, -4),
                           text('Multiple', 'Multiple', 92, 728, b, MBI, 'navy', -10), text('Futures.', 'Futures.', 110, 888, b, MBI, 'navy', -10),
                           swoosh('purple underline', 430, 930, 760, 912, 26, 'purple', .3)])
    _, cw = cta(0, 0, 100, 'Discover Your Path', 40, fill='white', fg='navy')
    c = cta((W-cw)/2, 1470, 100, 'Discover Your Path', 40, fill='white', fg='navy')[0]
    return dict(name='UDAAN_B_Instagram_Story_1080x1920', w=W, h=H, kids=[K.bg(W, H), photo, h, burst('burst lines', 900, 520, 40, 90, [40, 62, 84], 6, 'navy'), c, logo(86, 372, 112)])

def banner():
    W, H = 1200, 628; s = .45
    rq = [(860, 400), (1230, 330), (1230, 660), (820, 660)]
    st = K.strips([('drone', 760, -20, 240, (.55, .45), 1.2, 41, 'Drone'), ('peak', 700, 190, 230, (.62, .5), 1.0, 42, 'Mountain')], 1230, .2, .5)
    rk = flat_strip('Strip / Rocket sketch', rq, 'yellow', 43, .5, kids=[rocket_sketch(1060, 440, 1.25, 'navy', 3)])
    st['kids'].append(rk)
    boy = image('HERO student (cut-out)', P+'boy_a_fx.png', 600, 628-961*.62, 603*.62, 961*.62)
    a = fit = None
    h = group('HEADLINE', [text('The Future Is Not', 'The Future Is Not', 42, 222, 54, MXB, 'navy', -10), brush('yellow brush', 30, 245, 560, 74, 'yellow', 6, -2),
                           text('One-Size-Fits-All.', 'One-Size-Fits-All.', 46, 300, 52, MBI, 'navy', -10)])
    sup = text('SUPPORTING COPY', 'Personalised learning for'+CR+'Classes 8 – 12', 44, 372, 24, IR, 'navy', lead=30)
    c = cta(42, 450, 52, 'Discover Your Potential', 21)[0]
    return dict(name='UDAAN_B_Digital_Banner_1200x628', w=W, h=H, kids=[K.bg(W, H), st, group('HERO', [boy]), h, sup, c, logo(44, 100, 62)])

ALL = lambda: [post(), story(), banner()]
if __name__ == '__main__':
    from svg import write
    names = sys.argv[1:]
    for sc in ALL():
        if names and sc['name'] not in names: continue
        json.dump(sc, open(f'b/build/{sc["name"]}.json', 'w')); write(sc, f'b/build/{sc["name"]}.svg')
