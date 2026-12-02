"""Build the reading edition and audit reproducible output."""
import json,hashlib,subprocess,wave,html
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent;C=R.parent;T=json.loads((R/'scene-list.json').read_text())
shots=[1.5,4,8,12,17,24,29.8,34,39.5,43.5,46.5,51]
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dino — illustrated story</title><style>body{max-width:900px;margin:30px auto;padding:0 18px;background:#102d27;color:#fff5dd;font:19px/1.55 system-ui}h1,h2{font-family:Georgia}img{width:100%;border-radius:14px}article{margin:45px 0}a{color:#f6cf8b}blockquote{border-left:3px solid #f6cf8b;padding-left:18px}</style><a href="index.html">← Watch the film</a><h1>Dino Spots the Clinic Mix-Up</h1>']
for s,t in zip(T['scenes'],shots):
 parts.append(f'<article id="{s["id"]}"><h2>{html.escape(s["title"])}</h2><img src="evidence/{t:04.1f}.jpg" alt="{html.escape(s["story"])}"><p>{html.escape(s["story"])}</p>')
 for q in T['dialogue']:
  if s['start']<=q['start']<s['end']:parts.append(f'<blockquote><b>{q["speaker"]}:</b> {html.escape(q["text"])}</blockquote>')
 parts.append('</article>')
(R/'illustrated-story.html').write_text('\n'.join(parts)+'</html>')
video=R/'Dino_Clinic_Mix_Up_55s.mp4'
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],check=True)
with wave.open(str(R/'dialogue-master.wav')) as w:mix=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.int32)
checks=[]
for q in T['dialogue']:
 with wave.open(str(C/'audio'/f"{q['key']}.wav")) as w:a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.int32)
 start=round(q['start']*24000);expected=np.rint(a*10**(-1/20)).astype(np.int32)
 checks.append({'key':q['key'],'exact_original_with_uniform_minus_1db':bool(np.array_equal(mix[start:start+len(a)],expected))})
assert all(x['exact_original_with_uniform_minus_1db'] for x in checks)
assert not np.any(mix[19*24000:27*24000])
assert len(mix)==55*24000
assert all(a['end']<=b['start'] for a,b in zip(T['captions'],T['captions'][1:]))
assert all(0<=c['start']<c['end']<=55 for c in T['captions'])
assert all(a['end']==b['start'] for a,b in zip(T['scenes'],T['scenes'][1:]))
# All WAV sources and library pack agree; source pack hash list may contain archived provenance paths.
art_hashes={str(p.relative_to(C)):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['art','audio','timing'] for p in sorted((C/folder).rglob('*')) if p.is_file()}
report={'version':T['version'],'duration':float(probe['format']['duration']),'streams':[{k:s.get(k) for k in ['codec_name','codec_type','width','height','r_frame_rate','nb_frames','sample_rate','channels']} for s in probe['streams']],'full_decode':'passed','caption_cues':len(T['captions']),'nonoverlapping_captions':True,'comparison_silence_seconds':[19,27],'pcm_peak_dbfs':float(20*np.log10(np.max(abs(mix))/32768)),'source_pcm_checks':checks,'audio_note':'Uniform -1 dB attenuation for encoding headroom; source WAV bytes unchanged. Source nurse greeting contains one full-scale sample.','timing_note':'Caption sentence transitions use existing predicted word boundaries, not acoustic alignment.','browser_runtime':'System Chromium binary missing; local browser playback not yet tested.','source_sha256':art_hashes,'video_sha256':hashlib.sha256(video.read_bytes()).hexdigest()}
(R/'evidence/verification.json').write_text(json.dumps(report,indent=2)+'\n')
files=[p for p in R.rglob('*') if p.is_file() and p.name not in ['SHA256SUMS','Dino_Clinic_Mix_Up_Source_v1.zip'] and '__pycache__' not in str(p)]
(R/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(R)}\n' for p in sorted(files)))
print(json.dumps({k:report[k] for k in ['duration','streams','full_decode','caption_cues','pcm_peak_dbfs']},indent=2))
