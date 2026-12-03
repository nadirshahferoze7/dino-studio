"""Make a deterministic portable editable-source archive, without duplicating it in Git."""
from pathlib import Path
import json,zipfile,hashlib,sys
R=Path(__file__).resolve().parent;C=R.parent;REPO=R.parents[2]
DEST=Path(sys.argv[1]) if len(sys.argv)>1 else R.parents[3]/'deliverables/Dino_Clinic_Scene_v2_Source.zip'
def files():
 paths=[p for p in R.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not p.name.startswith('test-')]
 paths += list((C/'audio').glob('*.wav'))+list((C/'timing').glob('*.json'))+list((C/'storyboard-v1/frames').glob('*.png'))
 paths += [C/'film-v1/scene-list.json',C/'storyboard-v1/storyboard.json',C/'storyboard-v1/APPROVAL.md',REPO/'docs/ACTING_LESSONS_2026-12-03.md',REPO/'docs/CHARACTER_BIBLE.md',REPO/'docs/VOICE_BIBLE.md']
 return sorted(set(paths))
def main():
 assert (R/'evidence/verification.json').exists()
 verification=json.loads((R/'evidence/verification.json').read_text());movie=R/'Dino_Clinic_Scene_v2.mp4'
 assert verification['movie_sha256']==hashlib.sha256(movie.read_bytes()).hexdigest(),'Final encode changed since validation'
 DEST.parent.mkdir(parents=True,exist_ok=True)
 inventory=[]
 with zipfile.ZipFile(DEST,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  def add(name,data):
   info=zipfile.ZipInfo(name,date_time=(2026,12,3,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
  for p in files():
   data=p.read_bytes();name=str(p.relative_to(REPO));inventory.append(dict(path=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()));add(name,data)
  add('START_HERE.txt',b'DINO clinic scene v2 - 55-second animated director review.\nOpen studies/clinic-mixup/film-v2/review.html to watch the included MP4.\nRead that folder\'s README.md, QA.md and DEPENDENCIES.txt.\nRebuild with python3 studies/clinic-mixup/film-v2/build.py after installing the listed free runtime dependencies.\nAll selected storyboard PNGs, original WAVs, timing, captions, production layers and editable code are included.\nGit backup of the new film is pending destination authorization, as documented in QA.md.\n')
  add('SOURCE_INVENTORY.json',(json.dumps(inventory,indent=2)+'\n').encode())
 with zipfile.ZipFile(DEST) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(inventory)+2
 print(json.dumps(dict(path=str(DEST.resolve()),files=len(inventory)+2,bytes=DEST.stat().st_size,sha256=hashlib.sha256(DEST.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
