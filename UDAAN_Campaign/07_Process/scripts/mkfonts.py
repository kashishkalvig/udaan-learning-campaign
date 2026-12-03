from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import os
os.makedirs('fonts/static',exist_ok=True)
W={'Condensed':75,'SemiCondensed':87.5,'':100,'SemiExpanded':112.5,'Expanded':125}
G={'Regular':400,'Medium':500,'SemiBold':600,'Bold':700,'ExtraBold':800}
f=TTFont('fonts/AnekLatin-VF.ttf');print([(a.axisTag,a.minValue,a.maxValue) for a in f['fvar'].axes])
need=[('Condensed','ExtraBold'),('SemiCondensed','ExtraBold'),('','ExtraBold'),('SemiExpanded','ExtraBold'),('Expanded','ExtraBold'),('','Regular'),('','Medium'),('','SemiBold'),('','Bold'),('Expanded','Bold'),('Condensed','SemiBold')]
for w,g in need:
    f=TTFont('fonts/AnekLatin-VF.ttf')
    i=instantiateVariableFont(f,{'wdth':W[w],'wght':G[g]})
    fam='Anek Latin'+(' '+w if w else ''); ps='AnekLatin'+w+'-'+g
    n=i['name']
    for r in list(n.names):
        if r.nameID in (1,2,3,4,6,16,17,21,22,25): n.removeNames(nameID=r.nameID)
    def s(id,v): n.setName(v,id,3,1,0x409); n.setName(v,id,1,0,0)
    s(1,fam+(' '+g if g not in('Regular','Bold') else '')); s(2,g if g in('Regular','Bold') else 'Regular'); s(3,'4.0;UDAAN;'+ps); s(4,fam+' '+g); s(6,ps); s(16,fam); s(17,g)
    i['OS/2'].usWeightClass=G[g]; i['OS/2'].usWidthClass={'Condensed':3,'SemiCondensed':4,'':5,'SemiExpanded':6,'Expanded':7}[w]
    if 'STAT' in i: del i['STAT']
    i.save(f'fonts/static/{ps}.ttf'); print(ps)
