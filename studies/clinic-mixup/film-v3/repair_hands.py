"""Full-resolution fingertip segmentation against original, unchanged RGB art."""
from pathlib import Path
import json,cv2
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent;B=R.parent/'film-v2';S=R.parent/'storyboard-v1/frames';A=R/'assets/layers';A.mkdir(parents=True,exist_ok=True)
FIXES={1:((745,508,876,625),[(837,566,6),(830,578,6),(813,584,6),(807,532,7)]),3:((739,415,895,570),[(861,490,8),(854,502,7),(839,513,7),(824,457,5)]),9:((760,511,891,627),[(858,566,7),(851,580,7),(831,587,7),(825,534,7)])}
records=json.loads((B/'assets/layers.json').read_text());proof=[]
for n,(box,seeds) in FIXES.items():
 rec=next(r for r in records if r['shot']==n and r['actor']=='Dino');src=np.array(Image.open(next(S.glob(f'{n:02d}-*'))).convert('RGB'));alpha=np.zeros(src.shape[:2],np.uint8);old=np.array(Image.open(B/rec['file']));ox,oy=rec['origin'];alpha[oy:oy+old.shape[0],ox:ox+old.shape[1]]=old[:,:,3]
 x0,y0,x1,y1=box;crop=src[y0:y1,x0:x1];oldmask=alpha[y0:y1,x0:x1];mask=np.full(crop.shape[:2],cv2.GC_PR_BGD,np.uint8)
 mask[oldmask>150]=cv2.GC_PR_FGD
 core=cv2.erode(np.uint8(oldmask>220),np.ones((5,5),np.uint8));mask[core>0]=cv2.GC_FGD
 mask[0]=mask[-1]=mask[:,0]=mask[:,-1]=cv2.GC_BGD
 for x,y,r in seeds:cv2.circle(mask,(x-x0,y-y0),r,cv2.GC_FGD,-1)
 nailbox={1:(807,554,853,603),3:(830,478,878,532),9:(827,554,880,609)}[n]
 yy,xx=np.mgrid[y0:y1,x0:x1];rgb=crop.astype(float);red=rgb[:,:,0];green=rgb[:,:,1];blue=rgb[:,:,2]
 brown=(red>green+10)&(green>red*.58)&(blue>red*.38)&(xx>=nailbox[0])&(xx<nailbox[2])&(yy>=nailbox[1])&(yy<nailbox[3]);pass # Do not force similarly coloured room pixels to foreground.
 if n==9:cv2.ellipse(mask,(860-x0,569-y0),(10,9),-18,0,360,cv2.GC_FGD,-1)
 if n==3:
  poly=np.array([(739,500),(760,485),(786,466),(810,448),(826,446),(834,450),(837,458),(836,465),(826,473),(832,480),(850,481),(863,478),(870,482),(877,491),(876,505),(860,520),(838,534),(801,544),(766,554),(739,569)])-[x0,y0]
  allowed=np.zeros(mask.shape,np.uint8);cv2.fillPoly(allowed,[poly.astype('int32')],1);allowed=cv2.dilate(allowed,np.ones((3,3),np.uint8));mask[allowed==0]=cv2.GC_BGD
 cv2.setRNGSeed(n);cv2.grabCut(crop,mask,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK)
 binary=np.uint8((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD))
 # Supersampled edge distance gives a subpixel contour without chopping nails.
 inside=cv2.distanceTransform(binary,cv2.DIST_L2,5);outside=cv2.distanceTransform(1-binary,cv2.DIST_L2,5)
 aa=np.clip(.5+(inside-outside)*.65,0,1)*255;alpha[y0:y1,x0:x1]=aa.astype('uint8')
 # Pad the original crop so previously omitted tips and deformation margins fit.
 rgba=np.dstack([src,alpha]);bb=Image.fromarray(rgba).getbbox();bb=(max(0,bb[0]-12),max(0,bb[1]-12),min(src.shape[1],bb[2]+12),min(src.shape[0],bb[3]+12));out=rgba[bb[1]:bb[3],bb[0]:bb[2]];Image.fromarray(out).save(R/rec['file'])
 oldalpha=old[:,:,3];rec['origin']=[bb[0],bb[1]];rec['size']=[out.shape[1],out.shape[0]];rec['repair']='full-resolution original nail/palm foreground constraints; no generated hand'
 proof.append(dict(shot=n,box=box,foreground_seeds=seeds,new_visible_pixels=int((aa>128).sum()-(oldmask>128).sum())))
(R/'assets/layers.json').write_text(json.dumps(records,indent=2)+'\n');(R/'evidence/hand-repair.json').write_text(json.dumps(proof,indent=2)+'\n')
board=Image.new('RGB',(1200,900),'#bac8bb');d=ImageDraw.Draw(board)
for i,n in enumerate(FIXES):
 rec=next(r for r in records if r['shot']==n and r['actor']=='Dino');src=Image.open(next(S.glob(f'{n:02d}-*'))).convert('RGBA');new=Image.new('RGBA',src.size);new.alpha_composite(Image.open(R/rec['file']),tuple(rec['origin']));box=FIXES[n][0]
 for j,im in enumerate([src,new]):
  p=im.crop(box);p.thumbnail((560,270));p=p.resize((round(p.width*min(560/p.width,270/p.height)),round(p.height*min(560/p.width,270/p.height))))
  board.paste(p,(600*j,i*300+25),p);d.text((600*j+10,i*300+5),f'{n} '+('original' if j==0 else 'repaired matte'),fill='black')
board.save(R/'evidence/hand-repair-review.jpg',quality=97)
