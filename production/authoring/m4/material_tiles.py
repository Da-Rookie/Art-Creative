"""Deterministic original PBR maps, pixel sources not derived from third parties."""
from pathlib import Path
import numpy as np
from PIL import Image
out=Path(__file__).parent/'textures';out.mkdir(exist_ok=True)
n=512;y,x=np.mgrid[:n,:n]/n;rng=np.random.default_rng(23424)
for name,c,r in [('oak',(97,67,42),.68),('concrete',(91,98,102),.87),('fabric',(51,59,59),.92),('plaster',(182,170,146),.91),('parquet',(115,79,49),.62)]:
 h=.07*rng.normal(size=(n,n))+.13*np.cos(x*np.pi*6)*np.sin(y*np.pi*4)
 if name in ('oak','parquet'):
  h+=.3*np.sin((x*43+.15*np.sin(y*np.pi*4))*np.pi*2)
  if name=='parquet': h-=((x*8%1<.025)|(y*2%1<.012))*.7
 if name=='fabric':h=.08*np.sin(x*np.pi*256)*np.sin(y*np.pi*256)
 rgb=np.uint8(np.clip(np.array(c)[None,None,:]+h[:,:,None]*17,0,255))
 Image.fromarray(rgb).save(out/f'{name}-base.png',optimize=True)
 rough=np.uint8(np.clip(r*255+h*14,0,255)); Image.fromarray(rough).save(out/f'{name}-rough.png',optimize=True)
 dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.18;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.18
 normal=np.stack([-dx,-dy,np.ones_like(h)],-1);normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
 Image.fromarray(np.uint8((normal*.5+.5)*255)).save(out/f'{name}-normal.png',optimize=True)
print('15 original PBR maps, 512 pixels, seed 23424')
