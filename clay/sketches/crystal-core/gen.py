import random, math, sys
from shapely.geometry import Polygon, Point, LineString, MultiPoint, MultiPolygon, GeometryCollection
from shapely.ops import voronoi_diagram, split, unary_union
from shapely.geometry.polygon import orient
from shapely import affinity

random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 7)
W,H = 1200,1500
LIGHT = (-0.55,-0.83)
L = math.hypot(*LIGHT); LIGHT=(LIGHT[0]/L, LIGHT[1]/L)

def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def rgb(t): return '#%02x%02x%02x'%tuple(max(0,min(255,int(round(v)))) for v in t)
def mix(a,b,t): a,b=hx(a),hx(b); return rgb([a[i]+(b[i]-a[i])*t for i in range(3)])
def ramp(stops,t):
    t=max(0,min(1,t))
    for (t0,c0),(t1,c1) in zip(stops,stops[1:]):
        if t<=t1: return mix(c0,c1,(t-t0)/(t1-t0) if t1>t0 else 0)
    return stops[-1][1]
STONE=[(0,'#1d1a26'),(0.3,'#302c3b'),(0.55,'#46424f'),(0.75,'#5d5967'),(0.9,'#7a7684'),(1,'#9592a0')]

def pts(g):
    return ' '.join('%.1f,%.1f'%p for p in list(g.exterior.coords)[:-1])
def polys(g):
    if g.is_empty: return []
    if isinstance(g,Polygon): return [g]
    out=[]
    for x in getattr(g,'geoms',[]): out+=polys(x)
    return out

defs=[]; L_back=[]; L_body=[]; L_front=[]; L_fx=[]
gid=[0]
def nid(p='g'):
    gid[0]+=1; return '%s%d'%(p,gid[0])

# glow sources (for rim light and seam heat)
SOURCES=[]
def heat(x,y):
    h=0
    for sx,sy,s,r in SOURCES:
        d=math.hypot(x-sx,y-sy); h+=s*max(0,1-d/r)**1.6
    return min(1,h)

def poisson(poly,mind,n_try=5000,sy=1.0,var=0.35):
    minx,miny,maxx,maxy=poly.bounds; out=[]
    for _ in range(n_try):
        p=(random.uniform(minx,maxx),random.uniform(miny,maxy))
        if not poly.contains(Point(p)): continue
        m=mind*(1+random.uniform(-var,var))
        if all(math.hypot(p[0]-q[0],(p[1]-q[1])*sy)>=m for q in out): out.append(p)
    return out

def shade_value(cx,cy,part):
    pc=part.centroid; minx,miny,maxx,maxy=part.bounds
    r=max(maxx-minx,maxy-miny)/2
    nx,ny=(cx-pc.x)/r,(cy-pc.y)/r
    v=0.6+0.5*(nx*LIGHT[0]+ny*LIGHT[1])
    v-= max(0,(cy-700)/900)*0.22   # lower body darker
    return v

def src_dir(mx,my):
    best=None
    for sx,sy,s_,rr in SOURCES:
        d=math.hypot(mx-sx,my-sy)
        if d<rr:
            k=s_*(1-d/rr)**1.3
            if best is None or k>best[0]: best=(k,(sx-mx)/max(d,1),(sy-my)/max(d,1))
    return best

def mottle(f,fv,out,n):
    for _ in range(n):
        r=random.uniform(6,16)*min(1.6,math.sqrt(f.area)/45+0.5)
        e=affinity.scale(Point(random.uniform(*f.bounds[0::2]),random.uniform(*f.bounds[1::2])).buffer(r,resolution=5),1.0,random.uniform(0.55,1.0))
        e=affinity.rotate(e,random.uniform(0,180)).intersection(f)
        for ep in polys(e):
            if ep.area<10: continue
            mc=ramp(STONE,fv+random.choice([-0.08,-0.05,0.05,0.07]))
            out.append('<polygon points="%s" fill="%s" opacity="0.6"/>'%(pts(ep),mc))

def P2(q): return ' '.join('%.1f,%.1f'%x for x in q)

def plate_svg(cell,part,dark=0.0,detail=1.0,base_shift=0.0):
    out=[]
    c=cell.centroid
    v=shade_value(c.x,c.y,part)+random.uniform(-0.06,0.06)-dark+base_shift
    co=list(orient(cell,1.0).exterior.coords)[:-1]
    sz=math.sqrt(cell.area)
    f=max(0.45,1-min(0.42,22/sz*1.0)) if sz>0 else 0.6
    f=min(f,0.8)
    shift=sz*0.07
    inner=[(c.x+(x-c.x)*f+LIGHT[0]*shift, c.y+(y-c.y)*f+LIGHT[1]*shift) for x,y in co]
    n=len(co)
    for i in range(n):
        p0,p1=co[i],co[(i+1)%n]; q0,q1=inner[i],inner[(i+1)%n]
        ex,ey=p1[0]-p0[0],p1[1]-p0[1]; ln_=math.hypot(ex,ey) or 1
        nx,ny=ey/ln_,-ex/ln_
        mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2
        if cell.contains(Point(mx+nx*1.5,my+ny*1.5)): nx,ny=-nx,-ny
        dl=nx*LIGHT[0]+ny*LIGHT[1]
        fv=v-0.06+0.36*dl-(0.1 if ny>0.5 else 0)
        col=ramp(STONE,fv)
        sd=src_dir(mx,my)
        if sd:
            k,dx,dy=sd; dd=nx*dx+ny*dy
            if dd>0: col=mix(col,'#9d6bff',min(0.85,k*dd*1.4))
        out.append('<polygon points="%s" fill="%s"/>'%(P2((p0,p1,q1,q0)),col))
        if dl>0.45:
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.4" opacity="%.2f"/>'%(*p0,*p1,ramp(STONE,v+0.45),0.55*dl))
    top=Polygon(inner)
    if not top.is_valid: top=top.buffer(0)
    top=max(polys(top),key=lambda p:p.area,default=None)
    if top is None: return out
    hz=heat(c.x,c.y)
    ang=math.atan2(LIGHT[1],LIGHT[0])+math.pi/2+random.uniform(-0.8,0.8)
    tc=top.centroid; R=600
    ln=LineString([(tc.x-math.cos(ang)*R+random.uniform(-6,6),tc.y-math.sin(ang)*R),(tc.x+math.cos(ang)*R,tc.y+math.sin(ang)*R)])
    faces=polys(split(top,ln)) if top.area>1800 and random.random()<0.85*detail else [top]
    for fp in faces:
        fc=fp.centroid
        d=((fc.x-tc.x)*LIGHT[0]+(fc.y-tc.y)*LIGHT[1])/max(1,math.sqrt(top.area))
        fv=v+0.1+1.1*d
        col=mix(ramp(STONE,fv),'#5e3db8',0.25*hz)
        out.append('<polygon points="%s" fill="%s"/>'%(pts(fp),col))
        mottle(fp,fv,out,int(random.randint(3,7)*detail))
    # tiny chips / cracks on big plates
    if top.area>3000 and random.random()<0.5:
        x0,y0=random.uniform(*top.bounds[0::2]),random.uniform(*top.bounds[1::2])
        if top.contains(Point(x0,y0)):
            a=random.uniform(0,6.28); l=random.uniform(10,24)
            out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.3" opacity="0.7"/>'%(x0,y0,x0+math.cos(a)*l*0.5,y0+math.sin(a)*l*0.5+3,x0+math.cos(a)*l,y0+math.sin(a)*l,ramp(STONE,v-0.25)))
    return out

def stone_part(poly,density=60,gap=6.5,dark=0.0,layer=None,cut=None,shadow=True,base_shift=0.0,detail=1.0,seeds=None,sy=1.0,shoff=(8,12)):
    layer = L_body if layer is None else layer
    part=Polygon(poly) if not isinstance(poly,Polygon) else poly
    if cut is not None: part=part.difference(cut)
    if shadow:
        sh=affinity.translate(part,*shoff)
        for p in polys(sh): layer.append('<polygon points="%s" fill="#14101c" opacity="0.35" filter="url(#soft)"/>'%pts(p))
    # under layer: deep violet
    for p in polys(part.buffer(0.8,join_style=2)):
        layer.append('<polygon points="%s" fill="#24103f" stroke="#120a1e" stroke-width="2.4" stroke-linejoin="round"/>'%pts(p))
    S=seeds or poisson(part,density,sy=sy)
    if len(S)<2: S=S+[(part.centroid.x+1,part.centroid.y+1),(part.centroid.x-1,part.centroid.y-1)]
    vd=voronoi_diagram(MultiPoint(S),envelope=part.buffer(200))
    cells=[]
    for cell in vd.geoms:
        cc=cell.intersection(part)
        for p in polys(cc):
            if p.area>250: cells.append(p)
    # glowing seams
    gl=[];core=[]
    for cell in cells:
        co=list(cell.exterior.coords)
        for (x0,y0),(x1,y1) in zip(co,co[1:]):
            mx,my=(x0+x1)/2,(y0+y1)/2
            if part.exterior.distance(Point(mx,my))<1.5: continue
            h=heat(mx,my)
            if h<0.10: continue
            gl.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" opacity="%.2f"/>'%(x0,y0,x1,y1,mix('#5b25b5','#b77bff',h),3+5*h,0.35+0.6*h))
            if h>0.25: core.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ead9ff" stroke-width="%.1f" opacity="%.2f"/>'%(x0,y0,x1,y1,1.2+1.2*h,min(1,h*1.2)))
    if gl: layer.append('<g filter="url(#glow)" stroke-linecap="round">%s</g>'%''.join(gl))
    if core: layer.append('<g stroke-linecap="round">%s</g>'%''.join(core))
    _ov=[]
    for cell in cells:
        g=gap*(1+0.6*heat(cell.centroid.x,cell.centroid.y))
        sc=cell.buffer(-g/2,join_style=2)
        if part.exterior.distance(cell.centroid)<math.sqrt(cell.area)*0.8:
            sc=affinity.scale(sc,1.05,1.05,origin=cell.centroid)
        for p in polys(sc):
            if p.area<25: continue
            p=orient(p.simplify(0.8),1.0)
            layer.extend(plate_svg(p,part,dark=dark,detail=detail,base_shift=base_shift))
    minx,miny,maxx,maxy=part.bounds; gi=nid('vol')
    defs.append('<radialGradient id="%s" gradientUnits="userSpaceOnUse" cx="%.1f" cy="%.1f" r="%.1f"><stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.85" stop-color="#140b22" stop-opacity="0.18"/><stop offset="1" stop-color="#140b22" stop-opacity="0.32"/></radialGradient>'%(gi,minx+(maxx-minx)*0.32,miny+(maxy-miny)*0.25,max(maxx-minx,maxy-miny)*0.95))
    for p in polys(part): layer.append('<polygon points="%s" fill="url(#%s)" style="pointer-events:none"/>'%(pts(p),gi))
    return part

# ---------------- crystals
def crystal(bx,by,ang,length,width,layer,tone=0.0,glow=True,bright=1.0):
    d=(math.cos(ang),math.sin(ang)); p=(-d[1],d[0])
    def P(a,b): return (bx+d[0]*a+p[0]*b, by+d[1]*a+p[1]*b)
    w=width; sk=random.uniform(-0.15,0.15)
    BL=P(0,-w); BR=P(0,w)
    SL=P(length*random.uniform(0.62,0.74),-w*0.92); SR=P(length*random.uniform(0.66,0.78),w*0.9)
    T=P(length,w*sk)
    C0=P(0,w*(0.05+sk*0.5)); C1=P(length*0.8,w*(0.1+sk*0.6))
    # which side lit
    left_lit = (-p[0]*LIGHT[0]-p[1]*LIGHT[1])>0
    gidL,gidR=nid('cg'),nid('cg')
    lit=('#5a33d6','#8f6cff','#e2d6ff'); shd=('#22137a','#4a2fc4','#9b80ff')
    def grad(i,cols):
        b0=P(0,0); t0=P(length,0)
        defs.append('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"><stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%(i,b0[0],b0[1],t0[0],t0[1],*cols))
    grad(gidL, lit if left_lit else shd); grad(gidR, shd if left_lit else lit)
    s=[]
    if glow:
        s.append('<polygon points="%s" fill="#9a63ff" opacity="%.2f" filter="url(#bigglow)"/>'%(' '.join('%.1f,%.1f'%q for q in (BL,SL,T,SR,BR)),0.55*bright))
    s.append('<polygon points="%s" fill="url(#%s)"/>'%(' '.join('%.1f,%.1f'%q for q in (BL,SL,T,C1,C0)),gidL))
    s.append('<polygon points="%s" fill="url(#%s)"/>'%(' '.join('%.1f,%.1f'%q for q in (C0,C1,T,SR,BR)),gidR))
    # tip facet
    TF=[SL,T,C1] if left_lit else [C1,T,SR]
    s.append('<polygon points="%s" fill="#f1eaff" opacity="0.55"/>'%' '.join('%.1f,%.1f'%q for q in TF))
    # internal streaks (iridescence)
    for _ in range(random.randint(2,4)):
        a0=random.uniform(0.08,0.5)*length; a1=a0+random.uniform(0.15,0.35)*length
        b0=random.uniform(-0.8,0.8)*w; bw=random.uniform(0.08,0.22)*w
        col=random.choice(['#63dcff','#ff7fdc','#c7b4ff','#7fa8ff'])
        q=[P(a0,b0),P((a0+a1)/2,b0+bw),P(a1,b0+bw*0.3),P((a0+a1)/2,b0-bw*0.4)]
        s.append('<polygon points="%s" fill="%s" opacity="%.2f"/>'%(' '.join('%.1f,%.1f'%x for x in q),col,random.uniform(0.35,0.7)))
    # specular sliver on lit outer edge
    side=-1 if left_lit else 1
    q=[P(length*0.18,side*w*0.82),P(length*0.66,side*w*0.78),P(length*0.94,side*w*0.12+w*sk*0.8),P(length*0.6,side*w*0.6)]
    s.append('<polygon points="%s" fill="#ffffff" opacity="0.8"/>'%' '.join('%.1f,%.1f'%x for x in q))
    # crisp outline + ridge
    s.append('<polygon points="%s" fill="none" stroke="#1c0f55" stroke-width="1.6" stroke-linejoin="miter"/>'%' '.join('%.1f,%.1f'%q for q in (BL,SL,T,SR,BR)))
    s.append('<polyline points="%s" fill="none" stroke="#efe6ff" stroke-width="1.1" opacity="0.7"/>'%' '.join('%.1f,%.1f'%q for q in (C0,C1,T)))
    layer.extend(s)

def cluster(cx,cy,ang,spread,n,lmin,lmax,wmin,wmax,layer,jitter=14,bright=1.0):
    items=[]
    for i in range(n):
        t=(i/(n-1)-0.5) if n>1 else 0
        a=ang+t*spread+random.uniform(-0.12,0.12)
        ln=random.uniform(lmin,lmax)*(1-0.45*abs(t)*1.4)
        items.append((ln,a,t))
    # longest drawn last-ish but keep some randomness
    items.sort(key=lambda x:x[0]+random.uniform(-30,30))
    for ln,a,t in items:
        bx=cx+math.cos(ang+math.pi/2)*t*jitter*4+random.uniform(-jitter,jitter)
        by=cy+math.sin(ang+math.pi/2)*t*jitter*4+random.uniform(-jitter*0.5,jitter*0.5)
        crystal(bx,by,a,ln,random.uniform(wmin,wmax)*(ln/lmax)**0.4,layer,bright=bright)

def nubs(cx,cy,rx,ry,n,layer,ang=-math.pi/2,lmin=14,lmax=34):
    for _ in range(n):
        a=random.uniform(0,2*math.pi); r=math.sqrt(random.random())
        x=cx+math.cos(a)*rx*r; y=cy+math.sin(a)*ry*r
        crystal(x,y,ang+random.uniform(-0.9,0.9),random.uniform(lmin,lmax),random.uniform(5,9),layer,glow=False)

exec(open('body.py').read())
