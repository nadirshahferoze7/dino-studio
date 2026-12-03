"""Storyboard-directed limited 2.5D clinic film; all voices are existing original PCM.
Run: PYTHONPATH=<opencv install folder> python3 build.py [--stills|--range START END]
"""
from pathlib import Path
import json,math,sys,subprocess,wave,hashlib
import numpy as np
import cv2
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw,ImageFont
from face_controls import load_mouths,smooth
R=Path(__file__).resolve().parent;C=R.parent;W,H=1600,900;FPS=24;DURATION=55
cv2.setNumThreads(2)
DATA=json.loads((C/'film-v1/scene-list.json').read_text());mouths=load_mouths()
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n,b=False):return ImageFont.truetype(FONT.replace('.ttf','-Bold.ttf') if b else FONT,n)
def pulse(t,a,b,c):return float(smooth((t-a)/(b-a))*(1-smooth((t-b)/(c-b))))
def track(t,keys):return float(PchipInterpolator(*zip(*keys))(np.clip(t,keys[0][0],keys[-1][0])))
ROOM=Image.open(R/'assets/clinic-clean-plate.png').convert('RGB').resize((1672,941),Image.Resampling.LANCZOS)
# A stable environment and floor shadow keep the eye on the acting.
shadow=Image.new('RGBA',ROOM.size);d=ImageDraw.Draw(shadow)
d.ellipse((441,880,735,920),fill=(61,43,26,44));d.ellipse((1215,885,1402,924),fill=(61,43,26,38))
from PIL import ImageFilter
shadow=shadow.filter(ImageFilter.GaussianBlur(10));ROOM.paste(shadow,(0,0),shadow)
RECORDS=json.loads((R/'assets/layers.json').read_text());LAYERS={}
# Per-pose eye centers, matched to the actual artwork. Bounded pixel warps
# stay inside each eye; no replacement iris or sliding eyebrows.
EYES={
 'Dino':{1:[(548,335,42,43),(683,304,17,29)],2:[(548,335,42,43),(683,304,17,29)],3:[(570,342,43,43),(696,309,17,29)],4:[(552,357,43,43),(679,339,17,32)],5:[(585,344,74,81),(755,300,24,60)],6:[(597,343,41,42),(718,314,16,28)],7:[(579,349,42,42),(702,318,17,29)],8:[(585,344,74,81),(755,300,24,60)],9:[(559,336,42,43),(689,306,17,29)],10:[(590,342,42,43),(708,315,17,29)]},
 'Nurse':{1:[(1282,348,15,21),(1343,353,23,23)],2:[(1225,336,13,20),(1286,347,23,23)],3:[(1260,344,14,20),(1324,350,23,23)],4:[(1222,368,15,20),(1285,370,24,22)],5:[(1179,350,18,30),(1304,380,34,31)],6:[(1215,327,13,20),(1274,337,23,23)],7:[(1215,379,15,20),(1283,382,24,22)],8:[(1179,350,18,30),(1304,380,34,31)],9:[(1285,342,15,20),(1346,351,23,23)],10:[(1232,341,14,20),(1294,351,23,23)]},
 'Fox':{1:[(228,380,11,15),(276,379,9,14)],10:[(236,380,11,15),(281,378,9,14)]}}
for rec in RECORDS:
 a=np.array(Image.open(R/rec['file']).convert('RGBA'));oy,ox=rec['origin'][1],rec['origin'][0];yy,xx=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32');gx=xx+ox;gy=yy+oy;actor=rec['actor'];close=rec['shot'] in [5,8]
 hip=(570,760) if actor=='Dino' else (1300,734) if actor=='Nurse' else (220,545)
 neck=(620,470) if actor=='Dino' else (1290,450) if actor=='Nurse' else (250,439)
 if close:hip=(570,1120) if actor=='Dino' else (1360,1110);neck=(610,565) if actor=='Dino' else (1300,560)
 planted=1-smooth((gy-780)/115) if not close and actor!='Fox' else np.ones_like(gy)
 if actor=='Fox':planted=1-smooth((gy-510)/95)
 torso=1-smooth((gy-hip[1])/85);head=1-smooth((gy-neck[1]+20)/65)
 LAYERS[(rec['shot'],actor)]=dict(rec=rec,a=a,x=xx,y=yy,gx=gx,gy=gy,hip=hip,neck=neck,planted=planted,torso=torso,head=head)
# Group nearby vowels into smooth syllables. Speech ends in closed-mouth stillness.
CURVES={};SYLLABLES={}
for line in DATA['dialogue']:
 timing=json.loads((C/'timing'/f"{line['key']}.json").read_text());events=[]
 for cue in timing['cues']:
  if cue['id'] not in ['aa','E','I','O','U','RR']:continue
  center=(cue['start']+cue['duration']*.45)/1000
  strength={'aa':.82,'E':.62,'I':.44,'O':.7,'U':.43,'RR':.35}[cue['id']]
  if events and center-events[-1][0]<.19:events[-1]=((events[-1][0]+center)/2,max(events[-1][1],strength))
  else:events.append((center,strength))
 tt=np.arange(round((line['end']-line['start'])*240)+1)/240;env=np.zeros(len(tt))
 for center,strength in events:env=np.maximum(env,(.46+.38*strength)*np.exp(-.5*((tt-center)/.115)**2))
 env=gaussian_filter1d(env,240*.055)
 first=timing['raw']['wtimes'][0]/1000;end=max(c['start']+c['duration'] for c in timing['cues'])/1000
 env*=smooth((tt-first+.055)/.12)*(1-smooth((tt-end+.02)/.12))
 CURVES[line['key']]=(tt,env);SYLLABLES[line['key']]=[round(e[0],3) for e in events]
def speech(actor,t):
 line=next((l for l in DATA['dialogue'] if l['speaker']==actor and l['start']<=t<l['end']),None)
 return float(np.interp(t-line['start'],*CURVES[line['key']])) if line else 0.
def shot(t):
 if t<3:return 2,1,1,'establish'
 if t<6.05:return 1,1,1,'arrival'
 if t<10.5:return 2,2,1,'greeting'
 if t<15.6:return 3,3,1,'identity'
 if t<19:return 4,4,1,'card'
 if t<27:return 5,5,1,'compare'
 if t<32.3:return 6,6,1,'speak-up'
 if t<34.4:return 6,6,1,'acknowledge'
 if t<38.4:return 7,7,1,'recheck'
 if t<42.3:return 8,8,1,'match'
 if t<45:return 9,9,1,'relief'
 return 10,10,10,'other-patient' if t<49.2 else 'ending'
# Slow, nonperiodic weight changes, inherited by shoulders, arms and head.
SHIFT={'Dino':[(0,0),(2.6,.8),(5.4,-.3),(8.5,1.0),(10.2,.3),(13,-.6),(16,.5),(19,0),(27,0),(29,1.3),(32,.2),(35,-.7),(38,.1),(42,.3),(45,-.4),(49,.7),(55,.2)],'Nurse':[(0,0),(3,-.7),(6,.3),(8,-.8),(10,.2),(13,-.6),(16,.6),(19,0),(27,0),(30,-.8),(33,-.4),(36,.5),(38,0),(42,0),(45,-.3),(49,.6),(55,.1)],'Fox':[(0,0),(8,.3),(17,-.2),(27,.1),(37,-.3),(45,0),(47,.8),(50,.2),(55,0)]}
BLINKS={'Dino':[2.1,8.6,16.1,23.8,35,43.7,51.4],'Nurse':[5.7,10,18.7,22.2,31.8,39.2,47.4,53],'Fox':[7.5,20.5,33.9,48.6]}
def control(actor,t,close=False):
 shift=track(t,SHIFT[actor]);gx=gy=nod=gesture=0.
 if actor=='Dino':
  nod=.7*pulse(t,9.7,10.05,10.48)+.6*pulse(t,40.55,40.9,41.4)
  nod+=.45*pulse(t,29.8,30.2,30.9)
  recall=pulse(t,12.2,12.6,13.25);gx=-1.6*recall;gy=.7*recall
  if 19<=t<27:gx=-2.1*pulse(t,21.1,22.3,24.9);gy=1.1*pulse(t,20,21.4,25.9)
  gesture=.6*pulse(t,3.3,3.8,5.4)+.7*pulse(t,11.1,11.6,12.6)+1.0*pulse(t,27.5,28.0,29.7)
  breath=.6*pulse(t,9.8,10.4,11.2)+.5*pulse(t,26.3,26.95,27.7)+.65*pulse(t,41.9,42.4,43.4)
 else:
  nod=(-.85*pulse(t,15.0,15.35,15.8)-.7*pulse(t,32.35,32.9,33.5)) if actor=='Nurse' else .45*pulse(t,46.2,46.55,47.2)
  gesture=.75*pulse(t,6.3,7.5,9.8)+.5*pulse(t,16.0,16.5,18.5) if actor=='Nurse' else .8*pulse(t,45.3,45.8,48.8)
  breath=.45*pulse(t,5.6,6.1,7)+.4*pulse(t,31.9,32.5,33.4) if actor=='Nurse' else .4*pulse(t,44.8,45.25,46)
  gx=.5*pulse(t,10.5,11.2,15);gy=.4*pulse(t,14.8,15.3,15.7)
 # Asynchronous quiet breaths, no persistent sine-wave bobbing.
 offsets={'Dino':0,'Nurse':1.7,'Fox':3.2};q=t-offsets[actor]
 for start in [0,7.8,17.4,24.9,35.4,46.4,52.8]:breath+=.35*pulse(q,start,start+1.1,start+2.7)
 tilt=shift*.19
 if close:shift*=.25;tilt*=.2;gesture=0;breath*=.4
 return shift,tilt,breath,nod,gesture,gx,gy

def animate(actor,n,t):
 q=LAYERS[n,actor];a=q['a'];origin=q['rec']['origin'];close=n in [5,8]
 if (n,actor) in mouths:a=mouths[n,actor].paint(a,origin,speech(actor,t))
 else:a=a.copy()
 shift,tilt,breath,nod,gesture,gazeX,gazeY=control(actor,t,close)
 # Gaze shifts are localized; eyebrows and outline remain fixed.
 for cx,cy,rx,ry in EYES[actor].get(n,[]):
  x0=max(0,int(cx-rx-3-origin[0]));x1=min(a.shape[1],int(cx+rx+4-origin[0]));y0=max(0,int(cy-ry-3-origin[1]));y1=min(a.shape[0],int(cy+ry+4-origin[1]))
  if x1<=x0 or y1<=y0:continue
  yy,xx=np.mgrid[y0:y1,x0:x1].astype('float32');rad=((xx+origin[0]-cx)/rx)**2+((yy+origin[1]-cy)/ry)**2;weight=smooth((1-rad)/.65)
  patch=a[y0:y1,x0:x1,:3].copy();mx=xx-x0-gazeX*weight;my=yy-y0-gazeY*weight
  patch=cv2.remap(patch,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  # Brief upper-lid movements. Restrained partial blinks avoid inventing a
  # full closed eye drawing from the still artwork; sparse authored timing.
  b=max([0]+[.38*max(0,1-abs(t-v)/.12) for v in BLINKS[actor]])
  if b>0:
   top=np.clip((yy+origin[1]-(cy-ry*.9))/(ry*1.8),0,1)
   lid=(1-smooth((top-b)/.065))*smooth((1-rad)/.2)
   sampleY=max(0,int(cy-ry-5-origin[1]));skin=a[sampleY:sampleY+1,x0:x1,:3].astype(float)
   patch=np.rint(patch*(1-lid[:,:,None])+skin*lid[:,:,None]).astype('uint8')
  a[y0:y1,x0:x1,:3]=patch
 x=q['x'];y=q['y'];X=q['gx'];Y=q['gy'];hip=q['hip'];neck=q['neck'];torso=q['torso'];planted=q['planted'];head=q['head']
 theta=math.radians(tilt);dx=shift*planted-theta*(Y-hip[1])*torso;dy=theta*(X-hip[0])*torso
 chest=np.exp(-((Y-(610 if not close else 770))/150)**2)
 dx+=(X-hip[0])*.0025*breath*chest*torso;dy-=breath*(.4+.6*chest)*torso
 nt=math.radians(nod);dx-=nt*(Y-neck[1])*head;dy+=nt*(X-neck[0])*head
 # Small phrase emphasis flows through the shoulders and connected arm,
 # not a hand sprite sliding independently from its owner.
 if actor=='Nurse':arm=np.exp(-((X-1140)/150)**2-((Y-540)/105)**2);dy-=gesture*2.3*arm
 elif actor=='Dino':arm=np.exp(-((X-760)/125)**2-((Y-560)/130)**2);dy-=gesture*1.5*arm
 else:arm=np.exp(-((X-325)/60)**2-((Y-480)/90)**2);dy-=gesture*1.2*arm
 dx*=planted;dy*=planted
 mx=(x-dx).astype('float32');my=(y-dy).astype('float32')
 # One connected, premultiplied source resample preserves edges and contacts.
 af=a[:,:,3:4].astype('float32')/255;prem=np.concatenate([a[:,:,:3].astype('float32')*af,af],axis=2)
 out=cv2.remap(prem,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
 alpha=np.clip(out[:,:,3:4],0,1);rgb=np.clip(out[:,:,:3]/np.maximum(alpha,1e-6),0,255)
 return Image.fromarray(np.concatenate([rgb,alpha*255],axis=2).astype('uint8'))

def caption_overlay(t):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 cap=next((c for c in DATA['captions'] if c['start']<=t<c['end']),None)
 if cap:
  f=font(29,True);text=cap['text'];tw=d.textlength(text,font=f);bw=max(460,tw+88);x=(W-bw)/2
  d.rounded_rectangle((x,794,x+bw,883),16,fill=(19,43,37,235));d.text((x+28,802),cap['speaker'].upper(),font=font(15,True),fill='#e9c883');d.text(((W-tw)/2,831),text,font=f,fill='#fff9ed')
 if t<2.9:
  opacity=int(235*smooth(t/.5)*(1-smooth((t-2.4)/.5)))
  d.rounded_rectangle((62,44,750,142),17,fill=(21,48,39,opacity));d.text((87,59),'Dino spots the clinic mix-up',font=font(32,True),fill=(255,246,218,opacity));d.text((88,105),'A checkup at the Woodland Clinic',font=font(20),fill=(236,228,204,opacity))
 if t>=49.5:
  op=int(235*smooth((t-49.5)/.7));d.rounded_rectangle((62,46,785,159),17,fill=(21,48,39,op));d.text((87,61),'A little question helped.',font=font(34,True),fill=(255,246,218,op));d.text((88,112),'Dino noticed. He asked. They checked.',font=font(23),fill=(238,228,203,op))
 return im

def render(t):
 dn,nn,fn,label=shot(t);im=ROOM.copy()
 order=[('Fox',fn),('Dino',dn),('Nurse',nn)]
 if label=='acknowledge':order=[('Nurse',nn)]
 for actor,n in order:
  q=LAYERS[n,actor];pic=animate(actor,n,t);im.paste(pic,tuple(q['rec']['origin']),pic)
 if label=='acknowledge':im=im.crop((900,185,1672,619))
 # Hold the comparison framing steady so both identifying details stay readable.
 elif label not in ['compare','match']:
  im=im.crop((45,15,1632,908))
 im=im.resize((W,H),Image.Resampling.LANCZOS).convert('RGBA');im=Image.alpha_composite(im,caption_overlay(t))
 return im.convert('RGB')

def write_audio():
 mix=np.zeros(round(DURATION*24000),dtype=np.float64);hashes={}
 for l in DATA['dialogue']:
  p=C/'audio'/f"{l['key']}.wav"
  with wave.open(str(p)) as w:
   assert w.getframerate()==24000 and w.getnchannels()==1 and w.getsampwidth()==2
   a=np.frombuffer(w.readframes(w.getnframes()),'<i2')
  n=round(l['start']*24000);mix[n:n+len(a)]+=a*10**(-1/20);hashes[l['key']]=hashlib.sha256(p.read_bytes()).hexdigest()
 assert np.max(np.abs(mix))<32767
 with wave.open(str(R/'dialogue.wav'),'wb') as w:w.setparams((1,2,24000,0,'NONE','not compressed'));w.writeframes(np.rint(mix).astype('<i2').tobytes())
 def stamp(t):
  ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
 (R/'Dino_Clinic_Scene_v2.srt').write_text('\n\n'.join(f"{i+1}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['speaker']}: {c['text']}" for i,c in enumerate(DATA['captions']))+'\n')
 return hashes

def main():
 evidence=R/'evidence';evidence.mkdir(exist_ok=True)
 hashes=write_audio();times=[1.5,4.15,7.7,11.6,14.0,16.7,20.5,23.2,28.8,31.0,33.3,35.8,39.6,43.4,46.5,49.8,54.8]
 if '--stills' in sys.argv:
  board=Image.new('RGB',(1200,math.ceil(len(times)/3)*245),'#213f35');d=ImageDraw.Draw(board)
  for i,t in enumerate(times):
   im=render(t);im.save(evidence/f'frame-{t:05.2f}.jpg',quality=95);im.thumbnail((400,225));x=i%3*400;y=i//3*245;board.paste(im,(x,y));d.text((x+8,y+226),f'{t:.2f}s / {shot(t)[3]}',font=font(13),fill='white')
  board.save(evidence/'film-contact-sheet.jpg',quality=94);print('Saved storyboard motion stills',flush=True);return
 start,end=0,DURATION
 if '--range' in sys.argv:
  j=sys.argv.index('--range');start,end=map(float,sys.argv[j+1:j+3])
 target=R/('Dino_Clinic_Scene_v2.mp4' if start==0 and end==DURATION else f'test-{start}-{end}.mp4')
 args=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(start),'-i',str(R/'dialogue.wav'),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(end-start),str(target)]
 p=subprocess.Popen(args,stdin=subprocess.PIPE)
 for i in range(round(start*FPS),round(end*FPS)):
  p.stdin.write(render(i/FPS).tobytes())
  if i%120==0:print(f'Rendered {i/FPS:.1f}/{end}s',flush=True)
 p.stdin.close();assert p.wait()==0
 (R/'performance.json').write_text(json.dumps(dict(status='director review cut; final approval pending',duration=DURATION,fps=FPS,size=[W,H],method='connected source-pixel limited 2.5D animation from the accepted ten-image storyboard',audio_sha256=hashes,dialogue=DATA['dialogue'],captions=DATA['captions'],syllable_centers=SYLLABLES,quiet_comparison=[19,27],matching_hold=[38.4,42.3],blink_method='sparse partial upper-lid movements, bounded iris warps',full_motion_review='Pending actual player inspection; Chromium executable missing in production host'),indent=2)+'\n')
 print(target,flush=True)
if __name__=='__main__':main()
