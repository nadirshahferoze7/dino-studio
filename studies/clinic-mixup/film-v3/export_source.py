"""Portable v3 source and exact dependencies. No service or inference required."""
from pathlib import Path
import json,zipfile,hashlib,sys
R=Path(__file__).resolve().parent;C=R.parent;ROOT=R.parents[2]
D=Path(sys.argv[1]) if len(sys.argv)>1 else R.parents[3]/'deliverables/Dino_Clinic_Scene_v3_Source.zip'
def main():
 paths=[p for p in R.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and p.name!='source-restoration.json' and not p.name.startswith('test-')]
 for folder in ['film-v2/assets','storyboard-v1/frames','audio','timing']:
  paths.extend(p for p in (C/folder).rglob('*') if p.is_file())
 paths += [C/'film-v1/scene-list.json',C/'film-v2/evidence/geometry-verification.json',C/'film-v2/DEPENDENCIES.txt']
 paths=sorted(set(paths));D.parent.mkdir(exist_ok=True,parents=True);rows=[]
 with zipfile.ZipFile(D,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  def add(name,data):
   info=zipfile.ZipInfo(name,date_time=(2026,12,3,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
  for p in paths:
   data=p.read_bytes();name=str(p.relative_to(ROOT));rows.append(dict(path=name,size_bytes=len(data),sha256=hashlib.sha256(data).hexdigest()));add(name,data)
  add('START_HERE.txt',b'Clinic scene v3: mouth-overlay and fingertip correction. Open studies/clinic-mixup/film-v3/review.html to play the included movie. Read README.md and QA.md. All adjacent runtime assets, original WAVs/timing, selected storyboard art and editable Python/SRT source are included. No TTS model or online inference required. Install the listed free runtime for rebuilding. Director review pending.\n')
  add('SOURCE_INVENTORY.json',(json.dumps(rows,indent=2)+'\n').encode())
 with zipfile.ZipFile(D) as z:assert z.testzip() is None
 print(json.dumps(dict(path=str(D.resolve()),files=len(rows)+2,size_bytes=D.stat().st_size,sha256=hashlib.sha256(D.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
