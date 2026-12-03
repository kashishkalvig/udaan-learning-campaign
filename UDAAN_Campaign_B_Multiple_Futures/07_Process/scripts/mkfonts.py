"""Static instances (unique family names so they never clash with other installed copies)."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import os, shutil
os.makedirs('fonts/static', exist_ok=True)
J = [('Montserrat-VF.ttf', 'Montserrat', 'UdaanMontserrat', [('SemiBold', 600), ('Bold', 700), ('ExtraBold', 800)], False),
     ('Montserrat-Italic-VF.ttf', 'Montserrat', 'UdaanMontserrat', [('ExtraBoldItalic', 800), ('BlackItalic', 900)], True),
     ('Inter-VF.ttf', 'Inter', 'UdaanInter', [('Regular', 400), ('Medium', 500), ('SemiBold', 600)], False)]
for src, fam0, psfam, styles, it in J:
    for st, w in styles:
        f = TTFont('fonts/'+src); axes = {a.axisTag: a for a in f['fvar'].axes}
        loc = {'wght': w}
        if 'opsz' in axes: loc['opsz'] = 24
        i = instantiateVariableFont(f, loc); n = i['name']
        fam = fam0+' Udaan'; ps = psfam+'-'+st
        for r in list(n.names):
            if r.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25): n.removeNames(nameID=r.nameID)
        rib = st in ('Regular', 'Bold', 'Italic', 'BoldItalic')
        def s(id, v): n.setName(v, id, 3, 1, 0x409); n.setName(v, id, 1, 0, 0)
        s(1, fam if rib else fam+' '+st.replace('Italic', '').strip()); s(2, st if rib else ('Italic' if it else 'Regular'))
        s(3, '1.0;UDAAN;'+ps); s(4, fam+' '+st); s(6, ps); s(16, fam); s(17, st)
        i['OS/2'].usWeightClass = w
        if it: i['OS/2'].fsSelection = (i['OS/2'].fsSelection | 1) & ~64; i['head'].macStyle |= 2
        for t in ('STAT',):
            if t in i: del i[t]
        i.save(f'fonts/static/{ps}.ttf'); print(ps)
for k in ('Kalam-Bold', 'Kalam-Regular'): shutil.copy(f'fonts/kalam_{k}.ttf', f'fonts/static/{k}.ttf'); print(k)
