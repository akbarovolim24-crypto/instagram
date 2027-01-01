# Builds terrain + textures. Input: h.npy, a mosaic of AWS "terrarium" elevation tiles z13, x246-254, y2084-2094
import numpy as np,sys
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from PIL import Image
H=np.load(sys.argv[1]);rng=np.random.default_rng(4)
H=H[600:2050,300:1800]                       # crop around both islands
m=H>38;lab,n=nd.label(m);sz=nd.sum(m,lab,range(1,n+1));keep=np.argsort(sz)[-2:]+1;m=np.isin(lab,keep)
m=nd.binary_dilation(m,iterations=5);land=nd.gaussian_filter(m.astype(float),5);land=np.clip((land-.25)/.6,0,1)
B=nd.gaussian_filter(np.where(m,np.maximum(H,30),0),4)
def fbm(shape,base,o,ridge):
    r=np.zeros(shape);a=1
    for k in range(o):
        g=rng.random((int(shape[0]/base*2**k)+4,int(shape[1]/base*2**k)+4));z=nd.zoom(g,(shape[0]/(g.shape[0]-3),shape[1]/(g.shape[1]-3)),order=3)[:shape[0],:shape[1]]
        r+=a*(1-abs(2*z-1) if ridge else z);a*=.5
    return r/2
R=fbm(H.shape,110,6,True);gy,gx=np.gradient(B);sl=np.hypot(gx,gy)/7.84
Z=(B+(R-.62)*(55+260*np.clip(sl,0,.7)))*land;Z=np.maximum(Z,0)-(1-land)*30
Z.astype('<i2')[::2,::2].tofile('terrain.bin');print('grid',Z[::2,::2].shape,'max',Z.max())
gy,gx=np.gradient(nd.gaussian_filter(Z,1));s=np.hypot(gx,gy)/7.84;N=fbm(H.shape,30,4,False)
rock=np.clip((s+(N-.5)*.5-.52)/.28,0,1)[...,None]
snow=np.array([232,238,246])*(.92+.12*N[...,None]);rk=np.array([84,76,72])*(.6+.8*N[...,None])
Image.fromarray(np.clip(snow*(1-rock)+rk*rock,0,255).astype('uint8')).save('land.jpg',quality=88)
# sea ice: periodic Worley cells with dark leads
n=2048
def worley(k):
    p=rng.random((k,2))*n;t=cKDTree(p,boxsize=n);y,x=np.mgrid[:n,:n].astype(float)
    w=lambda f,ph:18*np.sin(2*np.pi*f*(x+y*.6)//1/n+ph)+12*np.sin(2*np.pi*f*2*(y)/n+ph*2)
    q=np.stack([(y+w(3,1))%n,(x+w(5,2))%n],-1).reshape(-1,2);d,i=t.query(q,k=2,workers=4);return (d[:,1]-d[:,0]).reshape(n,n),i[:,0].reshape(n,n)
e1,i1=worley(420);e2,i2=worley(5000);v=rng.random(9000)
ld=np.clip((e1-1.2-7*(v[i1]>.8))/3,0,1)*np.clip(.8+(e2-.6)/5,0,1)
tone=.80+.14*v[i1]+.08*v[i2+1000];ice=np.array([236,243,250])*tone[...,None];lead=np.array([38,78,112])
Image.fromarray((ice*ld[...,None]+lead*(1-ld[...,None])).clip(0,255).astype('uint8')).save('ice.jpg',quality=86)
