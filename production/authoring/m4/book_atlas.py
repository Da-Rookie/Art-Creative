"""96 original fictional book jackets and matching spines; one reusable 2K atlas.
Artwork is authored geometric composition, not a copy of a publisher/title cover.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,random
out=Path(__file__).parent/'textures';out.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
try:f=ImageFont.truetype(font,12);tiny=ImageFont.truetype(font,8)
except OSError:f=ImageFont.load_default();tiny=f
im=Image.new('RGB',(1920,1536));d=ImageDraw.Draw(im);catalog=[]
colors=['#563a35','#294a40','#39495b','#796445','#494351','#a08c6c','#475148','#3f5c63']
subjects=['Quiet Cities','Paper Atlas','Forms and Light','Northern Lines','Common Ground','Field Notes','Distant Shores','Studio Practice','Ways of Seeing','Hidden Gardens','Collected Voices','Patterns of Time']
for i in range(96):
 col=i%12;row=i//12;x=col*160;y=row*192;c=colors[(i*7+i//12)%8];rng=random.Random(872+i)
 d.rectangle((x,y,x+159,y+191),fill=c);d.rectangle((x+5,y+5,x+122,y+186),outline='#bda887',width=1)
 title=subjects[i%12];volume=1+i//12
 for k in range(5):
  xx=x+20+k*18;yy=y+76+rng.randrange(-10,12);d.line((xx,yy,xx+25,y+142),fill='#9b9684',width=2)
 d.text((x+13,y+19),title.replace(' ','\n',1),font=f,fill='#e3d8bc',spacing=3)
 d.text((x+13,y+155),f'EDITION {volume:02d}',font=tiny,fill='#ddcfaa')
 # Dedicated spine, never a squeezed full cover.
 spine=Image.new('RGB',(192,32),c);sd=ImageDraw.Draw(spine);sd.text((18,10),f'{title.upper()} / {volume:02d}',font=tiny,fill='#e3d8bc');spine=spine.rotate(90,expand=True);im.paste(spine,(x+128,y))
 catalog.append({'id':i,'title':title,'edition':volume,'atlasCell':[col,row],'coverUV':[x/1920,y/1536,128/1920,192/1536],'spineUV':[(x+128)/1920,y/1536,32/1920,192/1536]})
im.save(out/'fictional-book-atlas.png',optimize=True)
(Path(__file__).parent/'book-catalog.json').write_text(json.dumps({'schema':'deddrop.original-book-jackets.v1','originalDesigns':96,'font':'DejaVu Sans; Bitstream-Vera/DejaVu license notice retained','archetypeCount':32,'dimensionalArchetypes':[{'id':i,'heightM':.17+(i%8)*.019,'depthM':.15+((i//8)%4)*.025,'spineM':.036+(i%4)*.006} for i in range(32)],'catalog':catalog},indent=2)+'\n')
print('96 jacket + spine treatments; 32 dimensional archetypes; one 1920x1536 atlas')
