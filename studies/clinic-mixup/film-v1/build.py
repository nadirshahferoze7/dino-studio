"""CPU-only deterministic film renderer. Python/Pillow/NumPy/SciPy + FFmpeg.
Run python build.py from any directory. --stills renders QA frames only.
"""
from pathlib import Path
import json,re,base64,io,subprocess,math,wave,sys,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import map_coordinates,distance_transform_edt
R=Path(__file__).resolve().parent; C=R.parent
T=json.loads((R/'scene-list.json').read_text());W,H=T['size'];FPS=T['fps']
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD=FONT.replace('.ttf','-Bold.ttf')
def font(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
media=json.loads(re.search(r'<script id="media-data" type="application/json">(.*?)</script>',(C/'index.html').read_text(),re.S)[1])
def load(k):return Image.open(io.BytesIO(base64.b64decode(media[k].split(',')[1]))).convert('RGBA')
images={k:load(k) for k in media if media[k].startswith('data:image')}
for k in ['waiting','waves']:
 im=Image.open(C/'art/fox'/f'{k}.png').convert('RGBA');a=np.array(im);dep=distance_transform_edt(a[:,:,3]>150);a[:,:,3]=np.minimum(a[:,:,3],np.clip((dep-.45)/1.6,0,1)*255);images['fox/'+k]=Image.fromarray(a)
images['dino/talk']=Image.open(C/'animation-test/dino-clean.png').convert('RGBA')
room=images['room'].convert('RGB');room=room.resize((1280,round(room.height*1280/room.width)),Image.Resampling.LANCZOS);room=room.crop((0,60,1280,780))
# Floor-stable character registration. No mirroring or separated body parts.
cache={}
def actor(im,name,x,foot,height,t,motion=True):
 key=(name,height)
 if key not in cache:
  src=images[name];box=src.getbbox();src=src.crop(box);src=src.resize((round(src.width*height/src.height),height),Image.Resampling.LANCZOS);cache[key]=src
 src=cache[key]
 # Subpixel breathing is rendered at full-character level with feet anchored.
 breath=1+.002*math.sin(t*2.1) if motion else 1
 if abs(breath-1)>.0001:src=src.resize((src.width,round(height*breath)),Image.Resampling.BICUBIC)
 im.paste(src,(round(x-src.width/2),round(foot-src.height)),src)
def label(im,text,xy,size=22,color='#fff5d9',bold=False):ImageDraw.Draw(im).text(xy,text,font=font(size,bold),fill=color)
def centered(im,text,y,size=30,bold=False,color='#fff5d9'):
 d=ImageDraw.Draw(im);l=d.textbbox((0,0),text,font=font(size,bold))[2];d.text(((W-l)/2,y),text,font=font(size,bold),fill=color)
def veil(im,alpha):
 layer=Image.new('RGBA',(W,H),(9,33,29,alpha));return Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
def prop(im,k,x,y,w):
 p=images[k];p=p.resize((w,round(p.height*w/p.width)),Image.Resampling.LANCZOS);im.paste(p,(x,y),p)
# Reuse acting-test source deformation for the spoken concern. Preserve nose and silhouette.
base=np.array(images['dino/talk']); yy,xx=np.mgrid[54:246,155:343]
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def bump(cx,cy,rx,ry):return smooth(1-np.hypot((xx-cx)/rx,(yy-cy)/ry))
eye=bump(202,94,18,17)+bump(251,80,12,16);mouth=bump(243,134,29,19);palm=bump(297,187,53,55)
openings={'U':.55,'E':.82,'DD':.25,'TH':.42,'aa':1,'kk':.45,'RR':.61,'SS':.25,'CH':.37,'nn':.19,'I':.74,'FF':.22,'PP':0}
qt=json.loads((C/'timing/dino-question.json').read_text())['cues']
def talk(s):
 ms=s*1000;v=0;weights=0
 for c in qt:
  weight=float(smooth(1-abs(ms-(c['start']+c['duration']*.45))/max(60,min(c['duration']*.68,105))));v+=openings.get(c['id'],.3)*weight;weights+=weight
 jaw=v/max(1,weights);down=float(smooth(s/.43)*(1-smooth((s-.7)/.42)));hand=float(smooth(s/.33)*(1-smooth((s-1.46)/.59)))
 sx=xx-2*down*eye-1.4*hand*palm;sy=yy-6*down*eye+(yy-(137-.37*(xx-233)))*(.82-jaw*1.22)*mouth+10.5*hand*palm
 a=base.copy()
 for ch in range(4):a[54:246,155:343,ch]=map_coordinates(base[:,:,ch],[sy,sx],order=1,mode='nearest')
 return Image.fromarray(a)
def wrap(text,f,width):
 d=ImageDraw.Draw(Image.new('RGB',(1,1)));rows=[];line=''
 for word in text.split():
  cand=(line+' '+word).strip()
  if d.textlength(cand,font=f)>width:rows.append(line);line=word
  else:line=cand
 if line:rows.append(line)
 return rows
def render(t):
 sc=next(s for s in T['scenes'] if s['start']<=t<s['end']);im=room.copy()
 # Slow digital push in the establishing plate, kept within the original view.
 z=1+.012*min(t/19,1);rw,rh=round(W*z),round(H*z);im=im.resize((rw,rh),Image.Resampling.BICUBIC).crop(((rw-W)//2,(rh-H)//2,(rw+W)//2,(rh+H)//2))
 dn='dino/'+sc['dino'];nn='nurse/'+sc['nurse'];fx='fox/seated'
 if sc['id']=='speak-up':
  images['dino/active']=talk(t-27.2);cache.pop(('dino/active',436),None);dn='dino/active'
 actor(im,fx,155,601,245,t);actor(im,dn,475,648,436,t);actor(im,nn,1000,648,485,t)
 # Scene-local role labels make turn taking readable without covering faces.
 top=Image.new('RGBA',(W,H));d=ImageDraw.Draw(top);d.rounded_rectangle((30,22,271,62),18,fill=(15,49,41,220));d.text((49,30),'WOODLAND CLINIC',font=font(20,True),fill='#ffefc5');im=Image.alpha_composite(im.convert('RGBA'),top).convert('RGB')
 if sc['id']=='welcome':
  im=veil(im,90);centered(im,'Dino Spots',219,52,True);centered(im,'the Clinic Mix-Up',280,60,True);centered(im,'A small question. A helpful pause.',371,25)
 if sc['id']=='compare':
  im=veil(im,205);centered(im,'What do you notice?',83,44,True);centered(im,'Take a moment to compare both details.',146,25)
  prop(im,'band',55,243,570);prop(im,'wrong',655,220,570)
  # Neutral prompts: no highlighted answer before Dino speaks.
  centered(im,'Read the full name and date of birth.',586,26)
 if sc['id']=='match':
  im=veil(im,205);centered(im,'Now the details match.',75,42,True);prop(im,'band',55,250,570);prop(im,'matched',655,220,570);centered(im,'Dino Alder  ·  12 June 2016',590,29,True)
 if sc['id']=='ending':
  im=veil(im,145);centered(im,'Mix-up spotted.',165,54,True);centered(im,'Dino noticed. Dino asked.',249,33);centered(im,'The nurse checked again.',299,33);centered(im,'A moment to check can make a difference.',400,26);centered(im,'DINO  /  Woodland Stories',514,21)
 cap=next((c for c in T['captions'] if c['start']<=t<c['end']),None)
 if cap:
  rows=wrap(cap['text'],font(29,True),1090);height=50+len(rows)*37;layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer);y=H-height-14;d.rounded_rectangle((62,y,1218,H-14),18,fill=(9,26,23,238));d.text((87,y+10),cap['speaker'].upper(),font=font(16,True),fill='#ffd58d')
  for i,row in enumerate(rows):d.text((87,y+35+i*37),row,font=font(29,True),fill='#fffbee')
  im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
 return im

def stamps(x,sep=','):
 ms=round(x*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02}{sep}{ms:03}'
def main():
 (R/'evidence').mkdir(exist_ok=True)
 samples=[1.5,4,8,12,17,20,24,27.8,29.8,34,39.5,43.5,46.5,51]
 for t in samples:render(t).save(R/'evidence'/f'{t:04.1f}.jpg',quality=90)
 board=Image.new('RGB',(1280,math.ceil(len(samples)/3)*260),'#122f28');dr=ImageDraw.Draw(board)
 for i,t in enumerate(samples):
  pic=render(t);pic.thumbnail((420,236));x=i%3*426;y=i//3*260;board.paste(pic,(x,y));dr.text((x+5,y+237),f'{t:.1f}s',font=font(16),fill='white')
 board.save(R/'evidence/contact.jpg',quality=90)
 render(20).save(R/'poster.jpg',quality=92)
 if '--stills' in sys.argv:return
 # Unchanged source PCM placed on the exact timeline; no pitch or voice changes.
 mix=np.zeros(round(T['duration']*24000),np.int32)
 for line in T['dialogue']:
  with wave.open(str(C/'audio'/f"{line['key']}.wav"),'rb') as w:assert w.getframerate()==24000;data=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.int32)
  start=round(line['start']*24000);mix[start:start+len(data)]+=data
 # Leave 1 dB of headroom for AAC; preserve source WAV files unchanged.
 mix=np.rint(mix*10**(-1/20)).astype(np.int32)
 assert np.max(abs(mix))<32767
 with wave.open(str(R/'dialogue-master.wav'),'wb') as w:w.setparams((1,2,24000,0,'NONE','not compressed'));w.writeframes(mix.astype('<i2').tobytes())
 caps=T['captions'];(R/'captions.srt').write_text('\n\n'.join(f"{i+1}\n{stamps(c['start'])} --> {stamps(c['end'])}\n{c['speaker']}: {c['text']}" for i,c in enumerate(caps))+'\n')
 (R/'captions.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f"{stamps(c['start'],'.')} --> {stamps(c['end'],'.')}\n{c['speaker']}: {c['text']}" for c in caps)+'\n')
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(R/'dialogue-master.wav'),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(T['duration']),str(R/'Dino_Clinic_Mix_Up_55s.mp4')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for n in range(T['duration']*FPS):
  p.stdin.write(render(n/FPS).tobytes())
  if n%(FPS*10)==0:print(f'Rendered {n/FPS:.0f}s',flush=True)
 p.stdin.close();assert p.wait()==0
 print('Complete: 55 seconds, 1320 frames.',flush=True)
if __name__=='__main__':main()
