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
wav_path=P/'Voice.wav'
with wave.open(str(wav_path)) as wav:
    sample_rate = wav.getframerate()
    samples = np.frombuffer(wav.readframes(wav.getnframes()),'<i2').astype(float)/32768
N = int(np.ceil(len(samples)*rate/sample_rate))
samples = np.pad(samples,(0,N*sample_rate//rate-len(samples)))
# Timeline in seconds. The source master starts at film time -10 seconds.
beats = [(0,0),(1.7,0),(2.0,1),(2.25,2),(2.7,2),(3,1),(3.25,0),
 (7.35,0),(7.55,1),(7.8,2),(8.05,3),(8.3,3),(8.5,2),(8.75,1),(9,0),
 (10.4,0),(10.65,1),(10.9,2),(11.2,2),(11.5,1),(11.8,0),
 (14.5,0),(14.8,1),(15.05,2),(15.4,2),(15.7,1),(16,0),
 (19.1,0),(19.35,1),(19.6,2),(19.85,3),(20.1,4),(20.7,4),
 (21,3),(21.25,2),(21.5,1),(21.8,0)]
keys=[(round(time*rate),pose) for time,pose in beats]+[(N-1,0)]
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
writer=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','320x440','-r','24','-i','-','-c:v','ffv1',str(P/'performance.mkv')],stdin=sp.PIPE)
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
    writer.stdin.write(np.rint(face*weight + pose*(1-weight)).astype('uint8').tobytes())
writer.stdin.close()
assert writer.wait()==0
