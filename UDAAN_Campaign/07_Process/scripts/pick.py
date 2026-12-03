import json,re,html,urllib.request,os
from PIL import Image
sel={'jumpA':('cs2.jpg',0),'jumpB':('cs2.jpg',16),'boyFloral':('cs2.jpg',21),'boyYellow':('cs2.jpg',38),'girlRed':('cs1.jpg',12),'girlBag':('cs1.jpg',39),'boyGlasses':('cs2.jpg',32),'girlHeadphones':('cs1.jpg',2)}
out={}
for k,(s,i) in sel.items():
    p,a,q=json.load(open(s+'.json'))[i]
    t=open(f'ph/{q}.html',encoding='utf8',errors='ignore').read()
    pos=t.find(p); hrefs=re.findall(r'href="(/photos/[^"?]+)"',t[:pos]); seg=t[pos:pos+12000]
    m=re.search(r'href="/(@[\w\-\.]+)"',seg); n=re.search(r'alt="Go to ([^"]+?)\'s profile"',seg) 
    r=urllib.request.Request(f'https://images.unsplash.com/{p}?w=2400&q=90&fm=jpg',headers={'User-Agent':'Mozilla/5.0'})
    open(f'ph/{k}.jpg','wb').write(urllib.request.urlopen(r,timeout=60).read())
    im=Image.open(f'ph/{k}.jpg'); out[k]=dict(id=p,alt=a,page='https://unsplash.com'+(hrefs[-1] if hrefs else ''),user=m.group(1) if m else None,name=n.group(1) if n else None,size=im.size); print(k,out[k])
json.dump(out,open('ph/credits.json','w'),indent=1)
ims=[Image.open(f'ph/{k}.jpg').convert('RGB') for k in sel]
W=Image.new('RGB',(4*480,2*640),'white')
for n,im in enumerate(ims): im.thumbnail((474,634)); W.paste(im,((n%4)*480,(n//4)*640))
W.save('cs4.jpg',quality=85)
