"""Gradient-domain matched rest face, native opaque cavity animation; no rectangular skin overlays."""
from pathlib import Path
import json
import numpy as np
import cv2
from PIL import Image
from scipy.ndimage import gaussian_filter1d
R=Path(__file__).resolve().parent;B=R.parent/'film-v2';S=R.parent/'storyboard-v1/frames'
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
def integrate(original,edit,box,search,seed,actor,shot):
 x0,y0,x1,y1=box;yy,xx=np.mgrid[y0:y1,x0:x1];qx0,qy0,qx1,qy1=search
 # Rounded support, without corners or straight rectangular edges.
 cx=(qx0+qx1)/2;cy=(qy0+qy1)/2;rx=(qx1-qx0)/2+7;ry=(qy1-qy0)/2+8
 ellipse=(((xx-cx)/rx)**2+((yy-cy)/ry)**2)<1
 rgb=original[y0:y1,x0:x1].astype(float)
 nose=((rgb[:,:,0]>150)&(rgb[:,:,0]-rgb[:,:,1]>50)&(rgb[:,:,2]>rgb[:,:,1]*.70)&(rgb[:,:,0]-rgb[:,:,2]>30)&(yy<seed[1]-7)).astype('uint8')
 if actor=='Dino':nose[:]=0
 nose=cv2.dilate(nose,np.ones((7,7),np.uint8))
 if actor=='Fox':nose|=np.uint8(((xx-266)/17)**2+((yy-403)/13)**2<1)
 # The support must remain inside the foreground's original silhouette.
 import json
 meta=json.loads((B/'assets/layers.json').read_text());rec=next(r for r in meta if r['shot']==shot and r['actor']==actor)
 layer=np.array(Image.open(B/rec['file']).convert('RGBA'));alpha=np.zeros(original.shape[:2],np.uint8);ox,oy=rec['origin'];alpha[oy:oy+layer.shape[0],ox:ox+layer.shape[1]]=layer[:,:,3]
 interior=cv2.distanceTransform(np.uint8(alpha>220),cv2.DIST_L2,5)[y0:y1,x0:x1]>4
 # Restrict the solve to the actual native/open and edited/closed lip region.
 # Skin beyond this narrow lip margin remains bit-identical; broad muzzle
 # lighting from a generated texture is never imported.
 seed_mask=np.zeros(ellipse.shape,np.uint8)
 area=(xx>=qx0)&(xx<qx1)&(yy>=qy0)&(yy<qy1)
 seed_mask[area&((rgb[:,:,1]<155)|(edit[:,:,1]<155))]=1
 seed_mask[nose>0]=0
 pts=cv2.findNonZero(seed_mask)
 tight=np.zeros_like(seed_mask)
 if pts is not None:cv2.fillConvexPoly(tight,cv2.convexHull(pts),1)
 tight=cv2.dilate(tight,np.ones((9,9),np.uint8))
 mask=np.uint8((tight>0)&ellipse&interior&(nose==0))*255
 # Solve the aligned discrete Poisson system directly; no clone-center or
 # bounding-box recentering. Native pixels are Dirichlet boundary values.
 from scipy.sparse import coo_matrix
 from scipy.sparse.linalg import splu
 mask=mask>0;mask[0]=mask[-1]=mask[:,0]=mask[:,-1]=False
 ys,xs=np.where(mask);count=len(xs);index=np.full(mask.shape,-1,int);index[ys,xs]=np.arange(count)
 rows=[np.arange(count)];cols=[np.arange(count)];values=[np.full(count,4.)]
 src=edit.astype(float);dst=original[y0:y1,x0:x1].astype(float);rhs=4*src[ys,xs]
 for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
  ny,nx=ys+dy,xs+dx;rhs-=src[ny,nx];inside=mask[ny,nx]
  rows.append(np.where(inside)[0]);cols.append(index[ny[inside],nx[inside]]);values.append(np.full(inside.sum(),-1.))
  rhs[~inside]+=dst[ny[~inside],nx[~inside]]
 matrix=coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),shape=(count,count)).tocsc()
 # Screen the solve against a skin-matched photographic guide. The native
 # boundary stays exact while the original open cavity cannot cast a dark halo.
 distance=cv2.distanceTransform(mask.astype('uint8'),cv2.DIST_L2,5)
 rim=(distance>1)&(distance<6)&(dst[:,:,1]>155)
 Y,X=np.mgrid[:mask.shape[0],:mask.shape[1]];design=np.stack([np.ones_like(X),(X-X.mean())/max(1,rx),(Y-Y.mean())/max(1,ry)],axis=2)
 if rim.sum()>12:
  coef=np.linalg.lstsq(design[rim],(dst-src)[rim],rcond=None)[0];guide=np.clip(src+np.einsum('hwk,kc->hwc',design,coef),0,255)
 else:guide=src
 from scipy.sparse import eye
 strength=.45;matrix=matrix+eye(count,format='csc')*strength;rhs+=strength*guide[ys,xs]
 solved=splu(matrix).solve(rhs);patch=dst.copy();patch[ys,xs]=np.clip(solved,0,255)
 result=original.copy();result[y0:y1,x0:x1]=np.rint(patch).astype('uint8')
 return result
class Mouth:
 def __init__(self,spec):
  n,actor,seed,search,*_=spec;self.shot=n;self.actor=actor;self.original=source(n);self.open=self.original.copy()
  # Integrate a matched expression in gradient space ONCE. This is a
  # nonrectangular, interior-only native face; no skin patch is faded per frame.
  if n==6 and actor=='Nurse':
   ax0,ay0,ax1,ay1=1180,340,1320,447
   edited=np.array(Image.open(B/'assets/nurse-ack-open.png').convert('RGB').resize((140,107),Image.Resampling.LANCZOS))
   self.open=integrate(self.original,edited,(ax0,ay0,ax1,ay1),search,seed,actor,n)
   neutral=self.original.copy()
  else:
   entry=next(e for e in json.loads((B/'assets/muzzle-atlas-map.json').read_text()) if e['shot']==n and e['actor']==actor)
   atlas=Image.open(B/'assets/muzzle-atlas-closed.png').convert('RGB').resize((1672,941),Image.Resampling.LANCZOS)
   ax0,ay0,ax1,ay1=entry['source_box']
   closed=np.array(atlas.crop(entry['atlas_box']).resize((ax1-ax0,ay1-ay0),Image.Resampling.LANCZOS))
   neutral=integrate(self.original,closed,(ax0,ay0,ax1,ay1),search,seed,actor,n)
  qx0,qy0,qx1,qy1=search
  x0=max(ax0,qx0-16);y0=max(ay0,qy0-12);x1=min(ax1,qx1+16);y1=min(ay1,qy1+15)
  self.box=(x0,y0,x1,y1);self.rest_crop=neutral[y0:y1,x0:x1].copy();self.open_crop=self.open[y0:y1,x0:x1].copy()
  self.rest=neutral;rgb=self.original[y0:y1,x0:x1].astype(float);yy,xx=np.mgrid[y0:y1,x0:x1]
  self.nose=(rgb[:,:,0]>150)&(rgb[:,:,0]-rgb[:,:,1]>50)&(rgb[:,:,2]>rgb[:,:,1]*.70)&(rgb[:,:,0]-rgb[:,:,2]>30)&(yy<seed[1]-7)
  if actor=='Dino':self.nose[:]=False
  self.nose=cv2.dilate(self.nose.astype('uint8'),np.ones((7,7),np.uint8))>0
  if actor=='Fox':self.nose|=(((xx-266)/17)**2+((yy-403)/13)**2)<1
  # Identify the original opaque opening, excluding adjacent cheeks/nostrils.
  crop=self.open[qy0:qy1,qx0:qx1];dark=np.uint8(crop[:,:,1]<155)
  _,labs,stats,_=cv2.connectedComponentsWithStats(dark)
  sx,sy=seed[0]-qx0,seed[1]-qy0;chosen=int(labs[sy,sx])
  if not chosen:
   ids=[i for i in range(1,len(stats)) if stats[i,4]>15]
   chosen=min(ids,key=lambda i:(stats[i,0]+stats[i,2]/2-sx)**2+(stats[i,1]+stats[i,3]/2-sy)**2)
  component=np.uint8(labs==chosen)
  self.cavity=np.zeros(self.rest_crop.shape[:2],dtype='float32')
  self.cavity[qy0-y0:qy1-y0,qx0-x0:qx1-x0]=component
  self.cavity=cv2.GaussianBlur(self.cavity,(3,3),.45)
  self.columns=[]
  for col in range(component.shape[1]):
   rows=np.where(component[:,col]>0)[0]
   if len(rows)<3:continue
   top,bottom=int(rows.min()+qy0-y0),int(rows.max()+qy0-y0);cx=col+qx0-x0
   if bottom-top<3:continue
   lo=max(0,seed[1]-y0-6);hi=min(y1-y0,seed[1]-y0+9)
   green=self.rest_crop[lo:hi,cx,1].astype(float);green[self.nose[lo:hi,cx]]=255
   centre=float(np.argmin(green)+lo)
   self.columns.append((cx,top,bottom,centre))
  self.nose_preserved=np.array_equal(self.rest_crop[self.nose],self.original[y0:y1,x0:x1][self.nose])
 def pixels(self,amount):
  amount=float(np.clip(amount,0,.9));out=self.rest_crop.copy()
  if amount<.015:return out
  h,w=out.shape[:2];xx,yy=np.meshgrid(np.arange(w),np.arange(h));sy=yy.astype(np.float32)
  cs=np.array(self.columns,float)
  if len(cs)<3:return out
  cols=np.arange(w);valid=(cols>=cs[:,0].min())&(cols<=cs[:,0].max())
  top=gaussian_filter1d(np.interp(cols,cs[:,0],cs[:,1]),1.8)
  bottom=gaussian_filter1d(np.interp(cols,cs[:,0],cs[:,2]),1.8)
  fit=cs[3:-3] if len(cs)>10 else cs
  # A robust single lip curve prevents individual columns making sharp spikes.
  coef=np.polyfit(fit[:,0],fit[:,3],1); residual=np.abs(np.polyval(coef,fit[:,0])-fit[:,3]);good=fit[residual<max(2,np.median(residual)*2)]
  if len(good)>3:coef=np.polyfit(good[:,0],good[:,3],2)
  centre=np.polyval(coef,cols)
  if self.actor=='Fox':centre=424-self.box[1]+.03*(cols+self.box[0]-255)
  height=np.maximum((bottom-top)*amount,.01)
  if self.actor=='Nurse':height=np.minimum(height,10*amount+.1)
  if self.actor=='Fox':
   arc=np.sqrt(np.clip(1-((cols+self.box[0]-255)/20)**2,0,1));height=np.minimum(height,10*amount*arc+.01)
  dt=centre-.28*height;db=centre+.72*height
  inside=(yy>=dt[None,:])&(yy<=db[None,:])&valid[None,:]
  mapped=top[None,:]+(yy-dt[None,:])*(bottom-top)[None,:]/height[None,:]
  sy=np.where(inside,mapped,sy).astype(np.float32)
  edge=np.minimum(yy-dt[None,:],db[None,:]-yy)
  horizontal=smooth((cols-cs[0,0])/3)*(1-smooth((cols-cs[-1,0]+3)/3))
  mask=smooth(np.maximum(edge,0)/1.1)*horizontal[None,:]*valid[None,:];mask[self.nose]=0
  sample=cv2.remap(self.open_crop,xx.astype(np.float32),sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  source_coverage=cv2.remap(self.cavity,xx.astype(np.float32),sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
  mask*=source_coverage
  return np.rint(out*(1-mask[:,:,None])+sample*mask[:,:,None]).astype('uint8')
 def paint(self,layer,origin,amount):
  x0,y0,x1,y1=self.box;dx=x0-origin[0];dy=y0-origin[1]
  if dx<0 or dy<0 or dx+x1-x0>layer.shape[1] or dy+y1-y0>layer.shape[0]:return layer
  out=layer.copy();out[dy:dy+y1-y0,dx:dx+x1-x0,:3]=self.pixels(amount);return out

def load_mouths():
 return {(s[0],s[1]):Mouth(s) for s in SPECS+[(6,'Nurse',(1241,407),(1225,397,1270,425),1,[],[])]}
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
  assert getattr(m,"nose_preserved",True)
 board.save(R/'evidence/face-aperture-review.jpg',quality=96)
 print('Mouth controls:',len(mouths),'nose preservation passed')
