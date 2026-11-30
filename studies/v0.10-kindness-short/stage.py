"""Composite the woodland short at 24 fps in the landscape plate's native aspect ratio."""
from pathlib import Path
import math
import cv2 as cv
import numpy as np
import subprocess as sp
P=Path(__file__).resolve().parent
W,H=1280,528
art=cv.imread(str(P/'woodland.png'))
# The art sheet separates the set and the character with a horizontal white strip.
split=next(i for i in range(500,800) if np.mean(art[i,:120]>247)>.99)
set_image=cv.resize(art[:split],(W,H),interpolation=cv.INTER_AREA)
def cutout(im):
    chroma=im.max(2).astype(float)-im.min(2)
    mask=np.uint8(((chroma>18)|(im.max(2)<145))*255)
    contours,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    matte=np.zeros_like(mask)
    cv.drawContours(matte,[max(contours,key=cv.contourArea)],-1,255,-1)
    # Preserve enclosed openings between the limbs. Protect the white of the eyes.
    holes=(im.min(2)>202)&(chroma<23)
    holes[:int(im.shape[0]*.48)] = False
    matte[holes] = 0
    matte=cv.GaussianBlur(matte,(3,3),.6)
    return np.dstack([im,matte])
rawbird=cutout(art[split:])
x,y,w,h=cv.boundingRect(rawbird[:,:,3]);bird=rawbird[y:y+h,x:x+w]
bodies=cv.imread(str(P.parent/'v0.9.8-acting/assets/bodies.webp'))
concern=cutout(bodies[880:1320,0:320].copy())
def ramp(t,a,b):
    u=np.clip((t-a)/(b-a),0,1)
    return u*u*(3-2*u)
def move(t,a,b,start,end):
    return start+(end-start)*ramp(t,a,b)
def paste(im,rgba,cx,base,height,angle=0):
    width=round(height*rgba.shape[1]/rgba.shape[0]);height=round(height)
    spr=cv.resize(rgba,(width,height),interpolation=cv.INTER_AREA if height<rgba.shape[0] else cv.INTER_CUBIC)
    if angle: spr=cv.warpAffine(spr,cv.getRotationMatrix2D((width/2,height*.72),angle,1),(width,height))
    x=round(cx-width/2);y=round(base-height)
    roi=im[y:y+height,x:x+width]
    alpha=spr[:,:,3:4].astype('float32')/255
    roi[:]=np.clip(spr[:,:,:3]*alpha+roi*(1-alpha),0,255).astype('uint8')
def shadow(im,x,y,w,h):
    left,top=int(x-w*2),int(y-h*2)
    area=im[top:top+4*h,left:left+4*w]
    yy,xx=np.ogrid[:area.shape[0],:area.shape[1]]
    opacity=.33*np.exp(-2*((xx-2*w)**2/w**2+(yy-2*h)**2/h**2))
    area[:]=(area*(1-opacity[:,:,None])).astype('uint8')
def camera(im,cx,cy,z):
    ww=round(W/z);hh=round(H/z)
    left=int(np.clip(cx-ww/2,0,W-ww));top=int(np.clip(cy-hh/2,0,H-hh))
    return cv.resize(im[top:top+hh,left:left+ww],(W,H),interpolation=cv.INTER_CUBIC)
cap=cv.VideoCapture(str(P/'performance.mkv'))
out=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','bgr24','-video_size',f'{W}x{H}','-framerate','24','-i','-','-i',str(P/'Voice.wav'),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(P/'Make_Room_for_Everyone.mp4')],stdin=sp.PIPE)
n=0
while True:
    ok,img=cap.read()
    if not ok:break
    t=n/24;n+=1
    im=set_image.copy()
    # Dino notices the visitor, speaks, then steps back with two small weight shifts.
    dx=move(t,16.6,17.1,552,518)+move(t,17.1,17.65,0,-36)
    dy=move(t,16.6,17.65,0,-12)
    footlift=5*abs(math.sin(math.pi*2*np.clip((t-16.6)/1.05,0,1)))
    silhouette=concern if t<1.65 else cutout(img)
    dh=move(t,16.6,17.65,362,350)
    if not (1.65 <= t < 3.05 or 9.3 <= t < 11.8):
        shadow(im,dx,441+dy,102,15)
        paste(im,silhouette,dx,455+dy-footlift,dh)
    # The visitor initially hangs back. Four little hops take it to the log.
    route=[(0,1055,425),(9.3,1055,425),(10.05,987,424),(11.05,930,422),(18.75,930,422),(19.65,787,428),(20.5,632,434),(21.28,476,424),(22.08,310,370),(22.72,270,254)]
    bx,by=route[-1][1:];jump=0
    for (a,x0,y0),(b,x1,y1) in zip(route,route[1:]):
        if a<=t<=b:
            u=(t-a)/(b-a);bx=move(t,a,b,x0,x1);by=move(t,a,b,y0,y1)
            if x0!=x1:jump=(19 if t<18 else 36)*math.sin(math.pi*u)
            break
    bh=move(t,20.5,22.72,91,78)
    if by>300:shadow(im,bx,by-2,27,5)
    dip=(3.4*math.sin(t*1.6) if t<18.7 else -3*jump/36)
    paste(im,bird,bx,by-jump,bh,dip)
    # Establish the distance, cut to Dino for the uninterrupted two-sentence
    # performance, show the visitor's response, then widen for the invitation.
    if t<1.65: cx,cy,z=640,264,1
    elif t<3.05:cx,cy,z=1020,338,1.9
    elif t<9.3:cx,cy,z=574,227,move(t,3.05,8.85,1.83,1.95)
    elif t<11.8:cx,cy,z=1010,359,2.16
    elif t<16.55:cx,cy,z=647,270,1.24
    elif t<22.85:cx,cy,z=640,264,1
    else:cx,cy,z=210,233,2.0
    out.stdin.write(camera(im,cx,cy,z).tobytes())
out.stdin.close()
assert out.wait()==0
