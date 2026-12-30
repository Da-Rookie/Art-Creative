"""Recover original V2 PBR resources and assert exact pre-pruning PNG bytes."""
from pathlib import Path
import hashlib,json
import numpy as np
from PIL import Image
OUT=Path(__file__).parent/'textures'
OUT.mkdir(parents=True,exist_ok=True)
N=1024
rng=np.random.default_rng(21102026)
fy=np.fft.fftfreq(N)[:,None]
fx=np.fft.rfftfreq(N)[None,:]
def field(sx,sy):
    spectrum=np.fft.rfft2(rng.normal(size=(N,N)))
    spectrum*=np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2))
    data=np.fft.irfft2(spectrum,s=(N,N)).real
    return np.clip((data-data.mean())/max(data.std(),1e-9),-3,3)
y,x=np.mgrid[:N,:N]/N
expected={
 'oak-base':'6dfb7db06eb0baff7ec562eb999a2a6679d2c288db9f9c125efe7b40d5b192c4',
 'oak-rough':'acb923234152f7f690d4cd86935cfb5674ffc87b82a19fc505f38e1af67946e0',
 'oak-normal':'32d9391805b37d8307fec1b8a5de3e658a8493b976e333603b69f9e0d27a7e53',
 'concrete-base':'5132ad8bfcd7e7f50cae10ac3cff977230d4298342383b0621ce3122d019b027',
 'concrete-rough':'b12839ff71f08e3d3c3779070ec9e8b36d793a25de5f04043199a9f04a637a72',
 'concrete-normal':'ec73a726d529407522d4a1b722e659eced67ecd25acb385860420d30d6802ca9',
 'plaster-base':'16a58f2017125896bf177f1e596a5054518f00b116aa218eeb7a1774fcc6eaf6',
 'plaster-rough':'9c497bbf7c78fd717ca8c607b45c743116426b491b898c0e0c7ae7d7a4793c21',
 'plaster-normal':'9c975c163439c59b850e444fcd8cd9f2d99223ab6ec395824fa3fbca6f781d2c'}
records=[]
for name,color,rough in [('oak',(105,76,48),.66),('concrete',(91,98,102),.87),('plaster',(182,170,146),.9)]:
    cloud=field(64,64)
    if name=='oak':
        fibres=field(55,1.2)
        growth=np.sin(2*np.pi*(36*y+.16*field(70,70)))
        height=.42*fibres+.13*growth+.12*cloud
        tint=5.0*fibres+2.0*growth+2.0*cloud
    else:
        height=.10*field(.6,.6)+.05*field(5,5)+.025*cloud
        tint=2.4*cloud+1.1*field(5,5)+.55*field(.6,.6)
        if name=='concrete':
            pores=rng.random((N,N))<.0015
            height-=pores*.32
            tint-=pores*10
    outputs={'base':np.uint8(np.clip(np.array(color)[None,None,:]+tint[:,:,None],0,255)),
             'rough':np.uint8(np.clip(rough*255+height*8,0,255))}
    dx=(np.roll(height,-1,1)-np.roll(height,1,1))*.35
    dy=(np.roll(height,-1,0)-np.roll(height,1,0))*.35
    normal=np.stack([-dx,-dy,np.ones_like(height)],axis=-1)
    normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
    outputs['normal']=np.uint8(np.clip((normal*.5+.5)*255,0,255))
    for suffix,pixels in outputs.items():
        path=OUT/f'{name}-v2-{suffix}.png'
        Image.fromarray(pixels).save(path,optimize=True)
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest==expected[name+'-'+suffix],(name,suffix,digest)
        records.append({'file':str(path.relative_to(OUT.parents[3])),'sha256':digest,'bytes':path.stat().st_size,'size':[N,N],'tileMeters':1,'source':'Original local Fourier-filtered NumPy noise; exact pre-pruning PNG hash verified'})
(OUT.parent/'surface-tiles-v2.json').write_text(json.dumps({'schema':'deddrop.original-surface-tiles.v2','seed':21102026,'maps':records,'notBakedLightmaps':True,'recovery':'All nine PNGs byte-identical to observed pre-pruning hashes'},indent=2)+'\n')
print('ORIGINAL_SURFACE_MAPS_BYTE_IDENTICAL',len(records),sum(e['bytes'] for e in records),'bytes')
