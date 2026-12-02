"""Render legible fictional evidence props. Run with Pillow."""
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
root=Path(__file__).resolve().parents[1]
regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def prop(file,width,height,header,name,date,accent,band=False):
    im=Image.new('RGBA',(width,height))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((3,3,width-4,height-4),radius=30,fill='#faf8ee',outline=accent,width=4)
    d.rounded_rectangle((18,18,width-19,84),radius=18,fill=accent)
    d.text((44,33),header,font=ImageFont.truetype(bold,27),fill='white')
    d.text((44,112),name,font=ImageFont.truetype(bold,50),fill='#22392d')
    d.text((44,182),'Date of birth',font=ImageFont.truetype(regular,25),fill='#364d42')
    d.text((44,225),date,font=ImageFont.truetype(bold,38),fill='#22392d')
    if band:
        for y in (120,157,194,231):
            d.ellipse((width-65,y,width-47,y+18),fill='#d5ddd2')
    else:
        d.text((44,302),'Woodland Clinic  ·  Checkup',font=ImageFont.truetype(regular,26),fill='#364d42')
    im.save(root/'art'/file)
prop('wristband-dino.png',740,303,'PATIENT WRISTBAND','Dino Alder','12 June 2016','#315f58',True)
prop('card-mismatch.png',680,368,'CHECKUP CARD','Dino Ash','21 June 2016','#6c4c69')
prop('card-confirmed.png',680,368,'CHECKUP CARD','Dino Alder','12 June 2016','#315f58')
