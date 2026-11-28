from PIL import Image,ImageDraw
import cv2,numpy as np,json,hashlib,pathlib
P=pathlib.Path(__file__).parent
src=P/'a_clean_white_background_with_a_neat_4_2_grid_of_e.png'
im=np.array(Image.open(src).convert('RGB'))
frames=[im[i//4*512:(i//4+1)*512,i%4*384:(i%4+1)*384].copy() for i in range(8)]
base=frames[0]; yy,xx=np.mgrid[:512,:384]
# Fit translation only to the invariant body and upper face. Exclude mouth from alignment.
mask=np.ones((512,384),np.uint8)*255; mask[125:221,185:350]=0
mask[:10]=mask[-10:]=0;mask[:,:10]=mask[:,-10:]=0
ref=cv2.cvtColor(base,cv2.COLOR_RGB2GRAY)
# Smooth compact mask around lower muzzle, preserve upper muzzle, nostrils, eyes and full body.
# Exact support bound, with feathered lower cheek boundary.
def ramp(v,lo,hi):
 z=np.clip((v-lo)/(hi-lo),0,1);return z*z*(3-2*z)
a=ramp(xx,192,216)* (1-ramp(xx,306,334))*ramp(yy,126,145)*(1-ramp(yy,199,218))
# Keep all pixels outside the original silhouette and leave a continuous outer cheek contour.
# Lower jaw can move within the mouth ROI, but no outside pixels are touched.
fg=(np.min(base,axis=2)<220).astype(np.uint8)
dist=cv2.distanceTransform(fg,cv2.DIST_L2,5)
a*=ramp(dist,2,11)
new=[base]; align=[]
for i,f in enumerate(frames[1:],1):
 g=cv2.cvtColor(f,cv2.COLOR_RGB2GRAY); m=np.eye(2,3,dtype=np.float32)
 cc,m=cv2.findTransformECC(ref,g,m,cv2.MOTION_TRANSLATION,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,150,1e-6),mask,5)
 w=cv2.warpAffine(f,m,(384,512),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
 out=np.round(base*(1-a[...,None])+w*a[...,None]).astype(np.uint8)
 assert np.array_equal(out[a==0],base[a==0]);new.append(out);align.append({'pose':i,'dx':float(m[0,2]),'dy':float(m[1,2]),'correlation':float(cc)})
# save full character atlas, and actual crop comparison
atlas=np.concatenate([np.concatenate(new[:4],axis=1),np.concatenate(new[4:],axis=1)],axis=0)
Image.fromarray(atlas).save(P/'DINO_v0.9.1a_stable_poses.png')
board=Image.new('RGB',(8*192,2*126),'white');d=ImageDraw.Draw(board)
for i in range(8):
 for j,arr in enumerate([frames[i],new[i]]):
  crop=Image.fromarray(arr[110:220,170:350]).resize((180,110));board.paste(crop,(i*192,j*126));d.text((i*192+2,j*126+110),('original' if j==0 else 'stabilized')+' '+str(i),fill='black')
board.save(P/'DINO_v0.9.1a_mouth_comparison.png')
manifest=json.loads((P/'dino-talk-manifest.json').read_text());manifest['version']='v0.9.1a-study';manifest['status']='experimental local mouth compositing on positively reviewed but noncanonical speech sheet; silent';manifest['alignment']=align;manifest['source_sha256']=hashlib.sha256(src.read_bytes()).hexdigest();manifest['atlas_sha256']=hashlib.sha256((P/'DINO_v0.9.1a_stable_poses.png').read_bytes()).hexdigest()
seq=[];t=0;end=0
for c in manifest['cues']:
 t+=c['seconds'];n=round(t*24);seq.extend([new[manifest['poses'].index(c['pose'])]]*(n-end));end=n
assert np.array_equal(seq[0],seq[-1]);assert all(np.array_equal(f[a==0],base[a==0]) for f in seq)
imgs=[Image.fromarray(f) for f in seq];imgs[0].save(P/'DINO_v0.9.1a_talking.gif',save_all=True,append_images=imgs[1:],duration=42,loop=0,disposal=2)
manifest['qa']={'frames':len(seq),'seconds':t,'outside_mask_exact':True,'start_end_exact':True,'changed_pixels_each_pose':[int(np.any(f!=base,axis=2).sum()) for f in new],'mask_bounds':[192,126,334,218]}
(P/'DINO_v0.9.1a_manifest.json').write_text(json.dumps(manifest,indent=2));print(json.dumps(manifest['qa']),align)