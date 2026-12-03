"""Verify, make final review board and package self-contained source delivery."""
from pathlib import Path
import importlib.util,subprocess,json,hashlib,zipfile,shutil,base64
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent;C=R.parent
sp=importlib.util.spec_from_file_location('conversation',R/'build.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
for t in [1.5,4.3,4.65,5.65,6.9,7.7,9.7,11]:m.render(t).save(R/'evidence'/f'frame-{t}.jpg',quality=92)
board=Image.new('RGB',(1280,1560),'#16362d');d=ImageDraw.Draw(board)
for i,t in enumerate([1.5,4.3,4.65,5.65,6.9,7.7,9.7,11]):
 im=m.render(t);im.thumbnail((632,356));x=i%2*640;y=i//2*390;board.paste(im,(x,y));d.text((x+10,y+358),str(t)+'s',font=m.font(22),fill='white')
board.save(R/'evidence/contact.jpg',quality=92)
movie=R/'Dino_Conversation_v3.mp4'
subprocess.run(['ffmpeg','-v','error','-i',str(movie),'-f','null','-'],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
assert (R/'dialogue.wav').read_bytes()==(C/'acting-v2-test/dialogue.wav').read_bytes()
def aac(p):return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c:a','copy','-f','adts','-'])
assert aac(movie)==aac(C/'acting-v2-test/Dino_Acting_Exchange_v2.mp4')
checks=json.loads((R/'evidence/motion-checks.json').read_text())
qa={'duration':float(probe['format']['duration']),'fps':'24/1','frames':288,'full_decode':'passed','voice_wav_identical_to_v2':True,'encoded_aac_identical_to_v2':True,'browser':{'final_video_play_to_ended_seconds':12,'playback_rate':1,'muted':False,'media_error':None,'replay_restarted_at':.151244},'visual_review':'Final resting, thinking, speaking and settled renders inspected; normal-speed browser playback to ended. Initial translucent-mouth encode rejected and replaced with an opaque smaller aperture.','motion_checks':checks,'limitations':['2D source-pixel animation, not full skeletal/facial rig','subtle body/hand gestures','no new blink or eyebrow animation','director approval of this revised motion pending'],'sha256':hashlib.sha256(movie.read_bytes()).hexdigest()}
(R/'evidence/qa.json').write_text(json.dumps(qa,indent=2)+'\n')
D=Path('/workspace/scratch/7ef8869b00b0/deliverables');D.mkdir(exist_ok=True)
shutil.copy(movie,D/movie.name)
html=(R/'index.html').read_text().replace('src="Dino_Conversation_v3.mp4"','src="data:video/mp4;base64,'+base64.b64encode(movie.read_bytes()).decode()+'"').replace(' · <a href="../acting-v2-test/index.html">Previous version</a>','')
(D/'Dino_Conversation_v3.html').write_text(html)
with zipfile.ZipFile(D/'Dino_Conversation_v3_Source.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in R.rglob('*'):
  if p.is_file() and '__pycache__' not in str(p):z.write(p,str(Path('studies/clinic-mixup/acting-v3-conversation')/p.relative_to(R)))
 for rel in ['acting-v2-test/listening-source.png','art/clinic-room.png','art/dino/waiting.png','art/nurse/speaks.png','audio/nurse-greeting.wav','audio/dino-identifies.wav','timing/nurse-greeting.json','timing/dino-identifies.json']:
  z.write(C/rel,str(Path('studies/clinic-mixup')/rel))
 z.writestr('START_HERE.md','Open studies/clinic-mixup/acting-v3-conversation/index.html to play. Rebuild with its build.py using Python/Pillow/NumPy/SciPy and FFmpeg. Recorded voices unchanged. This is a 12-second review study, not the complete clinic film. The final movie is already supplied; no synthesis or image generation needed for playback/rebuild.\n')
with zipfile.ZipFile(D/'Dino_Conversation_v3_Source.zip') as z:assert z.testzip() is None
print(json.dumps({'duration':qa['duration'],'full_decode':qa['full_decode'],'voice_wav_identical':True,'encoded_aac_identical':True,'video_sha256':qa['sha256']}))
if __name__=='__main__':pass
