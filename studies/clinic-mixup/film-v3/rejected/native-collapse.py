"""Mouth geometry from one native drawing: no image overlays or alpha blends.
The entire lip/muzzle neighbourhood is inverse-warped with compact support.
At support boundaries the source coordinates and first derivative are identity.
"""
from pathlib import Path
import numpy as np
import cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d
R=Path(__file__).resolve().parent;S=R.parent/'storyboard-v1/frames'
def smooth(z):z=np.clip(z,0,1);return z*z*z*(10+z*(-15+6*z))
def source(n):return np.array(Image.open(next(S.glob(f'{n:02d}-*.png'))).convert('RGB'))
# shot, actor, cavity seed, tight search, native-closed source
SPECS=[(1,'Dino',(650,410),(596,390,701,433),False),(3,'Dino',(663,420),(616,402,712,438),False),(6,'Dino',(705,426),(670,407,738,444),False),(9,'Dino',(658,415),(604,395,708,435),False),(2,'Nurse',(1244,415),(1217,404,1276,431),False),(4,'Nurse',(1257,444),(1230,424,1293,461),False),(7,'Nurse',(1252,452),(1228,444,1274,467),False),(10,'Fox',(258,428),(233,419,280,441),False),(6,'Nurse',(1241,405),(1229,399,1257,414),True)]
class Mouth:
 def __init__(self,spec):
  n,actor,seed,search,native_closed=spec;self.shot=n;self.actor=actor;self.native_closed=native_closed;self.original=source(n)
  qx0,qy0,qx1,qy1=search;crop=self.original[qy0:qy1,qx0:qx1];dark=np.uint8((crop[:,:,1]<155))
  _,labs,stats,_=cv2.connectedComponentsWithStats(dark);chosen=int(labs[seed[1]-qy0,seed[0]-qx0])
  if not chosen:
   ids=[i for i in range(1,len(stats)) if stats[i,4]>4];chosen=min(ids,key=lambda i:(stats[i,0]+stats[i,2]/2-(seed[0]-qx0))**2+(stats[i,1]+stats[i,3]/2-(seed[1]-qy0))**2)
  component=labs==chosen
  cols=[]
  for col in range(component.shape[1]):
   ys=np.where(component[:,col])[0]
   if len(ys)>=2:cols.append([col+qx0,float(ys.min()+qy0)-.5,float(ys.max()+qy0)+.5])
  cs=np.array(cols);assert len(cs)>3,(n,actor)
  self.left=int(cs[:,0].min());self.right=int(cs[:,0].max());self.box=(self.left-8,int(cs[:,1].min())-9,self.right+9,int(cs[:,2].max())+max(22,int(np.max(cs[:,2]-cs[:,1]))+4))
  x0,y0,x1,y1=self.box;yy,xx=np.mgrid[y0:y1,x0:x1].astype('float32');self.xx=xx-x0;self.yy=yy
  self.top=gaussian_filter1d(np.interp(np.arange(x0,x1),cs[:,0],cs[:,1]),1.1).astype('float32')[None,:]
  self.bottom=gaussian_filter1d(np.interp(np.arange(x0,x1),cs[:,0],cs[:,2]),1.1).astype('float32')[None,:]
  self.centre=self.top.copy()
  self.horizontal=(smooth((xx-self.left+1)/5)*(1-smooth((xx-self.right+4)/5))).astype('float32')
  self.crop=self.original[y0:y1,x0:x1].copy()
  rgb=self.crop.astype(float);nose=((rgb[:,:,0]-rgb[:,:,1]>25)&(rgb[:,:,0]-rgb[:,:,2]>30)&(rgb[:,:,0]>150)&(self.yy<seed[1]-3)).astype('uint8')
  self.nose_weight=smooth(cv2.distanceTransform(1-cv2.dilate(nose,np.ones((3,3),np.uint8)),cv2.DIST_L2,5)/5).astype('float32')
  self.rest=self.original.copy();self.rest[y0:y1,x0:x1]=self.pixels(0)
 def mapping(self,amount,oversample=1):
  amount=float(np.clip(amount,0,1))
  scale=(1+2.8*amount) if self.native_closed else (.06+.94*amount)
  top,bottom,cy=self.top,self.bottom,self.centre
  h,w=self.crop.shape[:2]
  if oversample>1:
   xs=(np.arange(w*oversample,dtype='float32')+.5)/oversample-.5
   ys=(np.arange(h*oversample,dtype='float32')+.5)/oversample-.5+self.box[1]
   yy,xx=np.meshgrid(ys,xs,indexing='ij')
   top=np.interp(xs,np.arange(w),top[0])[None,:];bottom=np.interp(xs,np.arange(w),bottom[0])[None,:];cy=top.copy()
   horizontal=smooth((xx+self.box[0]-self.left+1)/5)*(1-smooth((xx+self.box[0]-self.right+4)/5))
  else:yy=self.yy;xx=self.xx;horizontal=self.horizontal
  dt=cy+(top-cy)*scale;db=cy+(bottom-cy)*scale
  # Remap the opening and stretch its neighbouring original skin continuously.
  above=(yy<dt);below=(yy>db);inside=(~above)&(~below)
  dy=np.where(inside,top+(yy-dt)*(bottom-top)/np.maximum(db-dt,.01)-yy,0.)
  upper_width=np.maximum(dt-self.box[1],1);lower_width=np.maximum(self.box[3]-1-db,1)
  dy=np.where(above,(top-dt)*smooth((yy-self.box[1])/upper_width),dy)
  dy=np.where(below,(bottom-db)*(1-smooth((yy-db)/lower_width)),dy)
  if oversample>1:nw=cv2.resize(self.nose_weight,(xx.shape[1],xx.shape[0]),interpolation=cv2.INTER_LINEAR)
  else:nw=self.nose_weight
  dy*=horizontal*nw
  # Force the outer pixel ring to exact identity, including integer rounding.
  dy[0,:]=dy[-1,:]=dy[:,0]=dy[:,-1]=0
  return xx.astype('float32'),(yy-self.box[1]+dy).astype('float32')
 def pixels(self,amount):
  mx,my=self.mapping(amount,4);out=cv2.remap(self.crop,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  out=cv2.resize(out,(self.crop.shape[1],self.crop.shape[0]),interpolation=cv2.INTER_AREA)
  out[0]=self.crop[0];out[-1]=self.crop[-1];out[:,0]=self.crop[:,0];out[:,-1]=self.crop[:,-1]
  return out
 def paint(self,layer,origin,amount):
  x0,y0,x1,y1=self.box;dx=x0-origin[0];dy=y0-origin[1];assert dx>=0 and dy>=0 and dx+x1-x0<=layer.shape[1] and dy+y1-y0<=layer.shape[0]
  out=layer.copy();patch=layer[dy:dy+y1-y0,dx:dx+x1-x0].astype('float32');alpha=patch[:,:,3:4]/255
  pre=np.concatenate([patch[:,:,:3]*alpha,alpha],axis=2);mx,my=self.mapping(amount,4)
  warped=cv2.remap(pre,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);warped=cv2.resize(warped,(patch.shape[1],patch.shape[0]),interpolation=cv2.INTER_AREA)
  aa=np.clip(warped[:,:,3:4],0,1);rgb=np.clip(warped[:,:,:3]/np.maximum(aa,1e-6),0,255)
  result=np.rint(np.concatenate([rgb,aa*255],axis=2)).astype('uint8')
  result[0]=patch[0];result[-1]=patch[-1];result[:,0]=patch[:,0];result[:,-1]=patch[:,-1]
  out[dy:dy+y1-y0,dx:dx+x1-x0]=result;return out

def load_mouths():return {(s[0],s[1]):Mouth(s) for s in SPECS}
if __name__=='__main__':
 mouths=load_mouths();board=Image.new('RGB',(1440,len(mouths)*230),'#c4d2c5');d=ImageDraw.Draw(board);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
 for i,((n,actor),m) in enumerate(mouths.items()):
  for j,value in enumerate([None,0,.7]):
   full=m.original.copy()
   if value is not None:
    x0,y0,x1,y1=m.box;full[y0:y1,x0:x1]=m.pixels(value)
   x0,y0,x1,y1=m.box;im=Image.fromarray(full).crop((x0-25,y0-40,x1+25,y1+22));im.thumbnail((460,195));im=im.resize((round(im.width*min(460/im.width,195/im.height)),round(im.height*min(460/im.width,195/im.height))))
   board.paste(im,(j*480,i*230+25));d.text((j*480+5,i*230+4),f'{n} {actor} '+('source' if value is None else 'rest' if value==0 else 'speech'),font=font,fill='black')
 board.save(R/'evidence/native-mouth-audit.jpg',quality=97)
