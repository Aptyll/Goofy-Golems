def mask_local(pts,pad=4):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    x0,y0=int(max(0,min(xs)-pad)),int(max(0,min(ys)-pad)); x1,y1=int(min(W,max(xs)+pad)),int(min(H,max(ys)+pad))
    if x1<=x0 or y1<=y0: return None
    im=Image.new('L',((x1-x0)*SS,(y1-y0)*SS),0)
    ImageDraw.Draw(im).polygon([((x-x0)*SS,(y-y0)*SS) for x,y in pts],fill=255)
    a=np.asarray(im.resize((x1-x0,y1-y0),Image.LANCZOS),np.float32)/255
    return (y0,y1,x0,x1,a)

def comp_local(ml,col,alpha=1.0,target='canvas'):
    if ml is None: return
    y0,y1,x0,x1,a=ml; a=a*alpha
    if target=='canvas':
        canvas[y0:y1,x0:x1]=canvas[y0:y1,x0:x1]*(1-a[...,None])+col[y0:y1,x0:x1]*a[...,None] if col.ndim==3 and col.shape[0]==H else canvas[y0:y1,x0:x1]*(1-a[...,None])+col*a[...,None]
    elif target=='over':
        c=col[y0:y1,x0:x1] if (col.ndim==3 and col.shape[0]==H) else np.broadcast_to(col,(y1-y0,x1-x0,3))
        o=over[y0:y1,x0:x1]
        o[...,:3]=o[...,:3]*(1-a[...,None])+c*a[...,None]; o[...,3]=o[...,3]*(1-a)+a

def lin_grad(p0,p1,c0,c1,c2=None):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L2=dx*dx+dy*dy
    t=np.clip(((xx-p0[0])*dx+(yy-p0[1])*dy)/L2,0,1)
    if c2 is None: return hexc(c0)*(1-t[...,None])+hexc(c1)*t[...,None]
    t2=t[...,None]
    return np.where(t2<0.55,hexc(c0)*(1-t2/0.55)+hexc(c1)*(t2/0.55),hexc(c1)*(1-(t2-0.55)/0.45)+hexc(c2)*((t2-0.55)/0.45))

CRYS=[]
def crystal(bx,by,ang,length,width,bright=1.0,glowk=1.0):
    d=(math.cos(ang),math.sin(ang)); p=(-d[1],d[0])
    def P(a,b): return (bx+d[0]*a+p[0]*b, by+d[1]*a+p[1]*b)
    w=width; sk=random.uniform(-0.2,0.2)
    BL,BR=P(0,-w),P(0,w)
    SL,SR=P(length*random.uniform(0.6,0.72),-w*0.95),P(length*random.uniform(0.64,0.76),w*0.9)
    T=P(length,w*sk)
    C0,C1=P(0,w*(0.08+sk*0.5)),P(length*0.78,w*(0.12+sk*0.6))
    left_lit=(-p[0]*LIGHT[0]-p[1]*LIGHT[1])>0
    cid=len(CRYS)
    b0,t0=P(0,0),P(length,0)
    # local gradient computation only inside bbox: compute full but cheap enough via lin_grad on bbox
    outline=[BL,SL,T,SR,BR]
    ml_all=mask_local(outline,6)
    if ml_all is None: return
    y0,y1,x0,x1,_=ml_all
    sub=(slice(y0,y1),slice(x0,x1))
    X,Y=xx[sub],yy[sub]
    dx,dy=t0[0]-b0[0],t0[1]-b0[1]; L2=dx*dx+dy*dy
    t=np.clip(((X-b0[0])*dx+(Y-b0[1])*dy)/L2,0,1)[...,None]
    def g3(c0,c1,c2):
        c0,c1,c2=hexc(c0),hexc(c1),hexc(c2)
        return np.where(t<0.5,c0*(1-t/0.5)+c1*(t/0.5),c1*(1-(t-0.5)/0.5)+c2*((t-0.5)/0.5))
    lit=g3('#5536d8','#8460ff','#c4a6ff'); shd=g3('#20137e','#3f2cc4','#6f55f2')
    faces=[([BL,SL,T,C1,C0], lit if left_lit else shd),([C0,C1,T,SR,BR], shd if left_lit else lit)]
    OA=ml_all[4]
    def put(pts,col,alpha=1.0,clip=False):
        ml=mask_local(pts,4)
        if ml is None: return
        yy0,yy1,xx0,xx1,a=ml
        if clip:
            iy0,iy1,ix0,ix1=max(yy0,y0),min(yy1,y1),max(xx0,x0),min(xx1,x1)
            if iy1<=iy0 or ix1<=ix0: return
            a=a[iy0-yy0:iy1-yy0, ix0-xx0:ix1-xx0]*OA[iy0-y0:iy1-y0, ix0-x0:ix1-x0]
            yy0,yy1,xx0,xx1=iy0,iy1,ix0,ix1
        # map to sub coords
        Ya,Xa=slice(yy0,yy1),slice(xx0,xx1)
        c=col[yy0-y0:yy1-y0, xx0-x0:xx1-x0] if col.ndim==3 else col
        a=a*alpha
        canvas[Ya,Xa]=canvas[Ya,Xa]*(1-a[...,None])+c*a[...,None]
        crys[Ya,Xa]=np.maximum(crys[Ya,Xa],a)
        o=OWN[Ya,Xa]; o[a>0.5]=cid
    for pts,col in faces: put(pts,col)
    # outer edge bands: brighter on the lit side, deeper on the shadow side
    bandL=[BL,SL,P(length*0.7,-w*0.5),P(0,-w*0.55)]; bandR=[BR,SR,P(length*0.72,w*0.48),P(0,w*0.52)]
    put(bandL if left_lit else bandR, g3('#7a5cff','#a98cff','#e6dcff'),0.75,clip=True)
    put(bandR if left_lit else bandL, g3('#120a48','#24188a','#4a38c8'),0.7,clip=True)
    # iridescent painted patches
    for _ in range(random.randint(3,6)):
        a0=random.uniform(0.02,0.55)*length; a1=a0+random.uniform(0.2,0.45)*length
        bb=random.uniform(-0.85,0.85)*w; bw=random.uniform(0.08,0.2)*w
        colr=random.choice(['#5ad8ff','#ff78d8','#8f7dff','#4d6cff','#c05cff','#ffffff'])
        q=chaikin([P(a0,bb),P((a0+a1)/2,bb+bw),P(a1,bb+bw*0.2),P((a0+a1)/2,bb-bw*0.5)],1,0.25)
        put(q,hexc(colr),random.uniform(0.25,0.55),clip=True)
    # tip facet + lit edge highlight goes to crisp overlay
    side=-1 if left_lit else 1
    TF=[SL,T,C1] if left_lit else [C1,T,SR]
    put(TF,hexc('#efe7ff'),0.45,clip=True)
    spec=[P(length*0.15,side*w*0.86),P(length*0.65,side*w*0.82),P(length*0.97,side*w*0.1+w*sk*0.85),P(length*0.62,side*w*0.6)]
    CRYS.append(dict(spec=spec,ridge=[C0,C1,T],outline=outline,glow=(b0,t0,w,bright*glowk)))
    return outline

def nubs(cx,cy,rx,ry,n,ang=-math.pi/2,lmin=14,lmax=34,spread=1.0):
    for _ in range(n):
        a=random.uniform(0,2*math.pi); r=math.sqrt(random.random())
        crystal(cx+math.cos(a)*rx*r,cy+math.sin(a)*ry*r,ang+random.uniform(-spread,spread),random.uniform(lmin,lmax),random.uniform(5,10),glowk=0.4)

def cluster(cx,cy,ang,spread,n,lmin,lmax,wmin,wmax,jit=14,bright=1.0):
    items=[]
    for i in range(n):
        t=(i/(n-1)-0.5) if n>1 else 0
        a=ang+t*spread+random.uniform(-0.12,0.12)
        ln=random.uniform(lmin,lmax)*(1-0.5*abs(t)*1.3)
        items.append((ln,a,t))
    items.sort(key=lambda x:-x[0]+random.uniform(-40,40))
    for ln,a,t in items:
        bx=cx+math.cos(ang+math.pi/2)*t*jit*4+random.uniform(-jit,jit)
        by=cy+math.sin(ang+math.pi/2)*t*jit*4+random.uniform(-jit*0.5,jit*0.5)
        crystal(bx,by,a,ln,random.uniform(wmin,wmax)*(ln/lmax)**0.35,bright=bright)

def finish_crystals():
    # glow map + crisp overlay
    for c in CRYS:
        b0,t0,w,k=c['glow']
        ml=mask_local(c['outline'],0)
        if ml is None: continue
        y0,y1,x0,x1,a=ml
        g=np.zeros((H,W),np.float32); g[y0:y1,x0:x1]=a
        glow_acc[:]+=g*k
    for i,c in enumerate(CRYS):
        ml=mask_local(c['spec'],2)
        if ml is None: continue
        y0,y1,x0,x1,a=ml
        vis=(OWN[y0:y1,x0:x1]==i).astype(np.float32)
        comp_local((y0,y1,x0,x1,a*vis),hexc('#ffffff'),0.8,'over')
    for c in []:
        o=c['outline']
        im=Image.new('L',(W,H),0); dr=ImageDraw.Draw(im)
        dr.line(o+[o[0]],fill=255,width=2)
        a=np.asarray(im,np.float32)/255*0.35
        o_=over; o_[...,:3]=o_[...,:3]*(1-a[...,None])+hexc('#1b0f52')*a[...,None]; o_[...,3]=np.maximum(o_[...,3],a)
        im=Image.new('L',(W,H),0); ImageDraw.Draw(im).line(c['ridge'],fill=255,width=1)
        a=np.asarray(im,np.float32)/255*0.55
        o_[...,:3]=o_[...,:3]*(1-a[...,None])+hexc('#f0e8ff')*a[...,None]; o_[...,3]=np.maximum(o_[...,3],a)
glow_acc=np.zeros((H,W),np.float32)
