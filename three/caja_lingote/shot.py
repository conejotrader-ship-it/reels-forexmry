import sys,time,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
L=[a.split(':') for a in sys.argv[3:]];w=int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':w,'height':w*16//9})
    g.on('console',lambda m:print('C',m.text[:400]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',str(e)[:600]))
    g.goto(f'http://localhost:8123/index.html?w={w}');g.wait_for_function('window.ready',timeout=120000)
    ims=[]
    for n,t in L:
        a=time.time();d=g.evaluate("([n,t])=>{draw(n,t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)}",[n,float(t)]);im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])));ims.append(im);print(n,t,round(time.time()-a,2))
c=min(5,len(ims));r=-(-len(ims)//c);tw=min(540,2000//c);th=tw*16//9;o=Image.new('RGB',(c*tw,r*th))
for i,m in enumerate(ims):o.paste(m.resize((tw,th)),(i%c*tw,i//c*th))
o.save(sys.argv[1],quality=90)
