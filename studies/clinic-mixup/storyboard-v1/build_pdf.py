"""Build the dialogue direction review from selected original storyboard PNGs."""
from pathlib import Path
import json,io,hashlib,os
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from PIL import Image

R=Path(__file__).resolve().parent
FONT=Path(os.environ.get('DINO_FONT_DIR','/usr/share/fonts/truetype/dejavu'))
for name,file in [('Body','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(FONT/file)))

def clean(text):return text.replace('—','-').replace('–','-').replace('’',"'")
def paragraph(c,text,x,top,width,size=10,bold=False,colour='#17382f',leading=None):
 style=ParagraphStyle('s',fontName='Bold' if bold else 'Body',fontSize=size,leading=leading or size*1.35,textColor=HexColor(colour))
 p=Paragraph(escape(clean(text)),style);w,h=p.wrap(width,1000);p.drawOn(c,x,top-h);return h

def main():
 plan=json.loads((R/'storyboard.json').read_text());out=R/'Dino_Clinic_Dialogue_Storyboard_v1.pdf'
 W,H=960,700;M=28
 c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1)
 c.setTitle('Dino - Clinic Dialogue Storyboard v1');c.setAuthor('DINO Studio')
 for i,f in enumerate(plan['frames'],1):
  c.setFillColor(HexColor('#f7f3e8'));c.rect(0,0,W,H,stroke=0,fill=1)
  paragraph(c,f"{i:02d}  {f['title']}",M,H-23,W-2*M-130,20,True)
  c.setFillColor(HexColor('#557368'));c.setFont('Body',9)
  c.drawRightString(W-M,H-35,clean(f['time']));c.drawString(M,H-57,'DINO / CLINIC MIX-UP - DIALOGUE DIRECTION REVIEW')
  path=R/'frames'/(f['id']+'.png');im=Image.open(path).convert('RGB')
  # JPEG is used only as document embedding; selected PNGs are not modified.
  buf=io.BytesIO();im.save(buf,'JPEG',quality=93,subsampling=0);buf.seek(0)
  box=(M,147,W-2*M,480)
  ratio=min(box[2]/im.width,box[3]/im.height);iw,ih=im.width*ratio,im.height*ratio
  c.drawImage(ImageReader(buf),box[0]+(box[2]-iw)/2,box[1]+(box[3]-ih)/2,iw,ih)
  quote=(f['speaker']+': '+f['text']) if f['speaker']!='Silent' else f['text']
  h=paragraph(c,quote,M,124,W-2*M,12,True,leading=16)
  assert h<=34,(f['id'],'dialogue too long')
  top=77
  paragraph(c,'ACTION' if f['speaker']=='Silent' else 'SPEAKER',M,top,438,8,True,colour='#677e72')
  paragraph(c,f['speaker_action'],M,top-13,438,9,leading=12)
  paragraph(c,'LISTENER / REACTION',W/2+9,top,438,8,True,colour='#677e72')
  paragraph(c,f['listener_action'],W/2+9,top-13,423,9,leading=12)
  c.setStrokeColor(HexColor('#cbd5c7'));c.line(M,22,W-M,22)
  c.setFont('Body',7.5);c.setFillColor(HexColor('#617467'))
  c.drawString(M,11,'Direction candidate - confirm expressions, gaze, pose and prop continuity before animation.')
  c.drawRightString(W-M,11,f'{i:02d} / {len(plan["frames"]):02d}')
  c.showPage()
 c.save();print(out)

if __name__=='__main__':main()
