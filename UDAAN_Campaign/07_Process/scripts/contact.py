import re,sys,os,html,json,io,urllib.request,time
from PIL import Image,ImageDraw
def grab(qs,out):
    items=[];seen=set()
    for q in qs:
        t=open(f'ph/{q}.html',encoding='utf8',errors='ignore').read()
        for m in re.finditer(r'<img[^>]+>',t):
            tag=m.group(0)
            u=re.search(r'https://images\.unsplash\.com/(photo-[0-9]+-[0-9a-f]+)',tag)
            if not u or u.group(1) in seen: continue
            seen.add(u.group(1)); a=re.search(r'alt="([^"]*)"',tag)
            items.append((u.group(1),html.unescape(a.group(1)) if a else '',q))
    cols=8;w=200;h=230
    sheet=Image.new('RGB',(cols*w,((len(items)+cols-1)//cols)*h),'white');d=ImageDraw.Draw(sheet)
    for i,(p,a,q) in enumerate(items):
        fn=f'ph/t_{p}.jpg'
        if not os.path.exists(fn):
            try:
                r=urllib.request.Request(f'https://images.unsplash.com/{p}?w=300&q=60&fm=jpg',headers={'User-Agent':'Mozilla/5.0'})
                open(fn,'wb').write(urllib.request.urlopen(r,timeout=20).read());time.sleep(.1)
            except Exception as e: print(p,e);continue
        im=Image.open(fn).convert('RGB');im.thumbnail((w-6,h-24));x,y=(i%cols)*w,(i//cols)*h
        sheet.paste(im,(x+3,y+3));d.text((x+3,y+h-18),f'{i} {a[:30]}',fill='black')
    sheet.save(out,quality=80);json.dump(items,open(out+'.json','w'))
    print(out,len(items))
grab(['indian-student','indian-teenager','indian-school-girl'],'cs1.jpg')
grab(['teenager-jumping','indian-boy-portrait','teenage-girl-laughing'],'cs2.jpg')
grab(['indian-teenage-girl','teen-guitar'],'cs3.jpg')
