"""Geometric checks on the actual connected deformation, plus visual evidence.
These checks do not constitute human normal-speed playback or creative approval.
"""
from pathlib import Path
import json,math
import numpy as np
import cv2
from PIL import Image,ImageDraw
import build as b
R=Path(__file__).resolve().parent
CUTS=[0,3,6.05,10.5,15.6,19,27,32.3,34.4,38.4,42.3,45,55]
report={'geometry':{},'status':'render geometry checks; creative review pending','samples':0}
for start,end in zip(CUTS[:-1],CUTS[1:]):
 dn,nn,fn,label=b.shot((start+end)/2)
 for actor,n in [('Dino',dn),('Nurse',nn),('Fox',fn)]:
  if label=='acknowledge' and actor!='Nurse':continue
  q=b.LAYERS[n,actor];base=q['a'];mn=1;mx=0;feet=True;components=[]
  for t in np.linspace(start+.01,end-.01,9):
   dx,dy=b.animate(actor,n,float(t),field=True)
   dxy,dxx=np.gradient(dx);dyy,dyx=np.gradient(dy)
   det=(1+dxx)*(1+dyy)-dxy*dyx
   visible=base[:,:,3]>180
   mn=min(mn,float(det[visible].min()));mx=max(mx,float(np.hypot(dx,dy)[visible].max()))
   assert mn>.75,(actor,n,t,mn)
   # Actual source-pixel images at start/middle/end supplement the field check.
   if t in [np.linspace(start+.01,end-.01,9)[k] for k in [0,4,8]]:
    out=np.array(b.animate(actor,n,float(t)));sole=(q['gy']>=(605 if actor=='Fox' else 895))&((base[:,:,3]>0)|(out[:,:,3]>0))
    if n in [5,8]:sole[:]=False # These are waist-up drawings; no soles are in frame.
    if sole.any():
     feet &= bool(np.max(np.abs(out[sole].astype(int)-base[sole].astype(int)))<=1)
    _,labs,stats,_=cv2.connectedComponentsWithStats(np.uint8(out[:,:,3]>128));components.append(int(sum(v>300 for v in stats[1:,4])))
   report['samples']+=1
  assert feet,(actor,n,'foot drift')
  assert len(set(components))<=1,(actor,n,'component change',components)
  report['geometry'][f'{label}-{actor}']={'minimum_jacobian':mn,'max_source_displacement_px':mx,'soles_preserved_within_1_level':feet,'large_alpha_components':components}
# Mouths must settle in every silent hold and after final speech.
for t in [0,2.8,5.8,10.2,15.5,19,21,24,26.9,38.5,40,42.2,49.2,53,54.9]:
 assert all(b.speech(a,t)==0 for a in ['Dino','Nurse','Fox'])
report['silent_hold_mouths']='passed'
(R/'evidence/geometry-verification.json').write_text(json.dumps(report,indent=2)+'\n')
# Actual sequential drawings around acknowledgements, blinks and speech endings.
cases=[('Nurse',6,32.4,33.5),('Dino',2,8.42,8.82),('Nurse',6,31.62,32.02),('Fox',10,48.65,49.05)]
board=Image.new('RGB',(1400,800),'#bdd0bf');d=ImageDraw.Draw(board)
for row,(actor,n,start,end) in enumerate(cases):
 for col,t in enumerate(np.linspace(start,end,7)):
  q=b.LAYERS[n,actor];p=b.animate(actor,n,float(t));ox,oy=q['rec']['origin']
  box={'Dino':(450,220,785,465),'Nurse':(1180,250,1390,470),'Fox':(183,323,310,453)}[actor]
  p=p.crop((box[0]-ox,box[1]-oy,box[2]-ox,box[3]-oy));p.thumbnail((195,165))
  x=col*200;y=row*200;board.paste(p,(x,y),p);d.text((x+4,y+174),f'{actor} {t:.2f}s',font=b.font(13),fill='black')
board.save(R/'evidence/sequence-face-check.jpg',quality=95)
print(json.dumps({'checked':report['samples'],'minimum_jacobian':min(v['minimum_jacobian'] for v in report['geometry'].values()),'max_displacement':max(v['max_source_displacement_px'] for v in report['geometry'].values())}),flush=True)
