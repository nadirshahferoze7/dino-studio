/* Local deformation of one registered artwork. The clinic and listening nurse stay fixed. */
const canvas = document.querySelector('#dino');
const context = canvas.getContext('2d', {willReadFrequently:true});
const caption = document.querySelector('#caption');
const N=400;
const time={value:0};
const timeline=gsap.timeline({paused:true});
timeline.to(time,{value:6,duration:6,ease:'none',onUpdate:()=>draw(time.value)});
window.__timelines={clinic:timeline};

const base = new Image();
let source;
base.onload=()=>{
  context.drawImage(base,0,0);
  source=context.getImageData(0,0,N,N).data;
  draw(time.value);
};
base.src='dino-clean.png';

const openings={U:.55, E:.82, DD:.25, TH:.42, aa:1, kk:.45, RR:.61, SS:.25, CH:.37, nn:.19, I:.74, FF:.22, PP:0};
const smooth=(x)=>{const t=Math.max(0,Math.min(1,x));return t*t*(3-2*t);};
const bump=(x,y,cx,cy,rx,ry)=>smooth(1-Math.hypot((x-cx)/rx,(y-cy)/ry));
function mouthAt(ms){
  let sum=0,weights=0;
  for(const cue of cues){
    const peak=cue.start+cue.duration*.45;
    const span=Math.max(60,Math.min(cue.duration*.68,105));
    const weight=smooth(1-Math.abs(ms-peak)/span);
    if(weight){sum+=(openings[cue.id]??.3)*weight;weights+=weight;}
  }
  return sum/Math.max(1,weights);
}
function sample(out,i,x,y){
  if(x<0||y<0||x>=N-1||y>=N-1)return;
  const ix=Math.floor(x),iy=Math.floor(y),fx=x-ix,fy=y-iy;
  const a=(iy*N+ix)*4,b=a+N*4;
  for(let c=0;c<4;c++)out[i+c]=(source[a+c]*(1-fx)+source[a+4+c]*fx)*(1-fy)+(source[b+c]*(1-fx)+source[b+4+c]*fx)*fy;
}
function draw(s){
  if(!source)return;
  const ms=(s-.52)*1000;
  const jaw=mouthAt(ms);
  const down=smooth((s-.08)/.43)*(1-smooth((s-.67)/.42))+
    .76*smooth((s-1.22)/.36)*(1-smooth((s-2.84)/.38));
  const hand=smooth((s-.55)/.33)*(1-smooth((s-1.46)/.59));
  const result=context.createImageData(N,N);
  result.data.set(source);
  for(let y=54;y<246;y++)for(let x=155;x<343;x++){
    const eye=bump(x,y,202,94,18,17)+bump(x,y,251,80,12,16);
    const mouth=bump(x,y,243,134,29,19);
    const palm=bump(x,y,297,187,53,55);
    const lip=137-.37*(x-233);
    const jawWarp=(y-lip)*(.82-jaw*1.22)*mouth;
    const sx=x-2.0*down*eye-1.4*hand*palm;
    const sy=y-6.0*down*eye+jawWarp+10.5*hand*palm;
    if(eye||mouth||palm)sample(result.data,(y*N+x)*4,sx,sy);
  }
  context.putImageData(result,0,0);
  caption.textContent=s<.84||s>5.1?'':s<3.2?'Wait. That card says June twenty-first.':'Mine says June twelfth.';
  caption.style.visibility=caption.textContent?'visible':'hidden';
}
