s=open('scenes_b.py',encoding='utf8').read()
s=s.replace("(.47, .58), 1.0, 11, 'Explore')","(.47, .74), 1.0, 11, 'Explore')")
s=s.replace("scribble_label('Create', 2790, 620, 125, -12, [(3060, 600), (3130, 590), (3180, 640)], 9)","scribble_label('Create', 2560, 680, 125, -12, [(2830, 640), (2900, 610), (2950, 560)], 9)")
open('scenes_b.py','w',encoding='utf8',newline='\n').write(s)
