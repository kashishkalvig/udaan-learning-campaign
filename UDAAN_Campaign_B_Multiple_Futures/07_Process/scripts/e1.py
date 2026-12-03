s=open('scenes_b.py',encoding='utf8').read()
a=s.index("    st = strips(["); b=s.index("    left = [logo(")
s=s[:a]+'''    st = strips([('astro_b', 2560, -60, 560, (.60, .45), 1.0, 11, 'Explore'), ('paint', 2330, 400, 540, (.62, .48), 1.15, 12, 'Create'),
                 ('camera', 2250, 860, 540, (.64, .5), 1.1, 13, 'Capture'), ('basket', 2200, 1320, 540, (.70, .42), 1.0, 14, 'Compete'),
                 ('laptop', 2150, 1780, 700, (.80, .5), 1.2, 15, 'Build')], 3900, .20, 2.2)
    labels = group('HANDWRITTEN LABELS', [
        scribble_label('Explore', 3330, 200, 140, -13, [(3330, 250), (3260, 270), (3215, 330)], 9),
        scribble_label('Create', 2790, 620, 125, -12, [(3060, 600), (3130, 590), (3180, 640)], 9),
        scribble_label('Capture', 3430, 1010, 125, -12, [(3440, 1050), (3370, 1075), (3330, 1130)], 9),
        scribble_label('Compete', 3450, 1440, 120, -12, [(3460, 1480), (3400, 1500), (3360, 1550)], 9),
        scribble_label('Build', 3600, 1840, 120, -12, [(3610, 1880), (3560, 1900), (3530, 1950)], 9)])
    girl = image('HERO student (cut-out)', P+'hero_c_fx.png', 1175, 307, 3330*.75, 2471*.75)
    bl = burst('burst lines', 1960, 300, 110, 210, [120, 142, 164], 12, 'navy')
'''+s[b:]
s=s.replace("icon_row(190, 1600, 300, 108, 40)","icon_row(190, 1600, 255, 100, 37)")
open('scenes_b.py','w',encoding='utf8',newline='\n').write(s)
