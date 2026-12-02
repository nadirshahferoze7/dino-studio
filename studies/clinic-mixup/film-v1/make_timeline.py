"""Reusable scene list: film, illustrated story, and interactive lesson."""
import json
from pathlib import Path
R=Path(__file__).resolve().parent
scenes=[
 ('welcome',0,3,'A checkup at the Woodland Clinic','Establish Dino, the nurse, and the waiting patient.','waiting','idle'),
 ('arrival',3,6,'Dino arrives','Dino explains why he is here.','waiting','listens'),
 ('greeting',6,10.5,'Two details','The nurse asks Dino to identify himself.','waiting','speaks'),
 ('identity',10.5,15.6,'Dino Alder','Dino gives his name and birthday.','raises-wrist','listens'),
 ('card',15.6,19,'A card to check','The nurse holds out a card.','reads-card','offers-card'),
 ('compare',19,27,'Look closely','Compare the full name and birth date on both items.','reads-card','offers-card'),
 ('speak-up',27,32.3,'Dino speaks up','Dino politely points out the different birth date.','raises-hand','listens'),
 ('recheck',32.3,38.4,'The nurse checks again','The nurse acknowledges the mix-up and retrieves Dino’s card.','concern','checks-card'),
 ('match',38.4,42.3,'The matching card','Hold on the corrected name and birth date.','nods','reassures'),
 ('relief',42.3,45,'A little question helped','Dino is relieved.','relief','reassures'),
 ('other-patient',45,49.2,'Another Dino','The fox reveals the similar name behind the mix-up.','relief','listens'),
 ('ending',49.2,55,'Mix-up spotted','Dino noticed, asked, and helped the nurse check.','relief','reassures')]
lines=[('dino-arrival',3.15,'Dino'),('nurse-greeting',6.2,'Nurse'),('dino-identifies',10.7,'Dino'),('nurse-card',15.85,'Nurse'),('dino-question',27.2,'Dino'),('nurse-rechecks',32.55,'Nurse'),('dino-relief',42.55,'Dino'),('fox-waiting',45.25,'Fox')]
timeline={'title':'Dino Spots the Clinic Mix-Up','version':'clinic-film-v1','status':'director review cut','duration':55,'fps':24,'size':[1280,720],'comparison':{'start':19,'end':27,'interactivePrompt':'Which details do not match?','choices':['Ask the nurse to check','Continue without asking'],'correctChoice':0},'scenes':[dict(id=i,start=a,end=b,title=t,story=c,dino=d,nurse=n) for i,a,b,t,c,d,n in scenes],'dialogue':[],'captions':[]}
# Sentence groups, using existing predicted phoneme bounds for boundaries.
segments={
'dino-arrival':[(0,2.175,"I'm here for my checkup.")],
'nurse-greeting':[(0,3.575,'Hello, Dino. Can you tell me your name and birthday?')],
'dino-identifies':[(0,2.127,'My name is Dino Alder.'),(2.127,4.375,'My birthday is June twelfth.')],
'nurse-card':[(0,2.35,'Thanks. Let me check your card.')],
'dino-question':[(0,2.795,'Wait. That card says June twenty-first.'),(2.795,4.725,'Mine says June twelfth.')],
'nurse-rechecks':[(0,1.807,'Thanks for speaking up.'),(1.807,4.147,'This card belongs to another patient.'),(4.147,5.425,'Let me get yours.')],
'dino-relief':[(0,2.075,"I'm glad I asked.")],
'fox-waiting':[(0,1.399,"Hi. I'm Dino Ash."),(1.399,3.625,"I'm waiting for my checkup too.")]}
for key,start,speaker in lines:
 info=json.loads((R.parent/'timing'/f'{key}.json').read_text())
 timeline['dialogue'].append({'key':key,'start':start,'end':round(start+info['durationMs']/1000,3),'speaker':speaker,'text':info['text'],'audio':f'../audio/{key}.wav'})
 for a,b,text in segments[key]: timeline['captions'].append({'start':round(start+(max(0,info['raw']['wtimes'][0]/1000-.08) if a==0 else a),3),'end':round(start+b,3),'speaker':speaker,'text':text})
(R/'scene-list.json').write_text(json.dumps(timeline,indent=2)+'\n')
