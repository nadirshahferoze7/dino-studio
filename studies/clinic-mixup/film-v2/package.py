"""Check final encode, captions and original PCM; build portable review deliverables."""
from pathlib import Path
import json,hashlib,subprocess,wave,zipfile,shutil,sys,base64
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent;C=R.parent;D=R.parents[3]/'deliverables';D.mkdir(exist_ok=True)
MOV=R/'Dino_Clinic_Scene_v2.mp4'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 subprocess.run(['ffmpeg','-v','error','-i',str(MOV),'-f','null','-'],check=True)
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(MOV)]));v=next(s for s in probe['streams'] if s['codec_type']=='video')
 assert int(v['nb_frames'])==1320 and (v['width'],v['height'])==(1600,900) and v['r_frame_rate']=='24/1'
 assert abs(float(probe['format']['duration'])-55)<.001
 data=json.loads((C/'film-v1/scene-list.json').read_text())
 with wave.open(str(R/'dialogue.wav')) as w:mix=np.frombuffer(w.readframes(w.getnframes()),'<i2').copy()
 voice={};occupied=np.zeros(len(mix),dtype=bool)
 for line in data['dialogue']:
  p=C/'audio'/f"{line['key']}.wav"
  with wave.open(str(p)) as w:a=np.frombuffer(w.readframes(w.getnframes()),'<i2')
  start=round(line['start']*24000);expected=np.rint(a*10**(-1/20)).astype('<i2');actual=mix[start:start+len(a)]
  assert np.array_equal(expected,actual),line['key'];occupied[start:start+len(a)]=True;voice[line['key']]=sha(p)
 assert np.all(mix[~occupied]==0)
 assert np.all(mix[19*24000:27*24000]==0)
 assert np.all(mix[round(38.4*24000):round(42.3*24000)]==0)
 assert np.all(mix[round(49.2*24000):]==0)
 for a,b in zip(data['captions'][:-1],data['captions'][1:]):assert a['end']<=b['start']
 expected_aac=subprocess.check_output(['ffmpeg','-v','error','-i',str(R/'dialogue.wav'),'-c:a','aac','-b:a','160k','-t','55','-f','adts','-'])
 actual_aac=subprocess.check_output(['ffmpeg','-v','error','-i',str(MOV),'-map','0:a:0','-c:a','copy','-f','adts','-'])
 assert actual_aac==expected_aac,'Encoded AAC differs from the original-PCM reference mix'
 geometry=json.loads((R/'evidence/geometry-verification.json').read_text())
 qa={'status':'director review cut; final creative acceptance pending','duration':55,'frames':1320,'size':[1600,900],'fps':24,'full_decode':'passed','encoded_aac_matches_reference_mix':True,'voice_mix':'all eight original recordings retain exact PCM at -1dB; no rate/pitch/speed modification','source_voice_sha256':voice,'quiet_comparison_seconds':[19,27],'corrected_card_hold_seconds':[38.4,42.3],'silent_tail_seconds':[49.2,55],'unoccupied_pcm_samples_all_zero':True,'peak_pcm':int(np.max(np.abs(mix.astype(int)))),'geometry_samples':geometry['samples'],'minimum_jacobian':min(q['minimum_jacobian'] for q in geometry['geometry'].values()),'movie_sha256':sha(MOV),'browser_playback':'Not performed: Chromium binary missing; frame sequences and final encoded samples inspected instead.','limitations':'Limited 2.5D source-image animation with intentional cuts between key poses. Full reconstructed eyelid blinks omitted after visual QA. Final direction approval belongs to director.'}
 (R/'evidence/verification.json').write_text(json.dumps(qa,indent=2)+'\n')
 times=[1.5,4.15,7.7,11.6,14,16.7,20.5,23.2,28.8,31,33.3,35.8,39.6,43.4,46.5,49.8,54.8]
 board=Image.new('RGB',(1200,6*245),'#183d30');draw=ImageDraw.Draw(board);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
 for i,t in enumerate(times):
  p=R/'evidence'/f'encoded-{t:05.2f}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(MOV),'-frames:v','1','-q:v','2',str(p)],check=True)
  im=Image.open(p);im.thumbnail((400,225));x=i%3*400;y=i//3*245;board.paste(im,(x,y));draw.text((x+8,y+227),f'{t:.2f}s',font=f,fill='white')
 board.save(R/'evidence/encoded-contact-sheet.jpg',quality=94)
 # Standalone browser file has the reviewed MP4 embedded; no web service required.
 html=(R/'review.html').read_text().replace('src="Dino_Clinic_Scene_v2.mp4"','src="data:video/mp4;base64,'+base64.b64encode(MOV.read_bytes()).decode()+'"')
 srt=base64.b64encode((R/'Dino_Clinic_Scene_v2.srt').read_bytes()).decode();html=html.replace('href="Dino_Clinic_Scene_v2.srt"','download="Dino_Clinic_Scene_v2.srt" href="data:application/x-subrip;base64,'+srt+'"')
 (D/'Dino_Clinic_Scene_v2.html').write_text(html)
 shutil.copy(MOV,D/MOV.name);shutil.copy(R/'Dino_Clinic_Scene_v2.srt',D/'Dino_Clinic_Scene_v2.srt')
 print(json.dumps(qa,indent=2));print('DELIVERY_DIR='+str(D.resolve()),flush=True)
if __name__=='__main__':main()
