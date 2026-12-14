#!/usr/bin/env python3
"""Plantilla corta de 30 s con varios estilos. Uso: python3 gen_pages_cortos.py <content.json> (lista de specs).
Campo "style": base | comic | tiza | neon | teletipo | periodico (tono claro) | plano | lingotes | ambar | ajedrez (fondo, colores y paneles distintos por video).
Tiempos: gancho 0-3, bloques 3-10, 10-17, 17-24, lección 24-27, tarjeta del robot 27-30."""
import sys, json, os
def build(c):
    T = [[0.1,3.0],[3.1,10.0],[10.1,17.0],[17.1,24.0],[24.1,26.9],[27.1,29.9]]
    subs = [[a,b,s[0],s[1]] for (a,b),s in zip(T, c['subs'])]
    SPEC = dict(name=c['name'], hook=' '.join(c['hook']), dur=30, cta=27, bpm=c['bpm'], mus='soft', prog=c['prog'],
                ev=[[0.05,'hit'],[3.0,'wipe'],[4.0,'ding'],[10.0,'wipe'],[11.0,'ding'],[17.0,'wipe'],[18.0,'ding'],[24.0,'wipe'],[27.1,'cta']], subs=subs)
    J = lambda o: json.dumps(o, ensure_ascii=False)
    html = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Inter;font-weight:800;src:url(node_modules/@fontsource/inter/files/inter-latin-800-normal.woff2)}
@font-face{font-family:Inter;font-weight:900;src:url(node_modules/@fontsource/inter/files/inter-latin-900-normal.woff2)}
html,body{margin:0;background:#000}canvas{display:block;width:1080px;height:1920px}
</style></head><body><canvas id="c"></canvas><script src="common.js"></script><script>
const SPEC=__SPEC__;
const STY={subFont:"800 44px Inter",subBg:"rgba(8,12,24,.95)",subStroke:"__ACC__",subFill:"#fff",ctaBg:"#070b16",ctaSub:"#fff",ctaGlow:"__ACC__",ctaAccent:"__ACC__",ctaBtnText:"#070b16"};
const DK=STY.ctaBg,ACC=STY.ctaAccent,FAM='Inter';window.FONTS=['900 40px Inter','800 40px Inter'];
</script><script src="kit2.js"></script><script src="kit3.js"></script><script>
const D=__DATA__;const C=[ACC,'#5fd4ff','#ff5d6c','#ffffff'];let PRE=t=>{},POST=t=>{};
Object.assign(ST,{txt:'#fff',mu:'#9fb0cc',acc:ACC,pn:'rgba(7,11,22,.94)',c:C,lt:'#fff'});
ST.bg=t=>{ctx.fillStyle=DK;ctx.fillRect(0,0,W,H);ctx.strokeStyle='rgba(95,212,255,.12)';ctx.lineWidth=3;for(let i=0;i<14;i++){const y=(i*150+t*40)%H;ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y-220);ctx.stroke()}};
function fz(s,sz,maxW){ctx.save();ctx.font=`900 ${sz}px Inter`;const w=ctx.measureText(s).width;ctx.restore();return w>maxW?Math.floor(sz*maxW/w):sz}
function h0(t,al){ctx.save();ctx.globalAlpha=al;const k=1+.04*eout(prog(t,0,3));ctx.translate(540,640);ctx.scale(k,k);
  D.hook.forEach((s,i)=>T(s,0,-200+i*200,{font:`900 ${fz(s,170,960)}px Inter`,fill:i==1?C[0]:INK,stroke:INKS,lw:16}));ctx.restore()}
function blk(i,a){return (t,al)=>{const b=D.blocks[i];ctx.save();ctx.globalAlpha=al;Lb(b.h,540,230,fz(b.h,60,940),C[1],1);bigNum(t,a,540,500,b.big,fz(b.big,260,940),C[0]);
  Lb(b.sub,540,690,fz(b.sub,46,960),INK,eout(prog(t,a+.4,a+.9)));b.cards.forEach((s,j)=>card(t,a+1.3+j*1.2,800+j*170,140,C[j%3],s,null,fz(s,44,880)));ctx.restore()}}
function les(t,al){ctx.save();ctx.globalAlpha=al;Lb('PARA TU ROBOT',540,430,60,C[1],1);D.lesson.forEach((s,i)=>Lb(s,540,640+i*160,fz(s,130,940),i?C[0]:INK,1));ctx.restore()}
let INK='#fff',INKS='rgba(0,0,0,.85)';
const _cta=ctaCard;ctaCard=(t,st)=>{_cta(t,st);const k=eout(prog(t,27,27.5));if(k>0)T('www.trustgoldmry.com',540,1430,{font:'900 46px Inter',fill:'#fff',a:k,stroke:'rgba(0,0,0,.8)'})};
const STYLE=__STYLE__;
function halftone(t,col,step,off){ctx.fillStyle=col;for(let y=-step;y<H+step;y+=step)for(let x=-step;x<W+step;x+=step){const r=3+7*Math.abs(Math.sin((x+y)/340+off));ctx.beginPath();ctx.arc(x+(t*30)%step,y+((x/step)%2)*step/2,r,0,7);ctx.fill()}}
if(STYLE=='comic'){C.splice(0,4,'#ffe11f','#4fe3ff','#ff4d6d','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#24104a';ctx.fillRect(0,0,W,H);ctx.save();ctx.translate(540,640);ctx.rotate(t*.12);ctx.fillStyle='rgba(255,77,109,.16)';for(let i=0;i<18;i++){ctx.rotate(Math.PI/9);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(1800,-110);ctx.lineTo(1800,110);ctx.fill()}ctx.restore();halftone(t,'rgba(255,225,31,.13)',54,t)};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='#000';ctx.fillRect(x+14,y+14,w,h);ctx.fillStyle='#fff';ctx.fillRect(x,y,w,h);ctx.lineWidth=9;ctx.strokeStyle='#000';ctx.strokeRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x,y,24,h);ctx.restore()};ST.cardTxt='#12081f'}
if(STYLE=='tiza'){C.splice(0,4,'#ffe58a','#a8e6ff','#ffb0a0','#ffffff');ST.c=C;
  const R=rng(7),D0=[...Array(900)].map(()=>[R()*W,R()*H,R()*90+10,R()*.07]);
  ST.bg=t=>{ctx.fillStyle='#16382c';ctx.fillRect(0,0,W,H);D0.forEach(([x,y,l,a])=>line(x,y,x+l,y-l*.3,`rgba(255,255,255,${a})`,3));ctx.save();ctx.strokeStyle='rgba(255,255,255,.22)';ctx.lineWidth=5;ctx.setLineDash([26,20]);ctx.lineDashOffset=-t*60;ctx.strokeRect(34,34,W-68,H-68);ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(10,30,24,.92)';ctx.fillRect(x,y,w,h);ctx.strokeStyle=col;ctx.lineWidth=5;ctx.setLineDash([34,6]);ctx.strokeRect(x,y,w,h);ctx.strokeRect(x+7,y-5,w-12,h+9);ctx.restore()}}
if(STYLE=='neon'){C.splice(0,4,'#ffd23f','#27f5ff','#ff3ea5','#ffffff');ST.c=C;
  ST.bg=t=>{const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#12022b');g.addColorStop(.55,'#3a0a4f');g.addColorStop(.56,'#0a0118');g.addColorStop(1,'#12022b');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
    ctx.save();ctx.strokeStyle='rgba(39,245,255,.55)';ctx.lineWidth=3;for(let i=-9;i<=9;i++){ctx.beginPath();ctx.moveTo(540+i*30,1075);ctx.lineTo(540+i*260,H);ctx.stroke()}for(let i=0;i<10;i++){const k=((i/10+t*.18)%1),y=1075+k*k*845;ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(14,2,32,.92)';RR(x,y,w,h,18);ctx.fill();ctx.shadowColor=col;ctx.shadowBlur=26;ctx.lineWidth=5;ctx.strokeStyle=col;ctx.stroke();ctx.restore()}}
if(STYLE=='teletipo'){C.splice(0,4,'#ffb52e','#7dffb0','#ff6b5e','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#0d1210';ctx.fillRect(0,0,W,H);ctx.save();ctx.font='800 40px Inter';[[60,150],[1110,-120],[1840,110]].forEach(([y,v])=>{ctx.fillStyle='#efe6cc';ctx.fillRect(0,y,W,64);ctx.fillStyle='#1b1b16';const s='XAUUSD ▼   FOMC ···   DXY ▲   XAGUSD ···   ';const w=ctx.measureText(s).width;let x=-(((t*v)%w)+w)%w;for(;x<W;x+=w)ctx.fillText(s,x,y+46);ctx.fillStyle='#0d1210';for(let k=0;k<30;k++){ctx.beginPath();ctx.arc(k*40-(t*v)%40,y+7,5,0,7);ctx.fill()}});ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(16,24,20,.94)';ctx.fillRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x,y,w,8);ctx.fillRect(x,y+h-8,w,8);ctx.restore()}}
if(STYLE=='periodico'){C.splice(0,4,'#a3140f','#1d4a7a','#6b4a00','#15110c');ST.c=C;INK='#15110c';INKS='rgba(244,236,218,.95)';Object.assign(ST,{txt:INK,mu:'#4a4136',lt:INK});
  ST.bg=t=>{ctx.fillStyle='#efe6d2';ctx.fillRect(0,0,W,H);ctx.fillStyle='rgba(30,24,16,.13)';for(let c=0;c<3;c++)for(let i=0;i<80;i++){const y=(i*30-t*35)%2400;ctx.fillRect(50+c*340,(y+2400)%2400-200,300-((i*47+c*13)%90),9)}ctx.fillStyle='#15110c';ctx.fillRect(40,90,W-80,8);ctx.fillRect(40,110,W-80,3)};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(252,247,235,.96)';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#15110c';ctx.lineWidth=4;ctx.strokeRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x,y,18,h);ctx.restore()}}
if(STYLE=='plano'){C.splice(0,4,'#ffd45c','#9fe8ff','#ff8f7a','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#0b3d78';ctx.fillRect(0,0,W,H);for(let x=(t*25)%60;x<W;x+=60)line(x,0,x,H,'rgba(255,255,255,.12)',2);for(let y=0;y<H;y+=60)line(0,y,W,y,'rgba(255,255,255,.12)',2);ctx.save();ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=4;ctx.setLineDash([22,14]);ctx.lineDashOffset=-t*90;ctx.beginPath();ctx.moveTo(60,1180);ctx.lineTo(1020,1080);ctx.stroke();ctx.restore();[[60,1180],[1020,1080]].forEach(([x,y])=>{ctx.strokeStyle='#fff';ctx.lineWidth=4;ctx.beginPath();ctx.arc(x,y,16+4*Math.sin(t*6),0,7);ctx.stroke()})};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(6,34,70,.93)';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#fff';ctx.lineWidth=3;ctx.strokeRect(x,y,w,h);ctx.fillStyle=col;[[x-8,y-8],[x+w-12,y-8],[x-8,y+h-12],[x+w-12,y+h-12]].forEach(([a,b])=>ctx.fillRect(a,b,20,20));ctx.restore()}}
if(STYLE=='lingotes'){C.splice(0,4,'#ffd45c','#fff0b8','#ff9a5c','#ffffff');ST.c=C;
  function bar(x,y,w,h){const g=ctx.createLinearGradient(x,y,x+w,y+h);g.addColorStop(0,'#fbe39a');g.addColorStop(.45,'#c8942a');g.addColorStop(1,'#7a5312');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x+28,y);ctx.lineTo(x+w-28,y);ctx.lineTo(x+w,y+h);ctx.lineTo(x,y+h);ctx.closePath();ctx.fill()}
  ST.bg=t=>{ctx.fillStyle='#160f06';ctx.fillRect(0,0,W,H);ctx.save();ctx.globalAlpha=.24;for(let r=0;r<22;r++){const off=((r%2)*140+t*(r%2?34:-34))%280;for(let x=-560;x<W+280;x+=280)bar(x+off,r*92,262,74)}ctx.restore();const sx=((t*420)%2400)-600;const g=ctx.createLinearGradient(sx,0,sx+360,260);g.addColorStop(0,'rgba(255,235,160,0)');g.addColorStop(.5,'rgba(255,235,160,.14)');g.addColorStop(1,'rgba(255,235,160,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H)};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(24,16,4,.95)';RR(x,y,w,h,12);ctx.fill();ctx.lineWidth=6;ctx.strokeStyle='#c8942a';ctx.stroke();ctx.fillStyle=col;ctx.fillRect(x+16,y+16,14,h-32);ctx.restore()}}
if(STYLE=='ambar'){C.splice(0,4,'#ffb000','#ffd98a','#ff5a3c','#ffffff');ST.c=C;
  const R=rng(11),L=[...Array(60)].map(()=>[...Array(3)].map(()=>60+R()*220));
  ST.bg=t=>{ctx.fillStyle='#0b0700';ctx.fillRect(0,0,W,H);ctx.save();ctx.fillStyle='rgba(255,176,0,.17)';for(let i=0;i<44;i++){const k=(i+Math.floor(t*5))%60,y=i*46+40;let x=50;L[k].forEach(w=>{ctx.fillRect(x,y,w,14);x+=w+36})}ctx.fillStyle='rgba(255,176,0,.05)';for(let y=0;y<H;y+=8)ctx.fillRect(0,y,W,3);ctx.fillStyle='rgba(255,176,0,.08)';ctx.fillRect(0,(t*520)%H,W,120);ctx.strokeStyle='#ffb000';ctx.lineWidth=4;ctx.strokeRect(28,28,W-56,H-56);ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(18,11,0,.95)';ctx.fillRect(x,y,w,h);ctx.strokeStyle=col;ctx.lineWidth=4;ctx.strokeRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x,y,w,12);ctx.restore()}}
if(STYLE=='ajedrez'){C.splice(0,4,'#f2c66d','#a9e4c9','#ff8a70','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#1b120d';ctx.fillRect(0,0,W,H);const s=180,o=(t*30)%(s*2);ctx.fillStyle='rgba(242,214,170,.11)';for(let j=-2;j<13;j++)for(let i=-2;i<8;i++)if((i+j)&1)ctx.fillRect(i*s+o,j*s+o,s,s);ctx.save();ctx.strokeStyle='rgba(242,198,109,.7)';ctx.lineWidth=8;ctx.strokeRect(30,30,W-60,H-60);ctx.lineWidth=3;ctx.strokeRect(52,52,W-104,H-104);ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(30,18,10,.95)';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#f2c66d';ctx.lineWidth=4;ctx.strokeRect(x,y,w,h);for(let k=0;k<Math.floor(h/16)-0;k++){if(6+(k+1)*16>h)break;ctx.fillStyle=k&1?col:'#1b120d';ctx.fillRect(x+6,y+6+k*16,16,16)}ctx.restore()}}
if(STYLE=='burbujas'){C.splice(0,4,'#ffd45c','#7ff0d2','#ff8fb1','#ffffff');ST.c=C;
  const R=rng(23),B=[...Array(34)].map(()=>[R()*W,R()*H,30+R()*130,40+R()*90,R()*7]);
  ST.bg=t=>{const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#071a3a');g.addColorStop(1,'#1b0a33');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);B.forEach(([x,y,r,v,f],i)=>{const yy=((y-t*v)%(H+300)+H+300)%(H+300)-150,xx=x+30*Math.sin(t+f);ctx.beginPath();ctx.arc(xx,yy,r,0,7);ctx.fillStyle=i%3?'rgba(127,240,210,.09)':'rgba(255,212,92,.12)';ctx.fill();ctx.lineWidth=4;ctx.strokeStyle='rgba(255,255,255,.22)';ctx.stroke();ctx.beginPath();ctx.arc(xx-r*.35,yy-r*.35,r*.16,0,7);ctx.fillStyle='rgba(255,255,255,.3)';ctx.fill()})};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(9,14,40,.93)';RR(x,y,w,h,56);ctx.fill();ctx.lineWidth=6;ctx.strokeStyle=col;ctx.stroke();ctx.restore()}}
if(STYLE=='holo'){C.splice(0,4,'#6ff3ff','#b7c8ff','#ffcf6b','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#030b1c';ctx.fillRect(0,0,W,H);ctx.save();ctx.translate(540,640);ctx.strokeStyle='rgba(111,243,255,.28)';ctx.lineWidth=3;for(let i=0;i<9;i++){ctx.beginPath();ctx.ellipse(0,0,520,520*Math.abs(Math.cos(t*.7+i*.35)),0,0,7);ctx.stroke()}for(let i=1;i<6;i++){ctx.beginPath();ctx.ellipse(0,0,520*Math.abs(Math.sin(t*.7+i*.6)),520,0,0,7);ctx.stroke()}ctx.restore();for(let y=(t*90)%14;y<H;y+=14)line(0,y,W,y,'rgba(111,243,255,.07)',3);ctx.fillStyle='rgba(111,243,255,.10)';ctx.fillRect(0,(t*430)%H,W,90)};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(6,24,52,.92)';ctx.fillRect(x,y,w,h);ctx.strokeStyle=col;ctx.lineWidth=3;ctx.strokeRect(x,y,w,h);ctx.lineWidth=10;[[x,y,1,1],[x+w,y,-1,1],[x,y+h,1,-1],[x+w,y+h,-1,-1]].forEach(([a,b,i,j])=>{ctx.beginPath();ctx.moveTo(a+40*i,b);ctx.lineTo(a,b);ctx.lineTo(a,b+40*j);ctx.stroke()});ctx.restore()}}
if(STYLE=='crt'){C.splice(0,4,'#7dff8a','#d8ff9a','#ffd166','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#021005';ctx.fillRect(0,0,W,H);ctx.save();ctx.font='800 34px Inter';ctx.fillStyle='rgba(125,255,138,.16)';for(let i=0;i<50;i++){const y=((i*58-t*70)%2900+2900)%2900-200;ctx.fillText('> '+'0123456789ABCDEF·'.repeat(3).substr((i*7)%17,8+(i*5)%24),50,y)}ctx.restore();for(let y=0;y<H;y+=6)line(0,y,W,y,'rgba(0,0,0,.45)',3);ctx.fillStyle='rgba(125,255,138,.08)';ctx.fillRect(0,(t*600)%H,W,140);ctx.strokeStyle='#7dff8a';ctx.lineWidth=5;RR(26,26,W-52,H-52,60);ctx.stroke()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(2,20,7,.95)';RR(x,y,w,h,26);ctx.fill();ctx.shadowColor=col;ctx.shadowBlur=18;ctx.strokeStyle=col;ctx.lineWidth=4;ctx.stroke();ctx.restore()}}
if(ST.cardTxt){const _card=card;card=(t,a,y,h,col,l1,l2,sz)=>{const o=ST.txt;ST.txt=ST.cardTxt;_card(t,a,y,h,col,l1,l2,sz);ST.txt=o}}
function cover(){ST.bg(3)}
function draw(t){ST.bg(t);for(const [a,b,fn] of [[0,3.1,h0],[3.1,10.05,blk(0,3.2)],[10.05,17.05,blk(1,10.15)],[17.05,24.05,blk(2,17.15)],[24.05,27.4,les]]){let al=fade(t,a,b);if(a==0&&t<.3)al=1;if(al>0)fn(t,al)}}
</script></body></html>"""
    html = html.replace('__SPEC__', J(SPEC)).replace('__ACC__', c.get('acc','#ffc83d')).replace('__STYLE__', J(c.get('style','base'))).replace('__DATA__', J({k:c[k] for k in ('hook','blocks','lesson')}))
    open(c['page'] + '.html', 'w').write(html); print('ok', c['page'])

for c in json.load(open(sys.argv[1], encoding='utf-8')): build(c)
