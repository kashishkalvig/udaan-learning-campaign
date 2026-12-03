from psd_tools import PSDImage
import os,collections
d='c:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign/02_Source_PSD'
for f in sorted(os.listdir(d)):
    p=PSDImage.open(f'{d}/{f}'); c=collections.Counter(l.kind for l in p.descendants())
    print(f,p.size,dict(c)); print('   top:',[l.name for l in p])
    if 'KV' in f: print('   text:',[l.text for l in p.descendants() if l.kind=='type' and len(l.text)>1])
