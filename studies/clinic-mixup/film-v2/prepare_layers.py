"""Extract pixel-preserving connected character layers from the storyboard art."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import cv2
R=Path(__file__).resolve().parent;S=R.parent/'storyboard-v1/frames';A=R/'assets/layers';A.mkdir(parents=True,exist_ok=True)
cv2.setNumThreads(2);cv2.setRNGSeed(19)

def config(n,actor):
 close=n in [5,8]
 if actor=='Dino':
  if close:return dict(box=[135,45,940,941],ellipses=[(530,320,176,180),(758,326,33,70),(733,477,60,40),(560,775,85,120),(836,495,34,30)],lines=[(795,650,835,520,22)],polys=[[(759,570),(883,594),(868,646),(751,622)]])
  return dict(box=[330,195,940,929],ellipses=[(580 if n!=10 else 625,340,110,100),(603,660,55,110),(488,884,22,15),(690,884,22,15)],lines=[(375,655,470,748,12)])
 if actor=='Nurse':
  if close:return dict(box=[875,0,1580,941],ellipses=[(1300,330,85,90),(1375,745,55,105),(937,724,20,18),(1260,753,20,18)],lines=[(1285,180,1300,60,12),(1410,180,1470,45,12)],rects=[(978,594,1155,690),(1390,552,1460,640)],polys=[[(944,548),(1225,579),(1209,763),(919,730)]])
  cfg=dict(box=[1035 if n in [2,4,6,7] else 1160,100,1490,929],ellipses=[(1295,355,46,48),(1300,665,42,105),(1268,882,15,14),(1333,882,15,14)],lines=[])
  if n==1:cfg['ellipses'][0]=(1320,360,45,45)
  if n==2:cfg['ellipses'].append((1094,514,14,10));cfg['lines']=[(1230,548,1120,532,9)]
  if n==4:cfg['ellipses'][0]=(1285,348,45,45);cfg['rects']=[(1140,499,1218,543)]
  if n==6:cfg['ellipses'][0]=(1290,343,43,43);cfg['rects']=[(1138,484,1220,543)]
  if n==7:cfg['ellipses'][0]=(1304,354,42,42);cfg['rects']=[(1180,512,1220,538)]
  if n==9:cfg['ellipses'][0]=(1328,365,45,45);cfg['rects']=[(1246,591,1303,626)]
  if n==10:cfg['ellipses'][0]=(1290,357,42,42);cfg['rects']=[(1250,618,1310,651)]
  cfg.setdefault('rects',[]).append((1305,492,1362,560))
  return cfg
 return dict(box=[64,284,371,701],ellipses=[(220,400,39,42),(220,534,35,45),(199,650,23,13),(281,660,22,13)],lines=[(116,467,118,641,5),(326,483,328,644,5)])

def extract(n,actor):
 source=next(S.glob(f'{n:02d}-*.png'));im=np.array(Image.open(source).convert('RGB'))
 cfg=config(n,actor);x0,y0,x1,y1=cfg['box'];pad=30
 cx0=max(0,x0-pad);cy0=max(0,y0-pad);cx1=min(im.shape[1],x1+pad);cy1=min(im.shape[0],y1+pad)
 crop=im[cy0:cy1,cx0:cx1];scale=.5;small=cv2.resize(crop,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
 mask=np.full(small.shape[:2],cv2.GC_BGD,np.uint8)
 def pt(x,y):return (round((x-cx0)*scale),round((y-cy0)*scale))
 p0=pt(x0,y0);p1=pt(x1-1,y1-1);cv2.rectangle(mask,p0,p1,cv2.GC_PR_FGD,-1)
 for x,y,rx,ry in cfg['ellipses']:cv2.ellipse(mask,pt(x,y),(round(rx*scale),round(ry*scale)),0,0,360,cv2.GC_FGD,-1)
 for xa,ya,xb,yb,w in cfg.get('lines',[]):cv2.line(mask,pt(xa,ya),pt(xb,yb),cv2.GC_FGD,max(1,round(w*scale)))
 for xa,ya,xb,yb in cfg.get('rects',[]):cv2.rectangle(mask,pt(xa,ya),pt(xb,yb),cv2.GC_FGD,-1)
 for poly in cfg.get('polys',[]):cv2.fillPoly(mask,[np.asarray([pt(x,y) for x,y in poly],np.int32)],cv2.GC_FGD)
 bg=np.zeros((1,65),np.float64);fg=np.zeros((1,65),np.float64)
 cv2.grabCut(small,mask,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
 binary=np.uint8((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD))
 count,labels,stats,_=cv2.connectedComponentsWithStats(binary)
 keep=np.zeros_like(binary)
 for i in range(1,count):
  if stats[i,cv2.CC_STAT_AREA]>70:keep[labels==i]=1
 # Restore alpha at native resolution, retaining a subpixel antialias edge.
 alpha=cv2.resize(keep.astype(np.float32),(crop.shape[1],crop.shape[0]),interpolation=cv2.INTER_LINEAR)
 alpha=np.clip((alpha-.15)/.7,0,1)
 rgba=np.dstack([crop,np.rint(alpha*255).astype(np.uint8)])
 box=Image.fromarray(rgba).getbbox();rgba=rgba[box[1]:box[3],box[0]:box[2]]
 out=A/f'{n:02d}-{actor.lower()}.png';Image.fromarray(rgba).save(out)
 return dict(file=str(out.relative_to(R)),actor=actor,shot=n,origin=[cx0+box[0],cy0+box[1]],size=[rgba.shape[1],rgba.shape[0]],source=str(source.relative_to(R.parent)))

def main():
 shots=[int(x) for x in sys.argv[1:]] or [1,2,3,4,5,6,7,8,9,10];records=[]
 for n in shots:
  for actor in ['Fox','Dino','Nurse']:
   if actor=='Fox' and n not in [1,10]:continue
   r=extract(n,actor);records.append(r);print('Layer',n,actor,flush=True)
 meta=R/'assets/layers.json'
 existing=json.loads(meta.read_text()) if meta.exists() else []
 keys={(r['shot'],r['actor']) for r in records};existing=[r for r in existing if (r['shot'],r['actor']) not in keys];existing.extend(records);meta.write_text(json.dumps(existing,indent=2)+'\n')
 bg=Image.open(R/'assets/clinic-clean-plate.png').convert('RGB')
 for n in shots:
  board=bg.copy()
  chosen=[r for r in existing if r['shot']==n]
  if n not in [1,10]:chosen=[r for r in existing if r['shot']==1 and r['actor']=='Fox']+chosen
  for r in chosen:
   p=Image.open(R/r['file']);board.paste(p,tuple(r['origin']),p)
  board.thumbnail((1000,563));board.save(R/'evidence'/f'layers-{n:02d}.jpg',quality=93)
if __name__=='__main__':main()
