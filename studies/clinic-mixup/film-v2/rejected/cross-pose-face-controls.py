"""Localized opaque lip apertures from existing storyboard pixels; no new face art."""
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from scipy.ndimage import gaussian_filter1d
R=Path(__file__).resolve().parent;S=R.parent/'storyboard-v1/frames'
def source(n):return np.array(Image.open(next(S.glob(f'{n:02d}-*.png'))).convert('RGB'))
def smooth(z):z=np.clip(z,0,1);return z*z*(3-2*z)
# target shot, actor, mouth seed, search box, neutral source, source corners, target corners
SPECS=[
 (1,'Dino',(650,410),(596,386,701,434),2,[(602,406),(692,405)],[(604,404),(690,397)]),
 (3,'Dino',(663,420),(616,399,712,438),2,[(602,406),(692,405)],[(628,411),(701,410)]),
 (6,'Dino',(705,426),(670,405,738,443),7,[(631,426),(690,423)],[(680,424),(729,415)]),
 (9,'Dino',(658,415),(604,390,708,435),2,[(602,406),(692,405)],[(614,405),(699,401)]),
 (2,'Nurse',(1244,415),(1217,399,1276,431),1,[(1257,402),(1300,400)],[(1225,412),(1265,409)]),
 (4,'Nurse',(1257,444),(1230,421,1293,461),1,[(1257,402),(1300,400)],[(1239,439),(1282,427)]),
 (7,'Nurse',(1252,452),(1228,439,1274,467),1,[(1257,402),(1300,400)],[(1239,452),(1265,449)]),
 (10,'Fox',(258,428),(228,411,289,445),1,[(235,421),(274,421)],[(238,420),(277,421)])]
class Mouth:
 def __init__(self,spec):
  n,actor,seed,box,rest_n,sp,tp=spec;self.shot=n;self.actor=actor;self.original=source(n);self.open=self.original.copy();rest=source(rest_n)
  def triangle(points):
   a,b=np.array(points,dtype=np.float32);v=b-a;return np.float32([a,b,a+np.array([-v[1],v[0]])])
  matrix=cv2.getAffineTransform(triangle(sp),triangle(tp))
  warped=cv2.warpAffine(rest,matrix,(self.original.shape[1],self.original.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
  x0,y0,x1,y1=box;crop=self.original[y0:y1,x0:x1]
  mask=np.uint8((crop[:,:,1]<135)&(crop[:,:,0]<195));_,labs,stats,_=cv2.connectedComponentsWithStats(mask)
  sy,sx=seed[1]-y0,seed[0]-x0;chosen=int(labs[sy,sx])
  if chosen==0:
   candidates=[i for i in range(1,len(stats)) if stats[i,4]>15]
   chosen=min(candidates,key=lambda i:(stats[i,0]+stats[i,2]/2-sx)**2+(stats[i,1]+stats[i,3]/2-sy)**2)
  mm=np.uint8(labs==chosen);support=cv2.dilate(mm,np.ones((7,7),np.uint8))
  maskfull=np.zeros(self.original.shape[:2],np.float32);maskfull[y0:y1,x0:x1]=support
  # Keep the pink nose exact, including when it lies close to an angled mouth.
  yy=np.arange(maskfull.shape[0])[:,None];a=self.original.astype(float)
  nose=(a[:,:,0]>150)&(a[:,:,0]-a[:,:,1]>28)&(a[:,:,0]-a[:,:,2]>35)&(yy<seed[1]-10)
  maskfull[nose]=0
  maskfull=cv2.GaussianBlur(maskfull,(3,3),.55);maskfull[nose]=0
  ring=(cv2.dilate(maskfull,np.ones((13,13),np.uint8))>.1)&(maskfull<.01)
  ring[:max(0,y0-6)]=False;ring[y1+6:]=False;ring[:,:max(0,x0-6)]=False;ring[:,x1+6:]=False
  if ring.any():
   correction=np.clip(np.median(a[ring]-warped.astype(float)[ring],axis=0),-20,20)
  else:correction=np.zeros(3)
  warped=np.clip(warped.astype(float)+correction,0,255)
  self.rest=np.rint(a*(1-maskfull[:,:,None])+warped*maskfull[:,:,None]).astype('uint8')
  self.box=box;self.mm=mm;self.mask=maskfull
  # Store only the small immutable crop for fast per-frame rendering.
  self.rest_crop=self.rest[y0:y1,x0:x1].copy();self.open_crop=self.open[y0:y1,x0:x1].copy()
  self.columns=[]
  # Closed lip curve is measured only around the projected neutral lip line.
  p0,p1=np.asarray(tp,float);slope=(p1[1]-p0[1])/max(1,p1[0]-p0[0])
  for col in range(mm.shape[1]):
   rows=np.where(mm[:,col]>0)[0]
   if len(rows)<3:continue
   top,bottom=int(rows.min()),int(rows.max())
   if bottom-top<3:continue
   expected=p0[1]+slope*(col+x0-p0[0])+4
   lo=max(0,round(expected-y0-6));hi=min(mm.shape[0],round(expected-y0+9))
   if hi<=lo:continue
   green=self.rest_crop[lo:hi,col,1].astype(float)
   centre=float(np.argmin(green)+lo)
   self.columns.append((col,top,bottom,centre))
  self.nose_preserved=np.array_equal(self.rest[nose],self.original[nose])
 def pixels(self,amount):
  amount=float(np.clip(amount,0,.9));out=self.rest_crop.copy()
  if amount<.015:return out
  h,w=out.shape[:2];xx,yy=np.meshgrid(np.arange(w),np.arange(h));sy=yy.astype(np.float32);mask=np.zeros((h,w),np.float32)
  for col,top,bottom,centre in self.columns:
   height=(bottom-top)*amount;dest_top=centre-.3*height;dest_bottom=centre+.7*height
   region=(yy[:,col]>=dest_top)&(yy[:,col]<=dest_bottom)
   sy[region,col]=top+(yy[region,col]-dest_top)*(bottom-top)/max(height,.01)
   edge=np.minimum(yy[:,col]-dest_top,dest_bottom-yy[:,col])
   mask[:,col]=smooth(np.maximum(edge,0)/.7)
  sample=cv2.remap(self.open_crop,xx.astype(np.float32),sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  return np.rint(out*(1-mask[:,:,None])+sample*mask[:,:,None]).astype('uint8')
 def paint(self,layer,origin,amount):
  x0,y0,x1,y1=self.box;dx=x0-origin[0];dy=y0-origin[1]
  if dx<0 or dy<0 or dx+x1-x0>layer.shape[1] or dy+y1-y0>layer.shape[0]:return layer
  out=layer.copy();out[dy:dy+y1-y0,dx:dx+x1-x0,:3]=self.pixels(amount);return out

def load_mouths():return {(s[0],s[1]):Mouth(s) for s in SPECS}
if __name__=='__main__':
 from PIL import ImageDraw,ImageFont
 mouths=load_mouths();board=Image.new('RGB',(1440,len(mouths)*240),'#bdcbbf');draw=ImageDraw.Draw(board)
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
 for i,((n,actor),m) in enumerate(mouths.items()):
  for j,value in enumerate([None,0,.75]):
   full=m.original.copy()
   if value is not None:
    x0,y0,x1,y1=m.box;full[y0:y1,x0:x1]=m.pixels(value)
   x0,y0,x1,y1=m.box;pic=Image.fromarray(full).crop((x0-28,y0-45,x1+28,y1+25));pic.thumbnail((460,205));pic=pic.resize((round(pic.width*min(460/pic.width,205/pic.height)),round(pic.height*min(460/pic.width,205/pic.height))))
   x=j*480;y=i*240;board.paste(pic,(x,y+25));draw.text((x+5,y+5),f'{n:02d} {actor} '+('source' if value is None else 'rest' if value==0 else 'speech'),font=font,fill='black')
  assert m.nose_preserved
 board.save(R/'evidence/face-aperture-review.jpg',quality=96)
 print('Mouth controls:',len(mouths),'nose preservation passed')
