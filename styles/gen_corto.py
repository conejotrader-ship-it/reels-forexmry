#!/usr/bin/env python3
"""Plantilla corta de 30 s. Uso: python3 gen_corto.py <spec.json>  (ver content_corto_442.json).
Tiempos: gancho 0-3, bloques 3-10, 10-17, 17-24, lección 24-27, tarjeta del robot 27-30."""
import sys, json, os
c = json.load(open(sys.argv[1], encoding='utf-8'))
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
  D.hook.forEach((s,i)=>T(s,0,-200+i*200,{font:`900 ${fz(s,170,960)}px Inter`,fill:i==1?ACC:'#fff',stroke:'rgba(0,0,0,.85)',lw:16}));ctx.restore()}
function blk(i,a){return (t,al)=>{const b=D.blocks[i];ctx.save();ctx.globalAlpha=al;Lb(b.h,540,230,fz(b.h,60,940),C[1],1);bigNum(t,a,540,500,b.big,fz(b.big,260,940),C[0]);
  Lb(b.sub,540,690,fz(b.sub,46,960),'#fff',eout(prog(t,a+.4,a+.9)));b.cards.forEach((s,j)=>card(t,a+1.3+j*1.2,800+j*170,140,C[j%3],s,null,fz(s,44,880)));ctx.restore()}}
function les(t,al){ctx.save();ctx.globalAlpha=al;Lb('PARA TU ROBOT',540,430,60,C[1],1);D.lesson.forEach((s,i)=>Lb(s,540,640+i*160,fz(s,130,940),i?C[0]:'#fff',1));ctx.restore()}
const _cta=ctaCard;ctaCard=(t,st)=>{_cta(t,st);const k=eout(prog(t,27,27.5));if(k>0)T('www.trustgoldmry.com',540,1430,{font:'900 46px Inter',fill:'#fff',a:k,stroke:'rgba(0,0,0,.8)'})};
function cover(){ST.bg(3)}
function draw(t){drawBlocks(t,[[0,3.1,h0],[3.1,10.05,blk(0,3.2)],[10.05,17.05,blk(1,10.15)],[17.05,24.05,blk(2,17.15)],[24.05,27.4,les]])}
</script></body></html>"""
html = html.replace('__SPEC__', J(SPEC)).replace('__ACC__', c.get('acc','#ffc83d')).replace('__DATA__', J({k:c[k] for k in ('hook','blocks','lesson')}))
open(c['page'] + '.html', 'w').write(html); print('ok', c['page'])
