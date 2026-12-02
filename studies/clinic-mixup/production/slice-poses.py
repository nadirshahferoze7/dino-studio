"""Extract registered transparent acting poses from the generated sheets."""
from pathlib import Path
from PIL import Image
from scipy.ndimage import label, binary_dilation
import numpy as np
import json

ROOT=Path(__file__).resolve().parents[1]
GROUPS = {
    'dino': ['waiting','glance-down','checks-band','raises-wrist','reads-card','concern','turns-to-nurse','raises-hand','speaks-open','speaks-narrow','nods','relief'],
    'nurse': ['idle','step','offers-card','listens','checks-card','speaks','apologetic','reassures'],
    'fox': ['seated','waiting','looks-over','waves'],
}

def extract(image, cols, rows, row, col):
    w,h=image.size
    sx=[round(w*i/cols) for i in range(cols+1)]
    sy=[0,431,879,h] if h==1267 else [round(h*i/rows) for i in range(rows+1)]
    crop=image.crop((sx[col],sy[row],sx[col+1],sy[row+1]))
    rgba=np.array(crop)
    regions,_=label(rgba[:,:,3]>138,np.ones((3,3),int))
    areas=np.bincount(regions.ravel())
    areas[0]=0
    if areas.max()<250:raise ValueError(f'Empty pose at {row}, {col}')
    solid=regions==areas.argmax()
    rgba[:,:,3] *= binary_dilation(solid,iterations=2)
    cut=Image.fromarray(rgba)
    return cut.crop(cut.getbbox())

def build():
    supporting=Image.open(ROOT/'art/source/supporting-cast.png').convert('RGBA')
    dino=Image.open(ROOT/'art/source/dino-acting.png').convert('RGBA')
    manifest={}
    for actor,names in GROUPS.items():
        poses=[]
        for i,name in enumerate(names):
            sheet=dino if actor=='dino' else supporting
            index=i+8 if actor=='fox' else i
            raw=extract(sheet,4,3,index//4,index%4)
            poses.append(raw)
        # Common scale per actor, with a stable centered foot baseline.
        scale=min(340/max(p.height for p in poses), 366/max(p.width for p in poses))
        folder=ROOT/'art'/actor
        folder.mkdir(exist_ok=True)
        for name,p in zip(names,poses):
            p=p.resize((round(p.width*scale),round(p.height*scale)),Image.Resampling.LANCZOS)
            frame=Image.new('RGBA',(400,400))
            frame.alpha_composite(p,((400-p.width)//2,370-p.height))
            frame.save(folder/f'{name}.png')
        manifest[actor]={'files':[f'art/{actor}/{name}.png' for name in names],'footLineY':370,'cellPixels':[400,400]}
    (ROOT/'poses.json').write_text(json.dumps(manifest,indent=2)+'\n')
if __name__=='__main__':build()
