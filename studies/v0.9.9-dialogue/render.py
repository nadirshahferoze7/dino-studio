"""Rebuild with Python, numpy, OpenCV, Pillow and FFmpeg. Source: exact v0.9.8 sprite atlases."""
from pathlib import Path
import numpy as np, cv2, subprocess as sp, wave
from PIL import Image
P=Path(__file__).resolve().parent; B=P.parent/'v0.9.8-acting'
def cells(name,cols,count):
 a=np.array(Image.open(B/'assets'/name).convert('RGB'));return [a[i//cols*440:i//cols*440+440,i%cols*320:i%cols*320+320].copy() for i in range(count)]
body=cells('bodies.webp',6,18)
rate=24
y,x=np.mgrid[:440,:320].astype('float32');grid=np.dstack((x,y))
def flow(a,b):
 return cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),cv2.cvtColor(b,cv2.COLOR_RGB2GRAY),None)
flows={(a,b):flow(body[a],body[b]) for a in range(5) for b in range(5) if abs(a-b)==1}
def pull(img,f,t):
 # Invert source displacement twice to sample the intermediate contour.
 m=grid-f*t
 for _ in range(2):m=grid-t*cv2.remap(f,m,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 return cv2.remap(img,m,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# Use one intact head for the full gesture. Register its eyes against each body.
head = body[4]
offsets = []
for pose in body[:5]:
    scores = cv2.matchTemplate(pose[:160], head[40:110,100:220], cv2.TM_CCOEFF_NORMED)
    _, _, _, (px, py) = cv2.minMaxLoc(scores)
    offsets.append(np.array([px - 100, py - 40]))

# Trace the upper and lower edges of this drawing's open mouth.
columns = [164, 170, 179, 188, 197, 206, 215, 221, 227, 233, 239, 245, 250]
upper = np.interp(x, columns, [150,150,153,154,154,154,153,151,149,147,145,143,142])
lower = np.interp(x, columns, [150,154,163,170,174,176,177,175,169,158,151,145,142])
depth = lower - upper
def animate_head(openness, offset):
    # Compress the native mouth interior and ease the lower lip into the chin.
    # Keep the jaw outline anchored below the lip.
    lip = upper + depth * openness
    chin = lower + 9
    source_y = np.where(y < upper, y, np.where(y < lip,
        upper + (y-upper)/openness,
        y + (lower-lip)*np.clip((chin-y)/(chin-lip),0,1)))
    face = cv2.remap(head,x,source_y.astype('float32'),cv2.INTER_CUBIC)
    return cv2.remap(face, (grid-offset).astype('float32'), None,
                     cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
import sys,json
clip = sys.argv[1]
wav_path = P/(clip+'.wav')
with wave.open(str(wav_path)) as wav:
    sample_rate = wav.getframerate()
    samples = np.frombuffer(wav.readframes(wav.getnframes()),'<i2').astype(float)/32768
N = int(np.ceil(len(samples)*rate/sample_rate))
samples = np.pad(samples,(0,N*sample_rate//rate-len(samples)))
if clip == 'Kindness':
    # Full open palm on the final word "everyone" of the original recording.
    keys = [(0,0),(12,0),(18,1),(23,2),(27,3),(31,4),(37,4),(43,3),(48,2),(53,1),(59,0),(N-1,0)]
else:
    timing = json.loads((P/'Fox_timing.json').read_text())['raw']
    jump = next(t for word,t in zip(timing['words'],timing['wtimes']) if word.strip()=='jumps')
    peak = round((jump/1000+.2)*rate)
    keys = [(0,0),(peak-13,0),(peak-7,1),(peak,2),(peak+4,2),(peak+10,1),(peak+16,0),(N-1,0)]
rms = np.array([np.sqrt(np.mean(samples[n*sample_rate//rate:(n+1)*sample_rate//rate]**2))
                for n in range(N)])
smoothed = np.convolve(rms,[.2,.6,.2],'same')
apertures = .12 + .62*np.clip(smoothed/max(np.percentile(smoothed,90),.001),0,1)
# Use the original closed smile in quiet intervals. Warp the two complete
# heads into alignment during the short transition into voiced sound.
closed = cv2.remap(body[3], (grid+offsets[3]).astype('float32'), None,
                   cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
rest = animate_head(.28,np.zeros(2))
close_flow = flow(closed,rest)
open_flow = flow(rest,closed)
frames=[]
for n in range(N):
    i = next(i for i in range(len(keys)-1) if keys[i][0]<=n<=keys[i+1][0])
    start,a = keys[i]
    end,b = keys[i+1]
    t = (n-start)/(end-start)
    if a == b or t == 0 or t == 1:
        pose = body[a if t<1 else b]
    else:
        pose = pull(body[a],flows[a,b],t) if t<.5 else pull(body[b],flows[b,a],1-t)
    offset = offsets[a]*(1-t) + offsets[b]*t
    mix = float(np.clip((apertures[n]-.15)/.28,0,1))
    if mix == 0:
        native = closed
    elif mix == 1:
        native = animate_head(apertures[n],np.zeros(2))
    else:
        voiced = animate_head(max(.28,apertures[n]),np.zeros(2))
        native = cv2.addWeighted(pull(closed,close_flow,mix),1-mix,
                                 pull(voiced,open_flow,1-mix),mix,0)
    face = cv2.remap(native,(grid-offset).astype('float32'),None,
                     cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    weight = np.clip((195+offset[1]-y)/7,0,1)[:,:,None]
    frames.append(np.rint(face*weight + pose*(1-weight)).astype('uint8'))
sp.run(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','320x440','-r',str(rate),'-i','-','-i',str(wav_path),'-vf','scale=480:660:flags=lanczos','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(P/('Dino_'+clip+'.mp4'))],input=b''.join(im.tobytes() for im in frames),check=True)
