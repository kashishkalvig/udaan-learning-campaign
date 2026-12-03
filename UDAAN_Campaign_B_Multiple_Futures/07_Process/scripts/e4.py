g=open('geo2.py',encoding='utf8').read()
g=g.replace("def strip(name, q, photo, focus, at, zoom, seed, s=1.0, edges=(1, 1, 1, 1), border=None):","def strip(name, q, photo, focus, at, zoom, seed, s=1.0, edges=(1, 1, 1, 1), border=None, cx0=None):")
g=g.replace("    x, y, w, h = cover(photo, (min(xs), min(ys), max(xs), max(ys)), focus, at, zoom)","    x, y, w, h = cover(photo, (cx0 if cx0 else min(xs), min(ys), max(xs), max(ys)), focus, at, zoom)")
open('geo2.py','w',encoding='utf8',newline='\n').write(g)
s=open('scenes_b.py',encoding='utf8').read()
s=s.replace("""    for photo, Lx, T, Hh, at, zoom, seed, name in specs:
        dy = slope*(x1-Lx)""","""    for sp in specs:
        photo, Lx, T, Hh, at, zoom, seed, name = sp[:8]; cx0 = sp[8] if len(sp) > 8 else None
        dy = slope*(x1-Lx)""")
s=s.replace("k.append(strip('Strip / '+name, q, P+photo+'.jpg', FOC[photo], at, zoom, seed, s, edges=(1, 0, 0, 1)))","k.append(strip('Strip / '+name, q, P+photo+'.jpg', FOC[photo], at, zoom, seed, s, edges=(1, 0, 0, 1), cx0=cx0))")
s=s.replace("('astro_b', 2560, -60, 560, (.47, .74), 1.0, 11, 'Explore')","('astro_b', 2560, -60, 560, (.42, .55), 1.0, 11, 'Explore', 2900)")
open('scenes_b.py','w',encoding='utf8',newline='\n').write(s)
