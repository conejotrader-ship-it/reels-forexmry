#!/usr/bin/env python3
"""Plantilla corta de 30 s con varios estilos. Uso: python3 gen_pages_cortos.py <content.json> (lista de specs).
Campo "style": base | comic | tiza | neon | teletipo | periodico (tono claro) | plano | lingotes | ambar | ajedrez | burbujas | holo | crt | mapa | billete (tono claro) | reloj | expediente (tono claro) | montana | glitch | calor | camara | noticiero (fondo, colores y paneles distintos por video).
Duración según el número de "blocks": 3 bloques = 30 s, 5 bloques = 44 s (3 + 7 por bloque + 6). "subs" = bloques + 3.
En 44 s la lección empieza en 38 y el cierre en 41 (robot t0 41 en el spec de render_anim.py; segs sugeridos [0,6],[13,19],[27,33]).
Tiempos con 3 bloques: gancho 0-3, bloques 3-10, 10-17, 17-24, lección 24-27, cierre 27-30.
Cierre (desde el 26 dic 2026): campo "end" = ["LÍNEA 1","LÍNEA 2", ...] (máx. 3) muestra una PREGUNTA para comentar o compartir y
"act" el botón (por defecto "COMÉNTALO"); sin "end" sale la tarjeta del Robot Trust Gold (máx. 1 de cada 4 reels).
Con "end" el spec de render_anim.py NO lleva "robot". "lh" cambia el rótulo de la lección (por defecto "PARA TU ROBOT")."""
import sys, json, os
def build(c):
    n = len(c['blocks']); L = 3 + 7*n; E = L + 3   # L = inicio de la lección, E = inicio del cierre
    T = [[0.1,3.0]] + [[3.1+7*i if i == 0 else 3+7*i+.1, 10.0+7*i] for i in range(n)] + [[L+.1,L+2.9],[E+.1,E+2.9]]
    T = [[round(a,2),round(b,2)] for a,b in T]
    assert len(c['subs']) == n + 3, f"{c['name']}: hacen falta {n+3} subs y hay {len(c['subs'])}"
    subs = [[a,b,s[0],s[1]] for (a,b),s in zip(T, c['subs'])]
    SPEC = dict(name=c['name'], hook=' '.join(c['hook']), dur=E+3, cta=E, bpm=c['bpm'], mus='soft', prog=c['prog'],
                ev=[[0.05,'hit']] + [e for i in range(n) for e in ([3.0+7*i,'wipe'],[4.0+7*i,'ding'])] + [[float(L),'wipe'],[E+.1,'cta']], subs=subs)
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
function les(t,al){ctx.save();ctx.globalAlpha=al;Lb(D.lh||'PARA TU ROBOT',540,430,60,C[1],1);D.lesson.forEach((s,i)=>Lb(s,540,640+i*160,fz(s,130,940),i?C[0]:INK,1));ctx.restore()}
let INK='#fff',INKS='rgba(0,0,0,.85)';
const _cta=ctaCard;ctaCard=(t,st)=>{_cta(t,st);const k=eout(prog(t,SPEC.cta,SPEC.cta+.5));if(k>0)T('www.trustgoldmry.com',540,1430,{font:'900 46px Inter',fill:'#fff',a:k,stroke:'rgba(0,0,0,.8)'})};
if(D.end)ctaCard=(t,st)=>{const k=eout(prog(t,SPEC.cta,SPEC.cta+.35));if(k<=0)return;ctx.save();ctx.globalAlpha=k;ST.bg(t);const n=D.end.length,y0=640-(n-1)*85;
  D.end.forEach((s,i)=>T(s,540,y0+i*170,{font:`900 ${fz(s,150,960)}px Inter`,fill:i==n-1?C[0]:INK,stroke:INKS,lw:16}));
  const p=1+.03*Math.sin((t-SPEC.cta)*7),b=D.act||'COMÉNTALO';ctx.save();ctx.translate(540,1080);ctx.scale(p,p);ctx.fillStyle=C[0];RR(-330,-70,660,140,70);ctx.fill();T(b,0,20,{font:`900 ${fz(b,62,580)}px Inter`,fill:INK=='#fff'?'#070b16':'#fff'});ctx.restore();
  T('Sigue a @forexmry',540,1290,{font:'900 58px Inter',fill:INK,stroke:INKS,lw:10});ctx.restore()};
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
if(STYLE=='mapa'){C.splice(0,4,'#ffd45c','#7fd8ff','#ff8a70','#ffffff');ST.c=C;
  const land=(x,y)=>[[230,420,190,150],[330,700,100,190],[560,380,110,90],[590,610,130,190],[800,430,230,170],[900,780,100,70]].some(([cx,cy,rx,ry])=>((x-cx)/rx)**2+((y-cy)/ry)**2<1);
  ST.bg=t=>{ctx.fillStyle='#061426';ctx.fillRect(0,0,W,H);for(let y=14;y<H;y+=28)for(let x=14;x<W;x+=28){ctx.fillStyle=land(x,y%1100)?'rgba(127,216,255,.34)':'rgba(127,216,255,.07)';ctx.beginPath();ctx.arc(x,y,5,0,7);ctx.fill()}ctx.save();ctx.strokeStyle='rgba(255,212,92,.85)';ctx.lineWidth=5;ctx.setLineDash([18,16]);ctx.lineDashOffset=-t*80;[[820,450,520,120,240,430],[820,450,700,220,570,390],[820,450,900,900,330,700]].forEach(([a,b,c,d,e,f])=>{ctx.beginPath();ctx.moveTo(a,b);ctx.quadraticCurveTo(c,d,e,f);ctx.stroke()});ctx.restore();ctx.strokeStyle='#ffd45c';ctx.lineWidth=4;ctx.beginPath();ctx.arc(820,450,18+((t*40)%50),0,7);ctx.stroke()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(5,18,36,.94)';RR(x,y,w,h,10);ctx.fill();ctx.lineWidth=3;ctx.strokeStyle='rgba(127,216,255,.8)';ctx.stroke();ctx.fillStyle=col;ctx.beginPath();ctx.arc(x+28,y+28,11,0,7);ctx.fill();ctx.fillRect(x,y+h-9,w,9);ctx.restore()}}
if(STYLE=='billete'){C.splice(0,4,'#7a1f16','#14503a','#6b4a00','#10271c');ST.c=C;INK='#10271c';INKS='rgba(236,232,208,.95)';Object.assign(ST,{txt:INK,mu:'#3d4f43',lt:INK});
  ST.bg=t=>{ctx.fillStyle='#e8e4c8';ctx.fillRect(0,0,W,H);ctx.save();ctx.strokeStyle='rgba(20,80,58,.18)';ctx.lineWidth=2.5;for(let k=0;k<34;k++){ctx.beginPath();for(let x=0;x<=W;x+=12){const y=k*60+22*Math.sin(x/70+t*1.6+k*.7)+9*Math.sin(x/23-t);x?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()}ctx.strokeStyle='#14503a';ctx.lineWidth=12;ctx.strokeRect(30,30,W-60,H-60);ctx.lineWidth=3;ctx.strokeRect(56,56,W-112,H-112);[[90,90],[W-90,90],[90,H-90],[W-90,H-90]].forEach(([x,y])=>{for(let i=0;i<12;i++){ctx.beginPath();ctx.ellipse(x,y,46,16,i*Math.PI/12+t*.4,0,7);ctx.lineWidth=2;ctx.stroke()}});ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(249,246,230,.97)';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#14503a';ctx.lineWidth=6;ctx.strokeRect(x,y,w,h);ctx.lineWidth=2;ctx.strokeRect(x+12,y+12,w-24,h-24);ctx.fillStyle=col;ctx.fillRect(x+18,y+18,12,h-36);ctx.restore()}}
if(STYLE=='reloj'){C.splice(0,4,'#ff5a4f','#ffd45c','#8fd3ff','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#0c0d12';ctx.fillRect(0,0,W,H);ctx.save();ctx.translate(540,640);ctx.strokeStyle='rgba(255,255,255,.22)';for(let i=0;i<60;i++){const a=i*Math.PI/30;ctx.lineWidth=i%5?4:12;ctx.beginPath();ctx.moveTo(Math.sin(a)*(i%5?490:450),-Math.cos(a)*(i%5?490:450));ctx.lineTo(Math.sin(a)*520,-Math.cos(a)*520);ctx.stroke()}const a=t*Math.PI/30*4;ctx.fillStyle='rgba(255,90,79,.14)';ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,440,-Math.PI/2,-Math.PI/2+(a%(Math.PI*2)));ctx.fill();ctx.strokeStyle='rgba(255,90,79,.75)';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.sin(a)*430,-Math.cos(a)*430);ctx.stroke();ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(20,21,30,.95)';RR(x,y,w,h,70);ctx.fill();ctx.lineWidth=6;ctx.strokeStyle=col;ctx.stroke();ctx.restore()}}
if(STYLE=='expediente'){C.splice(0,4,'#8f1d12','#1f3f63','#5c4300','#1b140b');ST.c=C;INK='#1b140b';INKS='rgba(240,226,190,.95)';Object.assign(ST,{txt:INK,mu:'#4d4232',lt:INK});
  ST.bg=t=>{ctx.fillStyle='#d9c393';ctx.fillRect(0,0,W,H);for(let i=0;i<5;i++){const y=120+i*400+18*Math.sin(t*1.3+i);ctx.save();ctx.translate(540,y);ctx.rotate(.03*Math.sin(t*.8+i*2));ctx.fillStyle='rgba(247,238,212,.75)';ctx.fillRect(-500,0,1000,360);ctx.fillStyle='rgba(60,45,20,.12)';for(let k=0;k<7;k++)ctx.fillRect(-440,50+k*42,880-((k*97+i*53)%300),10);ctx.restore()}ctx.save();ctx.translate(850,1180);ctx.rotate(-.3+.04*Math.sin(t*2));ctx.strokeStyle='rgba(143,29,18,.35)';ctx.lineWidth=14;ctx.beginPath();ctx.arc(0,0,190,0,7);ctx.stroke();ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,0,155,0,7);ctx.stroke();ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(252,246,228,.97)';ctx.fillRect(x,y,w,h);ctx.strokeStyle='#6b552a';ctx.lineWidth=4;ctx.strokeRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x+w-150,y-24,120,30);ctx.fillRect(x,y,16,h);ctx.restore()}}
if(STYLE=='montana'){C.splice(0,4,'#ffcf3a','#6fe7ff','#ff5470','#ffffff');ST.c=C;
  const Y=x=>1010+210*Math.sin(x/170)+110*Math.sin(x/71+1);
  ST.bg=t=>{const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b0620');g.addColorStop(1,'#2b0b2e');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);const o=t*190;ctx.save();ctx.strokeStyle='rgba(255,255,255,.14)';ctx.lineWidth=4;for(let x=-(o%110);x<W+110;x+=110){ctx.beginPath();ctx.moveTo(x,Y(x+o));ctx.lineTo(x,H);ctx.stroke()}ctx.strokeStyle='#ff5470';ctx.lineWidth=10;for(const d of [0,38]){ctx.beginPath();for(let x=0;x<=W;x+=12){const y=Y(x+o)+d;x?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()}for(let k=0;k<4;k++){const x=260+k*120,y=Y(x+o),a=Math.atan2(Y(x+o+8)-y,8);ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.fillStyle=k&1?'#6fe7ff':'#ffcf3a';RR(-50,-72,100,66,20);ctx.fill();ctx.restore()}ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(18,7,32,.93)';RR(x,y,w,h,34);ctx.fill();ctx.lineWidth=6;ctx.strokeStyle=col;ctx.stroke();ctx.restore()}}
if(STYLE=='glitch'){C.splice(0,4,'#fcee0a','#00f0ff','#ff2a6d','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#07030f';ctx.fillRect(0,0,W,H);const R=rng(1+Math.floor(t*8));for(let i=0;i<26;i++){ctx.fillStyle=['rgba(255,42,109,.20)','rgba(0,240,255,.17)','rgba(252,238,10,.10)'][i%3];ctx.fillRect(R()*W-200,R()*H,200+R()*800,8+R()*70)}for(let y=0;y<H;y+=10)line(0,y,W,y,'rgba(0,0,0,.4)',3);ctx.fillStyle='rgba(0,240,255,.10)';ctx.fillRect(0,(t*700)%H,W,70)};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(255,42,109,.55)';ctx.fillRect(x-10,y+8,w,h);ctx.fillStyle='rgba(0,240,255,.55)';ctx.fillRect(x+10,y-8,w,h);ctx.fillStyle='rgba(8,3,16,.96)';ctx.fillRect(x,y,w,h);ctx.fillStyle=col;ctx.fillRect(x,y,w,10);ctx.restore()}}
if(STYLE=='calor'){C.splice(0,4,'#ffb347','#7fe0ff','#ff6b5e','#ffffff');ST.c=C;
  ST.bg=t=>{ctx.fillStyle='#14100e';ctx.fillRect(0,0,W,H);const s=120;for(let j=0;j<16;j++)for(let i=0;i<9;i++){const v=.5+.5*Math.sin(i*1.7+j*2.3+t*1.4)*Math.cos(j*.9-i*.6+t*.8);ctx.fillStyle=`hsla(${8+v*38},85%,${18+v*24}%,${.22+v*.3})`;ctx.fillRect(i*s+5,j*s+5,s-10,s-10)}};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(20,13,10,.94)';RR(x,y,w,h,20);ctx.fill();ctx.lineWidth=5;ctx.strokeStyle=col;ctx.stroke();for(let k=0;k<5;k++){ctx.fillStyle=`hsl(${8+k*9},85%,${30+k*6}%)`;ctx.fillRect(x+16,y+16+k*(h-32)/5,16,(h-32)/5)}ctx.restore()}}
if(STYLE=='camara'){C.splice(0,4,'#b388ff','#54f2c2','#ff5c8a','#ffffff');ST.c=C;
  const Y=x=>260*Math.sin(x/190)+120*Math.sin(x/67+2);
  ST.bg=t=>{ctx.fillStyle='#070914';ctx.fillRect(0,0,W,H);const o=t*230;ctx.save();for(let y=-(o%160);y<H+160;y+=160)line(0,y,W,y,'rgba(179,136,255,.12)',2);for(let x=60;x<W;x+=160)line(x,0,x,H,'rgba(179,136,255,.08)',2);for(let k=0;k<17;k++){const y=k*140-(o%140),v=y+o,x=540+Y(v),x2=540+Y(v+140),up=x2>x;ctx.fillStyle=up?'rgba(84,242,194,.42)':'rgba(255,92,138,.42)';ctx.fillRect(Math.min(x,x2),y+32,Math.abs(x2-x)+22,76);ctx.fillRect(Math.min(x,x2)-70,y+66,Math.abs(x2-x)+160,8)}ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(9,10,26,.94)';RR(x,y,w,h,28);ctx.fill();ctx.shadowColor=col;ctx.shadowBlur=20;ctx.lineWidth=4;ctx.strokeStyle=col;ctx.stroke();ctx.restore()}}
if(STYLE=='noticiero'){C.splice(0,4,'#ffd45c','#8fd8ff','#ff4d4d','#ffffff');ST.c=C;
  ST.bg=t=>{const g=ctx.createLinearGradient(0,0,W,H);g.addColorStop(0,'#08142e');g.addColorStop(1,'#2a0710');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.save();for(let k=-4;k<10;k++){ctx.fillStyle='rgba(255,255,255,.035)';ctx.beginPath();const x=k*240+(t*60)%240;ctx.moveTo(x,0);ctx.lineTo(x+110,0);ctx.lineTo(x-500,H);ctx.lineTo(x-610,H);ctx.fill()}ctx.fillStyle='#c9141e';ctx.fillRect(0,70,W,70);ctx.fillRect(0,1275,W,54);ctx.font='900 38px Inter';ctx.fillStyle='#fff';const s='XAU/USD   ▼   ORO   ···   DÓLAR   ▲   TASAS   ···   ';const w=ctx.measureText(s).width;for(let x=-((t*140)%w);x<W;x+=w)ctx.fillText(s,x,1315);ctx.globalAlpha=.6+.4*Math.sin(t*6);ctx.beginPath();ctx.arc(70,105,20,0,7);ctx.fill();ctx.restore()};
  ST.panel=(x,y,w,h,col)=>{ctx.save();ctx.fillStyle='rgba(6,12,30,.95)';ctx.fillRect(x,y,w,h);ctx.fillStyle='#c9141e';ctx.fillRect(x,y,22,h);ctx.fillStyle=col;ctx.fillRect(x+22,y+h-9,w-22,9);ctx.restore()}}
if(ST.cardTxt){const _card=card;card=(t,a,y,h,col,l1,l2,sz)=>{const o=ST.txt;ST.txt=ST.cardTxt;_card(t,a,y,h,col,l1,l2,sz);ST.txt=o}}
function cover(){ST.bg(3)}
function draw(t){ST.bg(t);for(const [a,b,fn] of [[0,3.1,h0],...D.blocks.map((_,i)=>[i?3.05+7*i:3.1,10.05+7*i,blk(i,i?3.15+7*i:3.2)]),[SPEC.cta-2.95,SPEC.cta+.4,les]]){let al=fade(t,a,b);if(a==0&&t<.3)al=1;if(al>0)fn(t,al)}}
</script></body></html>"""
    html = html.replace('__SPEC__', J(SPEC)).replace('__ACC__', c.get('acc','#ffc83d')).replace('__STYLE__', J(c.get('style','base'))).replace('__DATA__', J({k:c[k] for k in ('hook','blocks','lesson','end','act','lh') if k in c}))
    open(c['page'] + '.html', 'w').write(html); print('ok', c['page'])

for c in json.load(open(sys.argv[1], encoding='utf-8')): build(c)
