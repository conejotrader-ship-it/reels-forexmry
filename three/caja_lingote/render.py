import sys,json,base64,os
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]);TL=json.load(open('tl.json'));N=round(TL[-1][1]*30);os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('E',str(e)[:600],flush=True));g.goto('http://localhost:8123/index.html?w=1080');g.wait_for_function('window.ready',timeout=120000)
    for i in range(k,N,n):
        f=f'fr/{i:05d}.jpg'
        if os.path.exists(f) and '--force' not in sys.argv: continue
        t=i/30;s=[x for x in TL if x[1]<=t+1e-6][-1]
        d=g.evaluate("([n,t])=>{draw(n,t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)}",[s[0],t-s[1]]);open(f,'wb').write(base64.b64decode(d.split(',')[1]))
        if i%100<n:print(i,flush=True)
print('FIN',flush=True)
