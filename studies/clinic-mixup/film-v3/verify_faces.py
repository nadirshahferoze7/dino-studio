"""Regression checks targeting the director's exact mouth/hand defects."""
import json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import build as b
R=Path(__file__).resolve().parent
report={'mouths':{},'hands':{},'scope':'pixel/support regression checks plus enlarged visual evidence; not creative acceptance'}
for key,m in b.mouths.items():
 x0,y0,x1,y1=m.box;original=m.original[y0:y1,x0:x1];border=np.zeros(original.shape[:2],bool);border[0]=border[-1]=border[:,0]=border[:,-1]=True
 maxedge=0;maxnose=0
 for amount in np.linspace(0,.9,19):
  out=m.pixels(amount);maxedge=max(maxedge,int(np.abs(out.astype(int)-original.astype(int))[border].max()))
  if m.nose.any():maxnose=max(maxnose,int(np.abs(out.astype(int)-original.astype(int))[m.nose].max()))
 assert maxedge==0,(key,'rectangle border changed',maxedge)
 assert maxnose==0,(key,'nose changed',maxnose)
 # Color/alpha outside the local mouth support stays identical to the native layer.
 q=b.LAYERS[key];layer=q['a'];origin=q['rec']['origin'];changed=m.paint(layer,origin,.7);dx=x0-origin[0];dy=y0-origin[1]
 outside=np.ones(layer.shape[:2],bool);outside[dy:dy+y1-y0,dx:dx+x1-x0]=False
 assert np.array_equal(layer[outside],changed[outside]);assert np.array_equal(layer[:,:,3],changed[:,:,3])
 report['mouths'][str(key)]={'amounts_checked':19,'rectangle_edge_max_change':maxedge,'nose_max_change':maxnose,'alpha_and_exterior_identical':True}
repairs=json.loads((R/'evidence/hand-repair.json').read_text())
for row in repairs:
 n=row['shot'];q=b.LAYERS[n,'Dino'];a=q['a'];ox,oy=q['rec']['origin']
 for x,y,r in row['foreground_seeds']:assert a[y-oy,x-ox,3]>250,(n,x,y)
 src=np.array(Image.open(next((R.parent/'storyboard-v1/frames').glob(f'{n:02d}-*'))).convert('RGB'));h,w=a.shape[:2]
 assert np.array_equal(src[oy:oy+h,ox:ox+w],a[:,:,:3]);report['hands'][str(n)]={'original_rgb_identical':True,'fingertip_alpha_landmarks_passed':True}
# Consecutive full-size face crops include both changing lips and unchanged skin.
cases=[('Dino',1,3.35,5.8,(490,295,755,467)),('Dino',3,11.0,14.9,(510,305,780,475)),('Dino',6,27.6,31.8,(560,310,795,480)),('Dino',9,42.7,44.8,(495,295,760,475)),('Nurse',2,6.4,9.7,(1180,300,1360,460)),('Nurse',4,16.1,18.3,(1190,340,1360,485)),('Nurse',6,32.8,34.3,(1180,295,1350,455)),('Nurse',7,34.5,37.9,(1190,355,1350,495)),('Fox',10,45.5,48.9,(190,340,315,470))]
board=Image.new('RGB',(1440,len(cases)*190),'#c6d3c4');d=ImageDraw.Draw(board)
for row,(actor,n,t0,t1,box) in enumerate(cases):
 q=b.LAYERS[n,actor];ox,oy=q['rec']['origin']
 for col,t in enumerate(np.linspace(t0,t1,6)):
  p=b.animate(actor,n,float(t)).crop((box[0]-ox,box[1]-oy,box[2]-ox,box[3]-oy));p.thumbnail((235,160));board.paste(p,(col*240,row*190+20),p);d.text((col*240+4,row*190+3),f'{actor} {n} {t:.2f}s',font=b.font(12),fill='black')
board.save(R/'evidence/moving-face-sequences.jpg',quality=96)
(R/'evidence/face-hand-verification.json').write_text(json.dumps(report,indent=2)+'\n');print('Passed9 mouth supports at19 apertures and3 repaired hand landmark sets',flush=True)
