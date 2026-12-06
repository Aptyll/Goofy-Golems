import numpy as np, math, random, sys, time
from PIL import Image
from scipy import ndimage as ndi
random.seed(5); np.random.seed(5)
T=np.asarray(Image.open('target.png'),np.float32)/255
H,W,_=T.shape
body=np.load('body.npy'); over=np.load('over.npy'); glow=np.load('glow.npy')
zone=ndi.grey_dilation((body>0.3).astype(np.float32),size=(3,3))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)

def lum(a): return a[...,0]*0.3+a[...,1]*0.59+a[...,2]*0.11

inner=ndi.grey_dilation((body>0.3).astype(np.float32),size=(5,5))
inner=ndi.gaussian_filter(inner,1.5)
C=ndi.gaussian_filter(T,(14,14,0))   # underpainting inside the figure only
C=C*inner[...,None]+T*(1-inner[...,None])
bristles=[ndi.gaussian_filter1d(np.random.rand(64).astype(np.float32),1.5) for _ in range(40)]
bristles=[ (b-b.min())/(b.max()-b.min()+1e-6) for b in bristles]

def orient_field(ref,sig):
    L=lum(ref); gy,gx=np.gradient(L)
    Jxx=ndi.gaussian_filter(gx*gx,sig); Jyy=ndi.gaussian_filter(gy*gy,sig); Jxy=ndi.gaussian_filter(gx*gy,sig)
    th=0.5*np.arctan2(2*Jxy,Jxx-Jyy)+math.pi/2
    coh=np.sqrt((Jxx-Jyy)**2+4*Jxy**2)/(Jxx+Jyy+1e-6)
    return th,coh

def stroke(C,pts,R,col,op):
    pts=np.array(pts,np.float32)
    x0=int(max(0,pts[:,0].min()-R-2)); x1=int(min(W,pts[:,0].max()+R+3))
    y0=int(max(0,pts[:,1].min()-R-2)); y1=int(min(H,pts[:,1].max()+R+3))
    if x1<=x0 or y1<=y0: return
    X=xx[y0:y1,x0:x1]; Y=yy[y0:y1,x0:x1]
    best=np.full(X.shape,1e9,np.float32); across=np.zeros(X.shape,np.float32); along=np.zeros(X.shape,np.float32)
    total=0.0; seglen=[]
    for i in range(len(pts)-1):
        seglen.append(float(np.hypot(*(pts[i+1]-pts[i]))))
    Ltot=sum(seglen)+1e-3; acc=0
    if len(pts)==1:
        best=np.hypot(X-pts[0,0],Y-pts[0,1]); across=(X-pts[0,0])/R; along[:]=0.5
    for i in range(len(pts)-1):
        p,q=pts[i],pts[i+1]; d=q-p; l2=float((d*d).sum())+1e-6
        t=np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1])/l2,0,1)
        px=p[0]+t*d[0]; py=p[1]+t*d[1]
        dist=np.hypot(X-px,Y-py)
        sgn=np.sign((X-p[0])*d[1]-(Y-p[1])*d[0])
        m=dist<best
        best=np.where(m,dist,best); across=np.where(m,sgn*dist/R,across); along=np.where(m,(acc+t*seglen[i])/Ltot,along)
        acc+=seglen[i]
    br=random.choice(bristles)
    idx=np.clip(((across+1)*0.5*63).astype(int),0,63)
    a=np.clip((R-best)/(R*0.35),0,1)
    a*= (0.62+0.38*br[idx])
    taper=np.clip(np.minimum(along,1-along)*Ltot/(R*0.8)+0.35,0,1)
    a*=taper*op
    C[y0:y1,x0:x1]=C[y0:y1,x0:x1]*(1-a[...,None])+col*a[...,None]

def layer(C,R,thresh,maxlen,minlen=2,jitter=0.025):
    ref=ndi.gaussian_filter(T,(R*0.45,R*0.45,0))
    th,coh=orient_field(ref,max(3,R*0.6))
    default=-0.85
    D=np.abs(C-ref).sum(2)
    starts=[]
    g=max(2,int(R*0.9))
    for y in range(0,H,g):
        for x in range(0,W,g):
            if zone[min(H-1,y+g//2),min(W-1,x+g//2)]<0.5: continue
            blk=D[y:y+g,x:x+g]
            if blk.mean()>thresh:
                iy,ix=np.unravel_index(np.argmax(blk),blk.shape)
                starts.append((x+ix,y+iy))
    random.shuffle(starts)
    for (x,y) in starts:
        col=ref[y,x]+np.random.uniform(-jitter,jitter,3).astype(np.float32)
        pts=[(x,y)]; cx,cy=float(x),float(y)
        a=th[y,x] if coh[y,x]>0.15 else default+random.uniform(-0.3,0.3)
        if random.random()<0.5: a+=math.pi
        lastdx,lastdy=math.cos(a),math.sin(a)
        for k in range(maxlen):
            ix,iy=int(cx),int(cy)
            if not(0<=ix<W and 0<=iy<H): break
            if k>=minlen and np.abs(ref[iy,ix]-col).sum()>np.abs(C[iy,ix]-col).sum()+0.02: break
            if k>=minlen and np.abs(ref[iy,ix]-col).sum()>0.22: break
            aa=th[iy,ix] if coh[iy,ix]>0.15 else default
            dx,dy=math.cos(aa),math.sin(aa)
            if dx*lastdx+dy*lastdy<0: dx,dy=-dx,-dy
            dx,dy=0.65*dx+0.35*lastdx,0.65*dy+0.35*lastdy
            n=math.hypot(dx,dy)+1e-6; dx,dy=dx/n,dy/n
            cx+=dx*R*0.8; cy+=dy*R*0.8; pts.append((cx,cy)); lastdx,lastdy=dx,dy
        stroke(C,pts,R*random.uniform(0.85,1.1),np.clip(col,0,1),random.uniform(0.8,0.95))
    return len(starts)

t0=time.time()
for R,th_,ml in ((22,0.06,8),(12,0.07,10),(7,0.08,10),(4,0.10,8),(2.2,0.14,6)):
    n=layer(C,R,th_,ml)
    print(R,n,round(time.time()-t0,1),flush=True)
np.save('painted.npy',C)
