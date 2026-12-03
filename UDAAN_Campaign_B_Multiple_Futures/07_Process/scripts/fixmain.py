s=open('deck_b.py',encoding='utf8').read()
a=s.index("SL = lambda")
s=s[:a]+'''FN = dict(B_01_Cover=cover_slide, B_02_Moodboard=mood, B_03_Master_KV=kvslide, B_04_Adaptations=adapt, B_05_Rationale=rationale, B_06_Campaign_Board=board)
SL = lambda: [f() for f in FN.values()]
if __name__ == '__main__':
    from svg import write
    for n in (sys.argv[1:] or list(FN)):
        sc = FN[n](); json.dump(sc, open(f'b/build/{sc["name"]}.json', 'w')); write(sc, f'b/build/{sc["name"]}.svg')
'''
open('deck_b.py','w',encoding='utf8',newline='\n').write(s)
