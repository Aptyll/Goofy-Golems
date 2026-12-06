import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
random.seed(11); np.random.seed(11)
W,H=1200,1500; SS=2
LIGHT=np.array([-0.6,-0.75,0.42]); LIGHT/=np.linalg.norm(LIGHT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)

def hexc(c): return np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32)/255
def ramp(stops,t):
    t=np.clip(t,0,1); out=np.zeros(t.shape+(3,),np.float32)
    ts=[s[0] for s in stops]; cs=[hexc(s[1]) for s in stops]
    for i in range(len(stops)-1):
        m=(t>=ts[i])&(t<=ts[i+1]); f=((t-ts[i])/(ts[i+1]-ts[i]))[m][:,None]
        out[m]=cs[i]*(1-f)+cs[i+1]*f
    return out
STONE=[(0,'#17131f'),(0.25,'#29243a'),(0.45,'#3b3650'),(0.62,'#4f4a63'),(0.78,'#686378'),(0.9,'#858096'),(1,'#a7a3b8')]

def mask_poly(pts,blur=0):
    im=Image.new('L',(W*SS,H*SS),0); ImageDraw.Draw(im).polygon([(x*SS,y*SS) for x,y in pts],fill=255)
    im=im.resize((W,H),Image.LANCZOS)
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(im,np.float32)/255

def chaikin(pts,it=2,k=0.22):
    for _ in range(it):
        out=[]
        for i in range(len(pts)):
            p,q=pts[i],pts[(i+1)%len(pts)]
            out+= [(p[0]*(1-k)+q[0]*k,p[1]*(1-k)+q[1]*k),(p[0]*k+q[0]*(1-k),p[1]*k+q[1]*(1-k))]
        pts=out
    return pts

def boulder_raw(cx,cy,rx,ry,rot=0,n=6,jit=0.16):
    a0=random.uniform(0,6.28); pts=[]
    for i in range(n):
        a=a0+i*2*math.pi/n+random.uniform(-0.22,0.22)
        r=1+random.uniform(-jit,jit)
        x,y=math.cos(a)*rx*r,math.sin(a)*ry*r
        c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        pts.append((cx+x*c-y*s,cy+x*s+y*c))
    return pts
def boulder_pts(cx,cy,rx,ry,rot=0,n=7,jit=0.16,rnd=2):
    a0=random.uniform(0,6.28); pts=[]
    for i in range(n):
        a=a0+i*2*math.pi/n+random.uniform(-0.25,0.25)
        r=1+random.uniform(-jit,jit)
        x,y=math.cos(a)*rx*r,math.sin(a)*ry*r
        c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        pts.append((cx+x*c-y*s,cy+x*s+y*c))
    return chaikin(pts,rnd,0.16)

# glow sources (x,y,strength,radius)
SRC=[]
def heat():
    h=np.zeros((H,W),np.float32)
    for x,y,s,r in SRC: h+=s*np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)**1.8
    return np.clip(h,0,1)
def src_vec():
    # direction to strongest source weighted, for bounce light
    vx=np.zeros((H,W),np.float32); vy=np.zeros((H,W),np.float32); w=np.zeros((H,W),np.float32)
    for x,y,s,r in SRC:
        d=np.hypot(xx-x,yy-y)+1e-3; k=s*np.clip(1-d/r,0,1)**1.5
        vx+=k*(x-xx)/d; vy+=k*(y-yy)/d; w+=k
    return vx,vy,np.clip(w,0,1)

canvas=np.zeros((H,W,3),np.float32)
# background
bgv=np.clip(1-np.hypot((xx-600)/900,(yy-560)/1100),0,1)
canvas[:]=(hexc('#bdbac3')*(1-bgv[...,None])+hexc('#e6e4e8')*bgv[...,None])
body=np.zeros((H,W),np.float32)     # union of everything stone
crys=np.zeros((H,W),np.float32)
OWN=np.full((H,W),-9,np.int32)
glow=np.zeros((H,W,3),np.float32)   # additive, applied after painting
over=np.zeros((H,W,4),np.float32)   # crisp overlay after painting

def comp(col,a):
    global canvas
    canvas=canvas*(1-a[...,None])+col*a[...,None]

BOULDERS=[]
def B(cx,cy,rx,ry,rot=0,n=7,tone=0.0,purple=0.0,jit=0.16,layer=0):
    raw=boulder_raw(cx,cy,rx,ry,rot,n,jit)
    BOULDERS.append(dict(raw=raw,pts=chaikin(raw,1,0.12),tone=tone,purple=purple,layer=layer,c=(cx,cy),r=min(rx,ry)))

exec(open('layout.py').read())

H_=None
def draw_underlayer(masks):
    u=np.clip(sum(masks),0,1)
    u=np.asarray(Image.fromarray((u*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)),np.float32)/255
    u=np.asarray(Image.fromarray((u*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)),np.float32)/255
    base=np.zeros((H,W,3),np.float32)+hexc('#251339')
    # mottled dark bubbles like the reference cracks
    sp=np.zeros((H,W),np.float32)
    for _ in range(2600):
        x,y=random.uniform(0,W),random.uniform(0,H); r=random.uniform(3,9)
        if u[int(min(H-1,y)),int(min(W-1,x))]<0.5: continue
        x0,x1,y0,y1=int(max(0,x-r-2)),int(min(W,x+r+2)),int(max(0,y-r-2)),int(min(H,y+r+2))
        d=np.hypot(xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y)
        sp[y0:y1,x0:x1]=np.maximum(sp[y0:y1,x0:x1],np.clip((r-d)/1.5,0,1)*random.uniform(0.4,1))
    base=base*(1-sp[...,None]*0.55)+hexc('#3d1d63')*0.0
    ht=heat()
    base=base*(1-ht[...,None])+ (hexc('#6a2fc4')*(1-ht[...,None]*0.4)+hexc('#c79bff')*ht[...,None]*0.4)*ht[...,None]
    comp(base,u)
    return u

BIGN=None
def shade_boulder(b,shadow=True):
    global canvas
    pts=b['pts']; xs_=[p[0] for p in pts]; ys_=[p[1] for p in pts]
    pad=24
    y0,y1,x0,x1,m=mask_local(pts,pad)
    sub=(slice(y0,y1),slice(x0,x1)); X,Y=xx[sub],yy[sub]
    if shadow:
        sh=np.roll(np.roll(m,10,0),6,1); sh=ndi.gaussian_filter(sh,7)
        canvas[sub]=canvas[sub]*(1-0.45*sh[...,None]*body[sub][...,None])
    mort=ndi.grey_dilation(m,size=(13,13)); mort=np.clip(mort-m,0,1)
    mc=np.zeros(m.shape+(3,),np.float32)+hexc('#2b1446')
    hh=HEAT[sub][...,None]
    mc=mc*(1-hh)+hexc('#8a4ce6')*hh
    canvas[sub]=canvas[sub]*(1-mort[...,None]*0.95)+mc*mort[...,None]*0.95
    raw=b['raw']; n=len(raw)
    cx=sum(p[0] for p in raw)/n; cy=sum(p[1] for p in raw)/n
    hs=[]
    for i in range(n):
        p,q=raw[i],raw[(i+1)%n]; ex,ey=q[0]-p[0],q[1]-p[1]; L=math.hypot(ex,ey)
        nx,ny=-ey/L,ex/L
        if (cx-p[0])*nx+(cy-p[1])*ny<0: nx,ny=-nx,-ny
        sl=random.uniform(0.6,1.6)
        hs.append(((X-p[0])*nx+(Y-p[1])*ny)*sl)
    h=np.min(np.stack(hs),0)
    Ht=b['r']*random.uniform(0.4,0.6)
    ang=random.uniform(0,6.28); tl=random.uniform(0.05,0.2)
    top=Ht+((X-cx)*math.cos(ang)+(Y-cy)*math.sin(ang))*tl
    if b['r']>55:   # crease: a second top plane
        ang2=ang+random.uniform(1.2,2.0); tl2=random.uniform(0.12,0.3)
        off=random.uniform(-0.3,0.3)*b['r']
        top=np.minimum(top,Ht*0.95+((X-cx)*math.cos(ang2)+(Y-cy)*math.sin(ang2)-off)*tl2+Ht*0.1)
    h=np.minimum(h,top)
    h=ndi.gaussian_filter(h,0.9)
    gy,gx=np.gradient(h)
    nrm=np.dstack([-gx,-gy,np.ones_like(h)]); nrm/=np.linalg.norm(nrm,axis=2,keepdims=True)
    lam=np.clip((nrm*LIGHT).sum(2),0,1)
    big=BIGN[sub]
    v=0.06+0.86*lam+0.2*big
    v+=b['tone']+random.uniform(-0.04,0.04)
    v-=np.clip((Y-650)/1100,0,1)*0.18
    ins=np.nonzero(m>0.5)
    for _ in range(int(len(ins[0])/700)+2):
        i=random.randrange(len(ins[0])); y,x=ins[0][i],ins[1][i]; r=random.uniform(5,16)
        dd=np.hypot(X-X[y,x],(Y-Y[y,x])*random.uniform(1,1.5))
        v+=np.clip((r-dd)/3,0,1)*random.choice([-0.05,-0.035,0.035,0.05])
    col=ramp(STONE,v)
    d=np.clip(h/4,0,1)
    rim=np.clip(nrm[...,0]*1.2-nrm[...,1]*0.3,0,1)**1.5*np.clip(1-h/14,0,1)
    col=col*(1-rim[...,None]*0.45)+hexc('#7fb0ff')*rim[...,None]*0.45
    vx,vy,w=[a[sub] for a in SV]
    vn=np.hypot(vx,vy)+1e-4
    face=np.clip((nrm[...,0]*vx+nrm[...,1]*vy)/vn,0,1)*w
    col=col*(1-face[...,None]*0.75)+hexc('#a46cff')*face[...,None]*0.75
    if b['purple']>0:
        pt=np.clip((Y-cy)/(b['r']*1.2)*0.5+0.5,0,1)*b['purple']
        col=col*(1-pt[...,None])+hexc('#7d4be0')*pt[...,None]
    edge=np.clip(1-h/3.0,0,1)
    col=col*(1-0.35*edge[...,None])+hexc('#2b1446')*0.2*edge[...,None]
    canvas[sub]=canvas[sub]*(1-m[...,None])+col*m[...,None]
    o=OWN[sub]; o[m>0.5]=-1

exec(open('crystals.py').read())
exec(open('compose.py').read())
