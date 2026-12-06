import numpy as np
from PIL import Image
from scipy import ndimage as ndi
np.random.seed(3)
C=np.load('painted.npy'); B=np.load('body.npy'); over=np.load('over.npy'); glow=np.load('glow.npy')
H,W,_=C.shape
T=np.asarray(Image.open('target.png'),np.float32)/255
m=np.clip(ndi.gaussian_filter(np.clip(B,0,1),0.6),0,1)[...,None]
C=C*m+T*(1-m)
g1=ndi.gaussian_filter(glow,26); g2=ndi.gaussian_filter(glow,8)
g=np.clip(g1*0.55+g2*0.35,0,1.5)[...,None]
import os
cm=np.load('crys.npy') if os.path.exists('crys.npy') else np.zeros(glow.shape,np.float32)
g=g*(1-0.75*cm[...,None])
vio=np.array([0.62,0.40,1.0],np.float32)
C=1-(1-C)*(1-np.clip(g*vio*0.42,0,1))     # screen
a=over[...,3:4]*0.85
C=C*(1-a)+over[...,:3]*a
# crisp painted edges
bl=ndi.gaussian_filter(C,(1.6,1.6,0)); C=np.clip(C+(C-bl)*0.6,0,1)
# paper/canvas grain
n=ndi.gaussian_filter(np.random.rand(H,W).astype(np.float32),0.7)-0.5
C=np.clip(C+n[...,None]*0.035,0,1)
Image.fromarray((C*255).astype(np.uint8)).save('painted.png')
