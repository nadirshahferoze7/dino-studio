"""12-second speaking/listening study using original source pixels and recorded speech.
No scene-pose swaps. Restricted mouth/gaze deformations; fixed floor registration.
"""
from pathlib import Path
import json,math,sys,wave,subprocess
import numpy as np
from scipy.ndimage import map_coordinates,distance_transform_edt,gaussian_filter1d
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
# Authored syllabic envelope: nearby vowel cues form one opening; brief
# consonants do not close/reopen the mouth. Smooth the result at 240 Hz.
RATE=240
curves={}
syllables={}
for line in lines:
 events=[]
 for c in line['timing']['cues']:
  if c['id'] not in ['aa','E','I','O','U','RR']:continue
  center=(c['start']+c['duration']*.45)/1000
  strength=opens.get(c['id'],.4)
  if events and center-events[-1][0]<.19:
   old=events[-1];events[-1]=((old[0]+center)/2,max(old[1],strength))
  else:events.append((center,strength))
 n=round((line['end']-line['start'])*RATE)+1;tt=np.arange(n)/RATE;env=np.zeros(n)
 for center,strength in events:
  # Broad pulse with no abrupt closing at the consonant boundary.
  env=np.maximum(env,(.30+.24*strength)*np.exp(-.5*((tt-center)/.115)**2))
 env=gaussian_filter1d(env,.055*RATE)
 first=line['timing']['raw']['wtimes'][0]/1000
 end=min(line['end']-line['start'],max(c['start']+c['duration'] for c in line['timing']['cues'])/1000)
 env*=smooth((tt-first+.06)/.12)*(1-smooth((tt-end+.02)/.12))
 curves[line['actor']]=env;syllables[line['actor']]=[round(v[0],3) for v in events]
def speech(actor,t):
 line=next((l for l in lines if l['actor']==actor and l['start']<=t<l['end']),None)
 if not line:return 0.
 return float(np.interp((t-line['start'])*RATE,np.arange(len(curves[actor])),curves[actor]))
def pulse(t,start,peak,end):
 return float(smooth((t-start)/(peak-start))*(1-smooth((t-peak)/(end-peak))))

def performance(actor,t):
 if actor=='Dino':
  # Eyes move towards the thought break before the head follows.
  thought=pulse(t,4.02,4.3,4.78)
  recall=pulse(t,6.72,6.93,7.26)
  attention=pulse(t,.4,1.0,4.1)
  answer=pulse(t,4.48,5.35,9.65)
  nod=pulse(t,4.22,4.48,4.92)
  emphasis=pulse(t,7.32,7.7,8.32)
  return dict(gx=-1.7*thought-.8*recall,gy=1.9*thought-1.0*recall,
   angle=1.25*nod+.55*emphasis-.45*attention,
   lean=1.7*attention+2.3*answer,breath=.3*pulse(t,4.4,4.72,5.2),
   hand=1.5*emphasis)
 # The nurse acknowledges the completed name and then the completed answer.
 question=pulse(t,.46,1.25,4.35)
 nod1=pulse(t,6.45,6.7,7.03);nod2=pulse(t,9.3,9.66,10.2)
 listening=pulse(t,4.42,5.1,9.55)
 return dict(gx=.65*listening,gy=.35*nod1+.7*nod2,
  angle=-.75*nod1-1.2*nod2+.35*question,
  lean=-1.7*question-2.0*listening,breath=0.,hand=2.1*question)
y,x=np.mgrid[:400,:400]
# Register the edited closed-mouth candidate to the original sprite's body box.
raw=Image.open(C/'acting-v2-test/listening-source.png').convert('RGBA');arr=np.array(raw);mask=arr[:,:,3]>220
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
  # Move the existing opaque mouth pixels into a smaller aperture. A
  # narrow edge feather connects the mouth to the accepted resting muzzle;
  # opening controls geometry rather than making the mouth translucent.
  opening=min(.58,ap)
  result=np.rint(neutral).astype(np.uint8)
  if opening>.01:
   src=bases['Dino'];sy=y.astype(float);mask=np.zeros((400,400),float)
   cy=gaussian_filter1d(np.argmin(neutral[115:141,:,1],axis=0).astype(float)+115,1.5)
   for col in range(232,292):
    dark=np.where(src[109:151,col,1]<145)[0]+109
    if len(dark)<3:continue
    top,bottom=float(min(dark)),float(max(dark))
    if bottom-top<3:continue
    height=(bottom-top)*opening
    dest_top=cy[col]-.3*height;dest_bottom=cy[col]+.7*height
    region=(y[:,col]>=dest_top)&(y[:,col]<=dest_bottom)
    sy[region,col]=top+(y[region,col]-dest_top)/max(height,.01)*(bottom-top)
    edge=np.minimum(y[:,col]-dest_top,dest_bottom-y[:,col])
    mask[:,col]=smooth(np.maximum(0,edge)/.9)*float(smooth((col-232)/5)*(1-smooth((col-287)/5)))
   for ch in range(3):
    sampled=map_coordinates(src[:,:,ch],[sy,x],order=1,mode='nearest')
    result[:,:,ch]=np.rint(neutral[:,:,ch]*(1-mask)+sampled*mask).astype(np.uint8)
  # Eyes are animated after the resting/speaking face has been assembled.
 else:
  sy=y.astype(float);q=(x-188)/9;arc=np.sqrt(np.clip(1-q*q,0,1));top=142+1.5*arc;bot=142+7*arc;dest=top+(bot-top)*(.08+.85*ap)
  w=1-smooth((abs(q)-.75)/.3);within=(x>178)&(x<199)&(y>138)&(y<158)
  warped=np.where(y<top,y,np.where(y<dest,top+(y-top)*(bot-top)/np.maximum(dest-top,.01),bot+(y-dest)*(158-bot)/np.maximum(158-dest,.01)))
  sy=np.where(within,y+(warped-y)*w,sy)
  for ch in range(3):result[138:158,178:199,ch]=map_coordinates(a[:,:,ch],[sy[138:158,178:199],x[138:158,178:199]],order=1,mode='nearest')
 perf=performance(actor,t);sx=x.astype(float);sy=y.astype(float)
 eyes=[(215,92,22,24),(279,76,12,18)] if actor=='Dino' else [(207,122,12,13),(179,119,7,10)]
 for cx,cy,rx,ry in eyes:
  mask=smooth(1-np.hypot((x-cx)/rx,(y-cy)/ry));sx-=perf['gx']*mask;sy-=perf['gy']*mask
 for ch in range(3):result[:170,:,ch]=map_coordinates(result[:,:,ch],[sy[:170],sx[:170]],order=1,mode='nearest')
 return Image.fromarray(result)
room=Image.open(C/'art/clinic-room.png').convert('RGB').resize((1280,853));room=room.crop((0,40,1280,760))
# Body performance uses one continuous drawing. All upper-body parts inherit
# pelvis/torso motion; local neck and arm articulation is applied on top.
# Ground contact rows have exactly zero displacement.
def track(t,keys):
 from scipy.interpolate import PchipInterpolator
 return float(PchipInterpolator([k[0] for k in keys],[k[1] for k in keys])(np.clip(t,0,12)))
def body_controls(actor,t):
 if actor=='Dino':
  shift=track(t,[(0,0),(1.8,.65),(3.4,.8),(4.35,.35),(5.4,-.65),(7.7,-.35),(9.8,.45),(12,.3)])
  tilt=track(t,[(0,0),(1.4,.65),(3.6,.55),(4.35,.1),(5.65,.8),(8.1,.65),(10.3,.15),(12,.25)])
  breath=.58*pulse(t,.15,1.55,3.65)+.72*pulse(t,4.05,4.65,5.4)+.46*pulse(t,9.35,10.45,12.4)
  return dict(shift=shift,tilt=tilt,breath=breath,arm=0.,wrist=0.)
 shift=track(t,[(0,0),(1.25,-.9),(3.1,-.6),(4.5,.35),(6.5,.7),(8.5,.1),(10.1,-.45),(12,-.3)])
 tilt=track(t,[(0,0),(1.3,-.7),(3.15,-.45),(4.9,-.15),(7.0,-.6),(9.35,-.35),(11.0,-.15),(12,-.1)])
 breath=.66*pulse(t,0,.85,2.1)+.5*pulse(t,4.2,5.7,7.5)+.52*pulse(t,8.5,10.1,12.9)
 # Question gesture rises once, lowers into listening, then acknowledges.
 arm=track(t,[(0,0),(.9,1.7),(2.0,-1.1),(3.1,2.3),(4.7,4.2),(8.8,3.8),(9.8,2.7),(12,3.5)])
 wrist=2.1*pulse(t,1.0,1.65,2.45)-1.8*pulse(t,2.5,3.15,4.2)
 return dict(shift=shift,tilt=tilt,breath=breath,arm=arm,wrist=wrist)
def rotate_delta(px,py,cx,cy,degrees):
 a=math.radians(degrees);dx=px-cx;dy=py-cy
 return (math.cos(a)-1)*dx-math.sin(a)*dy, math.sin(a)*dx+(math.cos(a)-1)*dy
def capsule(px,py,a,b,radius):
 vx=b[0]-a[0];vy=b[1]-a[1]
 u=np.clip(((px-a[0])*vx+(py-a[1])*vy)/(vx*vx+vy*vy),0,1)
 dist=np.hypot(px-(a[0]+u*vx),py-(a[1]+u*vy))
 return 1-smooth((dist-radius*.5)/(radius*.9))
def body_field(actor,t):
 ctrl=body_controls(actor,t);perf=performance(actor,t)
 hip=(224,283) if actor=='Dino' else (207,267)
 neck=(232,157) if actor=='Dino' else (204,164)
 # The pelvis shift diminishes through the legs to locked soles.
 planted=1-smooth((y-(294 if actor=='Dino' else 280))/57)
 torso=1-smooth((y-hip[1])/55)
 dx=np.full(x.shape,ctrl['shift'])*planted;dy=np.zeros(x.shape)
 rx,ry=rotate_delta(x,y,*hip,ctrl['tilt'])
 dx+=rx*torso;dy+=ry*torso
 # Chest expands from its centre; shoulders lift, neck and head follow.
 chest_y=204 if actor=='Dino' else 206
 chest=np.exp(-((y-chest_y)/66)**2)
 dx+=(x-hip[0])*.004*ctrl['breath']*chest*torso
 dy-=ctrl['breath']*(.4+.6*chest)*torso
 # Neck bend fades through the shoulders instead of sliding the face.
 head=1-smooth((y-neck[1]+13)/42)
 rx,ry=rotate_delta(x,y,*neck,-perf['angle']*.8)
 dx+=rx*head;dy+=ry*head
 if actor=='Nurse':
  # Capsules overlap the sleeves: forearm rotation propagates to each hand.
  # Both arms inherit the torso motion before these small joint adjustments.
  left=capsule(x,y,(174,187),(143,210),22)*(1-smooth((x-176)/14))
  right=capsule(x,y,(238,192),(213,225),24)*smooth((x-190)/20)
  rx,ry=rotate_delta(x,y,178,182,-ctrl['arm'])
  dx+=rx*left;dy+=ry*left
  rx,ry=rotate_delta(x,y,235,182,ctrl['arm']*.65)
  dx+=rx*right;dy+=ry*right
  fore=capsule(x,y,(161,216),(136,205),13)*(1-smooth((x-155)/20))
  rx,ry=rotate_delta(x,y,165,216,ctrl['wrist'])
  dx+=rx*fore;dy+=ry*fore
 else:
  # Hands rest on the hips in this accepted drawing: keep hand/hip contact.
  # Tail follows the torso with smaller delayed secondary motion.
  tail=(1-smooth((x-139)/35))*smooth((y-185)/32)*(1-smooth((y-270)/35))
  dy+=.65*ctrl['shift']*tail
 dx*=planted;dy*=planted
 return dx,dy
def body(actor,t):
 im=np.array(face(actor,t));dx,dy=body_field(actor,t)
 sx=x.astype(float)-dx;sy=y.astype(float)-dy
 # Invert the smooth deformation field; one resample preserves connected art.
 for _ in range(2):
  sx=x-map_coordinates(dx,[sy,sx],order=1,mode='nearest')
  sy=y-map_coordinates(dy,[sy,sx],order=1,mode='nearest')
 # Premultiplied colour prevents bright edge fringes during interpolation.
 alpha=im[:,:,3].astype(float)/255
 out=np.empty_like(im);a=map_coordinates(alpha,[sy,sx],order=1,mode='constant',cval=0)
 for ch in range(3):
  p=map_coordinates(im[:,:,ch]*alpha,[sy,sx],order=1,mode='constant',cval=0)
  out[:,:,ch]=np.rint(np.clip(p/np.maximum(a,1e-6),0,255)).astype(np.uint8)
 out[:,:,3]=np.rint(a*255).astype(np.uint8)
 return Image.fromarray(out)
def draw_actor(im,actor,t,cx,foot,height):
 p=body(actor,t).resize((height,height),Image.Resampling.LANCZOS)
 im.paste(p,(round(cx-height/2),round(foot-height*.925)),p)
caps=[(.856,4.175,'Nurse','Hello, Dino. Can you tell me your name and birthday?'),(5.155,6.977,'Dino','My name is Dino Alder.'),(6.977,9.225,'Dino','My birthday is June twelfth.')]
def render(t):
 im=room.copy()
 draw_actor(im,'Dino',t,373,702,650);draw_actor(im,'Nurse',t,1000,702,690)
 d=ImageDraw.Draw(im);d.rounded_rectangle((30,20,470,65),14,fill='#163b31');d.text((45,30),'CONVERSATION · CONNECTED BODY',font=font(20,True),fill='#fff3ce')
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
 p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-i',str(R/'dialogue.wav'),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t','12',str(R/'Dino_Conversation_v4.mp4')],stdin=subprocess.PIPE)
 for n in range(DURATION*FPS):p.stdin.write(render(n/FPS).tobytes())
 p.stdin.close();assert p.wait()==0
 for t in [1.5,5.9,8,10.5]:render(t).save(R/'evidence'/f'{t}.jpg',quality=92)
 (R/'performance.json').write_text(json.dumps({'duration':DURATION,'fps':FPS,'purpose':'Speaking/listening test, not a revised complete film','method':'Inherited v3 face/voice; planted feet, pelvis-led weight shifts, linked torso/neck/shoulder breath and arm follow-through','syllable_centers':syllables,'dialogue':[{'key':l['key'],'start':l['start'],'end':l['end'],'speaker':l['actor']} for l in lines],'caption_cues':caps,'status':'candidate; requires visual review'},indent=2)+'\n')
 print('Rendered conversation v4',flush=True)
if __name__=='__main__':main()
