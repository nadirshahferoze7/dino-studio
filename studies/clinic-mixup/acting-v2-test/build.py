"""12-second speaking/listening study using original source pixels and recorded speech.
No scene-pose swaps. Restricted mouth/gaze deformations; fixed floor registration.
"""
from pathlib import Path
import json,math,sys,wave,subprocess
import numpy as np
from scipy.ndimage import map_coordinates,distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;C=R.parent;W,H=1280,720;FPS=24;DURATION=12
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n,b=False):return ImageFont.truetype(F.replace('.ttf','-Bold.ttf') if b else F,n)
def clean(p):
 a=np.array(Image.open(p).convert('RGBA'));inside=a[:,:,3]>150;depth=distance_transform_edt(inside);rim=inside&(depth<6);near=distance_transform_edt(depth<=6,return_distances=False,return_indices=True);a[rim,:3]=(a[rim,:3]*.28+a[near[0][rim],near[1][rim],:3]*.72);a[:,:,3]=np.minimum(a[:,:,3],np.clip((depth-.45)/1.6,0,1)*255);return a
bases={'Dino':clean(C/'art/dino/waiting.png'),'Nurse':clean(C/'art/nurse/speaks.png')}
lines=[dict(key='nurse-greeting',actor='Nurse',start=.6,end=4.175),dict(key='dino-identifies',actor='Dino',start=4.85,end=9.225)]
for l in lines:l['timing']=json.loads((C/'timing'/f"{l['key']}.json").read_text())
opens={'PP':0,'aa':.82,'E':.62,'I':.44,'O':.7,'U':.43,'FF':.18,'TH':.3,'DD':.16,'SS':.16,'nn':.14,'kk':.38,'RR':.35,'CH':.32}
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def speech(actor,t):
 l=next((l for l in lines if l['actor']==actor and l['start']<=t<l['end']),None)
 if not l:return 0
 ms=(t-l['start'])*1000;v=0;weights=0
 for c in l['timing']['cues']:
  w=float(smooth(1-abs(ms-c['start']-c['duration']*.45)/max(45,min(c['duration']*.65,100))));v+=opens.get(c['id'],.25)*w;weights+=w
 return v/max(1,weights)
y,x=np.mgrid[:400,:400]
# Register the edited closed-mouth candidate to the original sprite's body box.
raw=Image.open(R/'listening-source.png').convert('RGBA');arr=np.array(raw);mask=arr[:,:,3]>220
ys,xs=np.where(mask);box=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))
a=bases['Dino'];ys,xs=np.where(a[:,:,3]>220);target=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))
registered=Image.new('RGBA',(400,400));registered.paste(raw.crop(box).resize((target[2]-target[0],target[3]-target[1]),Image.Resampling.LANCZOS),target[:2])
registered.save(R/'listening-registered.png')
neutral=clean(R/'listening-registered.png').astype(float)
# The new registered listening artwork is the stable candidate base.
# Only its inner mouth area blends towards the previous speaking drawing.
patch=smooth((x-208)/13)*(1-smooth((x-292)/14))*smooth((y-104)/10)*(1-smooth((y-148)/13))
patch*=smooth((distance_transform_edt(a[:,:,3]>150)-5)/7)

def face(actor,t):
 a=bases[actor];ap=speech(actor,t);result=a.copy()
 if actor=='Dino':
  # Restricted crossfade between the closed rest artwork and original speech
  # mouth, driven by predicted visemes. This is a coarse two-mouth study.
  opening=float(smooth((ap-.05)/.37))
  weight=patch*opening
  result=np.rint(neutral).astype(np.uint8)
  result[:,:,:3]=np.rint(neutral[:,:,:3]*(1-weight[:,:,None])+a[:,:,:3]*weight[:,:,None]).astype(np.uint8)
  # Source-pixel eye shifts: slight attention towards the nurse, then answer.
  sx=x.astype(float);glance=.65*float(smooth(t/.35))-.4*float(smooth((t-4.35)/.35))
  for cx,cy,rx,ry in [(215,82,20,24),(273,66,12,17)]:sx-=glance*smooth(1-np.hypot((x-cx)/rx,(y-cy)/ry))
  for ch in range(3):result[:170,:,ch]=map_coordinates(result[:,:,ch],[y[:170],sx[:170]],order=1,mode='nearest')
 else:
  sy=y.astype(float);q=(x-188)/9;arc=np.sqrt(np.clip(1-q*q,0,1));top=142+1.5*arc;bot=142+7*arc;dest=top+(bot-top)*(.08+.85*ap)
  w=1-smooth((abs(q)-.75)/.3);within=(x>178)&(x<199)&(y>138)&(y<158)
  warped=np.where(y<top,y,np.where(y<dest,top+(y-top)*(bot-top)/np.maximum(dest-top,.01),bot+(y-dest)*(158-bot)/np.maximum(158-dest,.01)))
  sy=np.where(within,y+(warped-y)*w,sy)
  for ch in range(3):result[138:158,178:199,ch]=map_coordinates(a[:,:,ch],[sy[138:158,178:199],x[138:158,178:199]],order=1,mode='nearest')
 return Image.fromarray(result)
room=Image.open(C/'art/clinic-room.png').convert('RGB').resize((1280,853));room=room.crop((0,40,1280,760))
def draw_actor(im,actor,t,cx,foot,height,nod=0):
 p=face(actor,t);p=p.resize((height,height),Image.Resampling.LANCZOS)
 # Keep a constant canvas and baseline. Restrained acknowledgement is a tiny
 # whole-character rotation about the ankles, then exact neutral recovery.
 if nod:p=p.rotate(nod,Image.Resampling.BICUBIC,center=(height*.5,height*.91))
 im.paste(p,(round(cx-height/2),round(foot-height*.925)),p)
caps=[(.856,4.175,'Nurse','Hello, Dino. Can you tell me your name and birthday?'),(5.155,6.977,'Dino','My name is Dino Alder.'),(6.977,9.225,'Dino','My birthday is June twelfth.')]
def render(t):
 im=room.copy()
 # Same drawings throughout: expression and mouth respond within the artwork.
 nodD=.7*math.sin(math.pi*(t-4.2)/.5)**2 if 4.2<t<4.7 else 0
 nodN=-.6*math.sin(math.pi*(t-9.45)/.6)**2 if 9.45<t<10.05 else 0
 draw_actor(im,'Dino',t,373,702,650,nodD);draw_actor(im,'Nurse',t,1000,702,690,nodN)
 d=ImageDraw.Draw(im);d.rounded_rectangle((30,20,470,65),14,fill='#163b31');d.text((45,30),'ACTING STUDY · LISTEN / ANSWER',font=font(20,True),fill='#fff3ce')
 cap=next((c for c in caps if c[0]<=t<c[1]),None)
 if cap:
  d.rounded_rectangle((35,608,1245,708),15,fill='#122f29');d.text((57,618),cap[2].upper(),font=font(17,True),fill='#f6d291');d.text((57,649),cap[3],font=font(27,True),fill='#fff9e8')
 else:
  text='Dino listens.' if t<4.85 else 'The nurse listens.' if t<9.225 else 'Both settle after the answer.'
  d.rounded_rectangle((35,645,635,702),13,fill='#163b31');d.text((55,660),text,font=font(24),fill='#fff5d8')
 return im

def main():
 (R/'evidence').mkdir(exist_ok=True)
 board=Image.new('RGB',(1200,520),'#d4dfd8');d=ImageDraw.Draw(board)
 for i,(t,title) in enumerate([(1.5,'Dino listens'),(5.9,'Dino answers'),(10.5,'Dino settles')]):
  a=face('Dino',t);a=a.crop((145,27,315,165)).resize((374,304));board.paste(a,(i*400,40),a);d.text((i*400+10,370),title,font=font(23),fill='#153b2f')
 board.save(R/'evidence/mouth-check.jpg',quality=95)
 if '--faces' in sys.argv:return
 mix=np.zeros(DURATION*24000,dtype=np.float64)
 for l in lines:
  with wave.open(str(C/'audio'/f"{l['key']}.wav")) as w:a=np.frombuffer(w.readframes(w.getnframes()),'<i2')
  n=round(l['start']*24000);mix[n:n+len(a)]=a*10**(-1/20)
 with wave.open(str(R/'dialogue.wav'),'wb') as w:w.setparams((1,2,24000,0,'NONE','not compressed'));w.writeframes(np.rint(mix).astype('<i2').tobytes())
 p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-i',str(R/'dialogue.wav'),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t','12',str(R/'Dino_Acting_Exchange_v2.mp4')],stdin=subprocess.PIPE)
 for n in range(DURATION*FPS):p.stdin.write(render(n/FPS).tobytes())
 p.stdin.close();assert p.wait()==0
 for t in [1.5,5.9,8,10.5]:render(t).save(R/'evidence'/f'{t}.jpg',quality=92)
 (R/'performance.json').write_text(json.dumps({'duration':DURATION,'fps':FPS,'purpose':'Speaking/listening test, not a revised complete film','method':'Source-pixel mouth aperture and bounded gaze, no pose switching','dialogue':[{'key':l['key'],'start':l['start'],'end':l['end'],'speaker':l['actor']} for l in lines],'caption_cues':caps,'status':'candidate; requires visual review'},indent=2)+'\n')
 print('Rendered 12-second candidate',flush=True)
if __name__=='__main__':main()
