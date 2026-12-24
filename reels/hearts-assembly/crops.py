# Finds the assembled heart in each clip's last frame and writes crops.json ([cx, cy, r] per heart).
import json, numpy as np
from PIL import Image
out={}
for k in ['whale','elephant','human','hummingbird','shrew']:
    a=np.asarray(Image.open(f'src/{k}/f0101.jpg').convert('RGB')).astype(int)
    m=(a[...,0]>80)&(a[...,0]>a[...,2]*1.25)          # reddish tissue against the blue-black background
    ys,xs=np.nonzero(m); x0,x1=np.percentile(xs,[1,99]); y0,y1=np.percentile(ys,[1,99])
    out[k]=[int((x0+x1)/2),int((y0+y1)/2),int(max(x1-x0,y1-y0)/2*1.12)]
json.dump(out,open('crops.json','w')); print(out)
