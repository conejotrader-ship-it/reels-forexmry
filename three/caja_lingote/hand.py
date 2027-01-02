# Mano + antebrazo por SDF (cápsulas con unión suave) -> mallas para varias fases de agarre. Unidades: cm.
# Marco: el antebrazo sale hacia +x, los dedos hacia -x, palma hacia -y, pulgar en +z.
import numpy as np, json, sys
from skimage.measure import marching_cubes
K=int(sys.argv[1]) if len(sys.argv)>1 else 9; VX=.16
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);c,s=np.cos(a),np.sin(a);x,y,z=ax
    return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
lerp=lambda a,b,k:a+(b-a)*k
X0=np.array([-13,-8,-8.]);X1=np.array([30,5.5,8.])
ax=[np.arange(X0[i],X1[i],VX) for i in range(3)]
P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
def cone(a,b,ra,rb):
    a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;h=np.clip(((P-a)@d)/(d@d),0,1)
    return np.linalg.norm(P-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def ell(c,r,R=np.eye(3)):
    q=((P-np.array(c,np.float32))@R.astype(np.float32))/np.array(r,np.float32);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def build(g):
    # dedos: base(nudillo), yaw, longitudes, radios, flexiones (abierta, cerrada)
    F=[((-4.6,.35,2.6),.10,(4.3,2.6,2.1),(.92,.82,.74,.62),(.10,.15,.12),(.03,.05,.10)),
       ((-5.0,.55,.75),.02,(4.7,3.0,2.2),(.95,.85,.76,.64),(.08,.14,.10),(.03,.05,.10)),
       ((-4.7,.42,-1.05),-.07,(4.4,2.8,2.1),(.90,.80,.72,.60),(.10,.16,.12),(.03,.05,.10)),
       ((-4.0,.10,-2.65),-.18,(3.4,2.1,1.9),(.78,.70,.63,.53),(.12,.18,.14),(.02,.05,.10))]
    f=None;nails=[]
    for base,yaw,L,R,o,c in F:
        p=np.array(base,float);pit=0;seg=None;D=np.array([-1,0,0.])
        pts=[p.copy()]
        for j in range(3):
            pit+=lerp(o[j],c[j],g);d=np.array([-np.cos(pit)*np.cos(yaw),-np.sin(pit),np.sin(yaw)*np.cos(pit)])
            q=p+d*L[j];s=cone(p,q,R[j],R[j+1]);seg=s if seg is None else smin(seg,s,.28)
            seg=smin(seg,np.linalg.norm(P-(p+np.array([0,.12,0])).astype(np.float32),axis=-1)-R[j]*.97,.25) # articulación
            p=q;pts.append(q.copy())
        up=np.cross(np.array([0,0,1.]),d);up=up if up[1]>0 or pit>1.4 else -up
        n=np.array([-np.sin(pit)*np.cos(yaw),np.cos(pit),0]);n/=np.linalg.norm(n)
        nails.append((q-d*.42+n*R[3]*.72,d,n,R[3]))
        f=seg if f is None else np.minimum(f,seg)
    # palma
    m=None
    for (b,*_ ) in F:
        s=cone((b[0]+.2,b[1]-.25,b[2]),(3.6,0-.1,b[2]*.55),1.12,1.45);m=s if m is None else smin(m,s,.9)
    m=smin(m,ell((-.5,-.55,.2),(4.6,1.35,3.5)),.8)
    f=smin(f,m,.55)
    # pulgar
    u=lambda v:np.array(v,float)/np.linalg.norm(v)
    a=np.array([1.6,-.8,2.3]);d1=u(lerp(np.array([-.66,-.28,.62]),np.array([-.62,-.74,.16]),g));d2=u(lerp(np.array([-.86,-.28,.25]),np.array([-.95,-.2,-.24]),g));d3=u(lerp(np.array([-.95,-.25,.05]),np.array([-.97,.02,-.2]),g))
    b=a+d1*4.2;c=b+d2*3.1;e=c+d3*2.3
    th=smin(smin(cone(a,b,1.55,1.05),cone(b,c,1.05,.92),.35),cone(c,e,.95,.72),.3)
    f=smin(f,th,1.0)
    n=lerp(np.array([0,.2,.97]),np.array([0,-.95,.3]),g);n-=d3*(n@d3);n/=np.linalg.norm(n);nails.append((e-d3*.45+n*.56,d3,n,.74))
    # muñeca y antebrazo (elíptico)
    q=P.copy();q[...,1]*=1.28
    def co(a,b,ra,rb):
        a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;h=np.clip(((q-a)@d)/(d@d),0,1);return (np.linalg.norm(q-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h))*.85
    arm=smin(co((3,0,0),(9,.1,0),2.75,2.75),co((9,.1,0),(34,1,0),2.75,4.1),.8)
    f=smin(f,arm,1.3)
    f=smin(f,ell((7.2,.95,-2.0),(.9,.8,.8)),.6) # hueso de la muñeca
    # tendones y pliegues suaves
    for (b,*_ ) in F[:3]: f=smin(f,cone((b[0]+.3,b[1]+.68,b[2]),(3.4,1.35,b[2]*.4),.28,.2),.5)
    return f,nails
out={};blob=b''
def add(name,v,n,t):
    global blob
    r={}
    for k,x in (('p',v.astype('<f4')),('n',n.astype('<f4')),('i',t.astype('<u4'))): r[k]=[len(blob),x.size];blob+=x.tobytes()
    out[name]=r
for k in range(K):
    f,nails=build(k/(K-1));v,t,n,_=marching_cubes(f,0,spacing=(VX,)*3);v=v+X0
    # normales por gradiente
    G=np.stack(np.gradient(f,VX),-1);idx=np.clip(np.round((v-X0)/VX).astype(int),0,np.array(f.shape)-1)
    from scipy.ndimage import map_coordinates as mc
    co=((v-X0)/VX).T;nn=np.stack([mc(G[...,i],co,order=1) for i in range(3)],-1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    add(f'h{k}',v,nn,t[:,::-1].ravel());out[f'h{k}']['nails']=[[x.tolist() if hasattr(x,'tolist') else x for x in q] for q in nails];print(k,len(v))
out['K']=K
open('hand.bin','wb').write(blob);json.dump(out,open('hand.json','w'))
