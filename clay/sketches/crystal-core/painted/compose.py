import time; t0=time.time()
# back crystals
cluster(368,300,-2.0,0.95,6,150,285,22,34)
cluster(855,330,-1.05,1.15,8,200,370,28,46)
cluster(560,262,-1.62,0.5,3,140,250,20,30,bright=0.7)
print('back crystals',time.time()-t0)
masks=[mask_poly(b['pts']) for b in BOULDERS]
body=draw_underlayer(masks)
SV=src_vec(); HEAT=heat()
_bd=ndi.distance_transform_edt(body>0.5).astype(np.float32); _bd=ndi.gaussian_filter(np.sqrt(_bd),12)
_gy,_gx=np.gradient(_bd*6)
_n=np.dstack([-_gx,-_gy,np.ones_like(_bd)]); _n/=np.linalg.norm(_n,axis=2,keepdims=True)
BIGN=np.clip((_n*LIGHT).sum(2),0,1)
print('under',time.time()-t0)
for L in range(7):
    if L==3:
        # right forearm: crystal gauntlet (fanned blades from the elbow, shards off the outer edge)
        for bx,by,a_,l,w_ in ((1010,800,1.95,330,52),(985,810,1.62,520,82),(1035,820,1.78,470,74),(1060,840,1.42,400,60),(1000,850,2.15,250,44)):
            crystal(bx,by,a_,l,w_)
        for bx,by,a_,l,w_ in ((1070,920,-0.75,220,36),(1080,1030,-0.35,175,30),(1062,1130,-0.6,130,24)):
            crystal(bx,by,a_,l,w_)
    for b,m in zip(BOULDERS,masks):
        if b['layer']==L: shade_boulder(b)
print('boulders',time.time()-t0)
# left forearm shards
cluster(150,1150,2.7,0.9,4,70,140,14,22)
cluster(200,1270,2.0,0.9,5,60,130,13,22)
nubs(215,1280,46,16,4,ang=1.9,lmin=20,lmax=40)
# seam crystals on right chest
nubs(772,428,34,14,5,ang=-1.2,lmin=20,lmax=40)
cluster(760,410,-1.3,0.8,4,70,130,13,20)
# ground debris
for x,y,a_,l,w_ in ((930,1440,-2.6,60,14),(1110,1430,-0.5,70,16),(1150,1450,-0.9,40,10),(890,1455,-2.9,36,10),(1060,1450,-1.4,30,9)):
    crystal(x,y,a_,l,w_,glowk=0.5)
print('front crystals',time.time()-t0)
# core socket + gem
sock=[(520,440),(568,488),(574,575),(520,628),(466,575),(472,488)]
ml=mask_local(sock,6); y0,y1,x0,x1,a=ml
d=np.hypot(xx[y0:y1,x0:x1]-520,yy[y0:y1,x0:x1]-535)
sc=ramp([(0,'#ffffff'),(0.3,'#d6b6ff'),(0.65,'#6d33d8'),(1,'#1d0b38')],d/100)
canvas[y0:y1,x0:x1]=canvas[y0:y1,x0:x1]*(1-a[...,None])+sc*a[...,None]
G=[(520,458),(554,494),(558,566),(520,610),(482,566),(486,494)]
Ti=[(520,486),(538,504),(539,553),(520,574),(501,553),(502,504)]
fcols=['#efe6ff','#b398ff','#6a3ee0','#4627b4','#8b69ff','#d5c3ff']
for i in range(6):
    comp_local(mask_local([G[i],G[(i+1)%6],Ti[(i+1)%6],Ti[i]]),hexc(fcols[i]))
comp_local(mask_local(Ti),hexc('#a07bff'))
comp_local(mask_local([(520,486),(538,504),(520,528),(502,504)]),hexc('#ffffff'),0.85)
comp_local(mask_local([(530,505),(537,522),(531,543)]),hexc('#6fe3ff'),0.8)
for x,y,a_,l in ((492,598,-2.2,24),(508,614,-1.9,20),(534,612,-1.2,22),(550,594,-0.9,24)):
    crystal(x,y,a_,l,6,glowk=0.3)
g=np.zeros((H,W),np.float32); g[y0:y1,x0:x1]=a; glow_acc+=g*1.4
finish_crystals()
print('done',time.time()-t0)
Image.fromarray((np.clip(canvas,0,1)*255).astype(np.uint8)).save('target.png')
np.save('over.npy',over); np.save('crys.npy',(OWN>=0).astype(np.float32)); np.save('glow.npy',glow_acc); np.save('body.npy',np.maximum(body,crys))
