"""Validate the final prerecorded study and export portable review files."""
from pathlib import Path
import argparse,base64,hashlib,importlib.util,json,shutil,subprocess,zipfile
import numpy as np
from scipy.ndimage import label
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent;C=R.parent

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=R/'delivery');args=parser.parse_args();D=args.output.resolve();D.mkdir(parents=True,exist_ok=True)
 sp=importlib.util.spec_from_file_location('body_study',R/'build.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 movie=R/'Dino_Conversation_v4.mp4';previous=C/'acting-v3-conversation/Dino_Conversation_v3.mp4'
 subprocess.run(['ffmpeg','-v','error','-i',str(movie),'-f','null','-'],check=True)
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
 video=next(s for s in probe['streams'] if s['codec_type']=='video');assert video['nb_frames']=='288' and video['width']==1280 and video['height']==720
 def aac(p):return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c:a','copy','-f','adts','-'])
 voice_identical=aac(movie)==aac(previous);assert voice_identical
 qa={'duration':float(probe['format']['duration']),'frames':288,'fps':video['r_frame_rate'],'full_decode':'passed','encoded_aac_identical_to_v3':voice_identical,'sha256':hashlib.sha256(movie.read_bytes()).hexdigest(),'browser_playback':'not tested: browser policy blocked preview access','creative_status':'pending director review','body_checks':{}}
 for actor in ['Dino','Nurse']:
  baseline=np.array(m.body(actor,0));base_alpha=baseline[:,:,3]>128
  count=lambda mask:sum(n>=20 for n in np.bincount(label(mask)[0].ravel())[1:])
  nbase=count(base_alpha)
  for t in np.linspace(0,12,25):
   current=np.array(m.body(actor,float(t)));visible=(baseline[:,:,3]>0)|(current[:,:,3]>0)
   assert np.array_equal(current[351:,:,3],baseline[351:,:,3]),(actor,t,'sole alpha changed')
   assert np.array_equal(current[351:,:,:3][visible[351:]],baseline[351:,:,:3][visible[351:]]),(actor,t,'sole colour changed')
   assert count(current[:,:,3]>128)==nbase,(actor,t,'foreground structure changed')
  checks=json.loads((R/'evidence'/f'{actor.lower()}-deformation-check.json').read_text())
  qa['body_checks'][actor]={'deformation_samples':len(checks),'minimum_jacobian':min(c['min_jacobian'] for c in checks),'maximum_source_pixel_displacement':max(c['max_displacement_px'] for c in checks),'actual_image_samples':25,'feet_pixels_identical':True,'large_alpha_components_stable':True}
 # Review actual encoded frames, rather than only the renderer's RGB output.
 times=[0,1.5,3.3,4.7,6.2,7.8,9.8,11.6];board=Image.new('RGB',(1280,1500),'#16362d');draw=ImageDraw.Draw(board)
 for i,t in enumerate(times):
  path=R/'evidence'/f'encoded-{t}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(movie),'-frames:v','1','-q:v','2',str(path)],check=True)
  im=Image.open(path);im.thumbnail((632,356));x=i%2*640;y=i//2*375;board.paste(im,(x,y));draw.text((x+8,y+356),str(t)+'s',fill='white')
 board.save(R/'evidence/final-contact.jpg',quality=93)
 # Close-ups retain both connected shoulders and wrists at key moments.
 close=Image.new('RGB',(1400,1080),'#748779');draw=ImageDraw.Draw(close)
 for i,t in enumerate([0,1.5,4.7,6.2,9.8,11.6]):
  im=m.body('Nurse',t).crop((110,145,270,283)).resize((640,552));im.thumbnail((460,397));x=i%3*466;y=i//3*535;close.paste(im,(x,y),im);draw.text((x+10,y+410),str(t)+'s',fill='white')
 close.save(R/'evidence/rabbit-joints.jpg',quality=94)
 (R/'evidence/verification.json').write_text(json.dumps(qa,indent=2)+'\n')
 shutil.copy(movie,D/movie.name)
 html=(R/'index.html').read_text().replace('src="Dino_Conversation_v4.mp4"','src="data:video/mp4;base64,'+base64.b64encode(movie.read_bytes()).decode()+'"').replace(' · <a href="../acting-v3-conversation/index.html">Previous version</a>','')
 (D/'Dino_Conversation_v4.html').write_text(html)
 with zipfile.ZipFile(D/'Dino_Conversation_v4_Source.zip','w',zipfile.ZIP_DEFLATED) as z:
  for p in R.rglob('*'):
   if p.is_file() and '__pycache__' not in str(p) and 'delivery' not in p.parts:z.write(p,str(Path('studies/clinic-mixup/acting-v4-body')/p.relative_to(R)))
  for rel in ['acting-v2-test/listening-source.png','art/clinic-room.png','art/dino/waiting.png','art/nurse/speaks.png','audio/nurse-greeting.wav','audio/dino-identifies.wav','timing/nurse-greeting.json','timing/dino-identifies.json']:
   z.write(C/rel,str(Path('studies/clinic-mixup')/rel))
  z.writestr('START_HERE.txt','Open studies/clinic-mixup/acting-v4-body/index.html for the saved video. Rebuild with that folder\'s build.py; see README.md for dependencies. package.py compares audio against the previous v3 movie from the repository, which is not required to rebuild v4. This is a 12-second body-motion review candidate.\n')
 with zipfile.ZipFile(D/'Dino_Conversation_v4_Source.zip') as z:assert z.testzip() is None
 print(json.dumps(qa,indent=2))
if __name__=='__main__':main()
