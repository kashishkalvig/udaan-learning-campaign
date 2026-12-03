"""Static instances of Bricolage Grotesque, named 'Udaan Bricolage ...' family-style so each style installs separately."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import os
os.makedirs('fonts/static', exist_ok=True)
N = [  # (psname suffix, opsz, wght, wdth)
    ('ExtraBold', 96, 800, 100), ('CondensedExtraBold', 96, 800, 75), ('Bold', 24, 700, 100),
    ('SemiBold', 24, 600, 100), ('Medium', 14, 500, 100), ('Regular', 14, 400, 100)]
for suf, o, w, wd in N:
    f = TTFont('fonts/Bricolage-VF.ttf')
    i = instantiateVariableFont(f, {'opsz': o, 'wght': w, 'wdth': wd})
    ps = 'BricolageGrotesque-' + suf; fam = 'Bricolage Grotesque ' + suf
    n = i['name']
    for r in list(n.names):
        if r.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25): n.removeNames(nameID=r.nameID)
    def s(id, v): n.setName(v, id, 3, 1, 0x409); n.setName(v, id, 1, 0, 0)
    s(1, fam); s(2, 'Regular'); s(3, '1.0;UDAANC;' + ps); s(4, fam); s(6, ps); s(16, 'Bricolage Grotesque'); s(17, suf)
    i['OS/2'].usWeightClass = w; i['OS/2'].usWidthClass = 3 if wd == 75 else 5
    for t in ('STAT',):
        if t in i: del i[t]
    i.save(f'fonts/static/{ps}.ttf'); print(ps)
