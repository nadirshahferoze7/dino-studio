import * as T from './three.module.min.js';

const hint = document.querySelector('#hint');
let renderer;
try {
  renderer = new T.WebGLRenderer({antialias:true});
} catch (error) {
  hint.textContent = 'This clearing needs a browser with WebGL enabled.';
  throw error;
}
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = T.PCFSoftShadowMap;
document.body.prepend(renderer.domElement);

const scene = new T.Scene();
scene.background = new T.Color(0xd9e6cb);
scene.fog = new T.FogExp2(0xd9e6cb, .049);
const camera = new T.PerspectiveCamera(60, 1, .07, 100);
scene.add(new T.HemisphereLight(0xfff6d7, 0x658454, 2.3));
const sun = new T.DirectionalLight(0xffe3ad, 2.3);
sun.position.set(-8, 13, 7);
sun.castShadow = true;
Object.assign(sun.shadow.camera, {left:-14,right:14,bottom:-14,top:14,far:45});
sun.shadow.mapSize.set(2048,2048);
sun.shadow.bias = -.0003;
scene.add(sun);

const materials = new Map();
function object(geometry,color,x,y,z) {
  if (!materials.has(color)) materials.set(color,new T.MeshStandardMaterial({color,roughness:1}));
  const mesh = new T.Mesh(geometry,materials.get(color));
  mesh.position.set(x,y,z);
  mesh.castShadow = mesh.receiveShadow = true;
  scene.add(mesh);
  return mesh;
}
const ground = object(new T.PlaneGeometry(85,85),0x74945a,0,-.015,0);
ground.rotation.x = -Math.PI/2;
ground.castShadow = false;
const path = object(new T.CircleGeometry(1,80),0xbba379,-.4,.002,1);
path.rotation.x = -Math.PI/2;
path.scale.set(2.6,10.1,1);
path.castShadow = false;
let seed = 864;
function random() {
  seed = (Math.imul(1664525,seed)+1013904223) >>> 0;
  return seed/4294967296;
}
const obstacles = [];
const trunk = new T.CylinderGeometry(.17,.28,1,9);
const crown = new T.IcosahedronGeometry(1,2);
for (let i=0;i<43;i++) {
  const x=(random()-.5)*49, z=(random()-.61)*43;
  if (Math.abs(x)<(z>-8 ? 6 : 3) && z>-13) continue;
  const h=3.4+random()*4.4;
  object(trunk,0x6b5039,x,h/2,z).scale.y=h;
  for(let j=0;j<3;j++) {
    const canopy=object(crown,[0x456639,0x5b7e44,0x698c4a][j],x+(j-1)*.64,h-.35+j*.32,z+(random()-.5));
    const s=1.3+random()*1.35;
    canopy.scale.set(s,s*.85,s);
  }
  obstacles.push([x,z,.38]);
}
const stone = new T.IcosahedronGeometry(1,1);
for(let i=0;i<110;i++){
  const x=(random()-.5)*34, z=(random()-.55)*29;
  const edge=Math.abs(x+.4);
  const size=.04+random()*.2;
  const m=object(stone,edge<2.1?0xaa926d:[0x69864a,0x8ca363,0x9ca764][i%3],x,.018,z);
  m.scale.set(size,size*(edge<2.1?.19:.8),size*.79);
}
const flower=new T.IcosahedronGeometry(.075,1);
for(let i=0;i<55;i++){
  const x=(random()<.5?-1:1)*(2.8+random()*6),z=(random()-.5)*20;
  object(flower,i%4?0xe4c570:0xefe5bc,x,.09+random()*.12,z);
}

const log = object(new T.CylinderGeometry(.48,.53,2.8,18),0x785c3d,3.5,.47,-2.7);
log.rotation.z=Math.PI/2;
const ring = object(new T.CircleGeometry(.46,22),0xb29468,4.91,.47,-2.7);
ring.rotation.y=Math.PI/2;
for(const x of [2.35,3.1,3.9,4.56]) obstacles.push([x,-2.7,.58]);

const textures = new T.TextureLoader();
const sprites=[];
async function loadTexture(name) {
  const texture = await textures.loadAsync('./'+name+'.webp'+(name==='bird'?'?v=4':''));
  const {width,height} = texture.image;
  const canvas = Object.assign(document.createElement('canvas'), {width,height});
  const context = canvas.getContext('2d');
  context.drawImage(texture.image,0,0);
  const pixels = context.getImageData(0,0,width,height);
  const original = pixels.data.slice();
  const contact = name.startsWith('dino') || name === 'bird';
  // Measure inward from every alpha boundary, including gaps between limbs.
  const edgeBand=Math.max(2,Math.round(Math.min(width,height)*.013));
  const stride=width+2;
  const distance=new Uint16Array(stride*(height+2));
  for(let y=1;y<=height;y++) for(let x=1;x<=width;x++){
    const i=y*stride+x;
    if(original[((y-1)*width+x-1)*4+3]>180)
      distance[i]=1+Math.min(distance[i-1],distance[i-stride],distance[i-stride-1],distance[i-stride+1]);
  }
  for(let y=height;y>0;y--) for(let x=width;x>0;x--){
    const i=y*stride+x;
    distance[i]=Math.min(distance[i],1+Math.min(distance[i+1],distance[i+stride],distance[i+stride-1],distance[i+stride+1]));
  }
  for(let y=0;y<height;y++) for(let x=0;x<width;x++){
    const i=(y*width+x)*4;
    if(original[i+3]<24) continue;
    const rgb=original.subarray(i,i+3);
    const low=Math.min(...rgb), high=Math.max(...rgb);
    // Tint the baked-in pale ground between the feet. Keep the darker claws.
    if(contact && y>height*.956 && low>145 && high-low<48){
      pixels.data[i]=115; pixels.data[i+1]=103; pixels.data[i+2]=67;
      pixels.data[i+3]=Math.min(original[i+3],120);
      continue;
    }
    const depth=distance[(y+1)*stride+x+1];
    if(depth>edgeBand || low<172 || high-low>72) continue;
    // Borrow local color from solid interior pixels. Favor darker samples so
    // a bright backdrop cannot simply be averaged back into the rim.
    const radius=edgeBand*3;
    const sum=[0,0,0];
    let weight=0;
    for(let dy=-radius;dy<=radius;dy++) for(let dx=-radius;dx<=radius;dx++){
      const sx=x+dx,sy=y+dy;
      if(sx<0||sx>=width||sy<0||sy>=height||
         distance[(sy+1)*stride+sx+1]<=edgeBand) continue;
      const j=(sy*width+sx)*4;
      const sampleLow=Math.min(original[j],original[j+1],original[j+2]);
      const w=Math.max(0,low-sampleLow-7)/(1+Math.hypot(dx,dy));
      weight+=w;
      for(let c=0;c<3;c++)sum[c]+=original[j+c]*w;
    }
    const blend=.98-.36*depth/edgeBand;
    for(let c=0;c<3;c++)pixels.data[i+c]=weight
      ? rgb[c]*(1-blend)+sum[c]/weight*blend
      : rgb[c]*(1-.14*blend);
  }
  context.putImageData(pixels,0,0);
  texture.dispose();
  const masked=new T.CanvasTexture(canvas);
  masked.colorSpace=T.SRGBColorSpace;
  return masked;
}
function character(texture,x,z,base,height) {
  const actor=new T.Mesh(new T.PlaneGeometry(1,height),new T.MeshBasicMaterial({map:texture,alphaTest:.18,transparent:true,side:T.DoubleSide}));
  actor.scale.x=height*texture.image.width/texture.image.height;
  actor.position.set(x,base+height/2,z);
  scene.add(actor);
  sprites.push(actor);
  return actor;
}
const held=new Set(), player=new T.Vector3(0,1.56,7.2);
const action=document.querySelector('.action');
const voice=new Audio('./kindness.wav');
voice.preload='auto';
let heading=0,drag=null, started=null, state='waiting', actors=null;
const birdStart=new T.Vector3(-3.1,.33,-1.8);
const birdFinish=new T.Vector3(2.27,1.27,-2.7);
const dinoStart=new T.Vector3(0,1.325,-2.4);
const dinoFinish=new T.Vector3(-.76,1.325,-3.1);
let framed=false;
const shadowCanvas=Object.assign(document.createElement('canvas'),{width:64,height:64});
const shadowContext=shadowCanvas.getContext('2d');
const falloff=shadowContext.createRadialGradient(32,32,4,32,32,31);
falloff.addColorStop(0,'rgba(65,49,25,.48)');
falloff.addColorStop(.55,'rgba(65,49,25,.26)');
falloff.addColorStop(1,'rgba(65,49,25,0)');
shadowContext.fillStyle=falloff;
shadowContext.fillRect(0,0,64,64);
const shadowTexture=new T.CanvasTexture(shadowCanvas);
shadowTexture.colorSpace=T.SRGBColorSpace;
const groundShadows=[[-3.1,-1.8,.86,.5],[0,-2.4,2.02,.92]].map(([x,z,w,h])=>{
  const shadow=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:shadowTexture,transparent:true,depthWrite:false}));
  shadow.rotation.x=-Math.PI/2;
  shadow.position.set(x,.012,z);
  scene.add(shadow);
  return shadow;
});
const loadNames=['dino','dino-1','dino-2','dino-3','dino-4','bird','perch-left','perch-right'];
Promise.all(loadNames.map(loadTexture)).then(([idle,lift,raise,open,invite,blue,left,right])=>{
  const dino=character(idle,0,-2.4,0,2.65);
  const bird=character(blue,-3.1,-1.8,0,.66);
  character(left,3.22,-2.7,.946,.58);
  character(right,4.08,-2.7,.935,.53);
  actors={dino,bird,poses:[idle,lift,raise,open,invite]};
}).catch(()=>{state='failed';});
obstacles.push([0,-2.4,.75]);

function setPose(actor,texture) {
  if(actor.material.map===texture)return;
  actor.material.map=texture;
  actor.scale.x=2.65*texture.image.width/texture.image.height;
}
function reset(){
  player.set(0,1.56,7.2);heading=0;started=null;state='waiting';framed=false;
  voice.pause();voice.currentTime=0;
  if(actors){
    actors.dino.position.copy(dinoStart);
    actors.bird.position.copy(birdStart);
    setPose(actors.dino,actors.poses[0]);
  }
}
function begin(){
  if(!actors || (state!=='waiting' && state!=='together'))return;
  if(state==='together')reset();
  state='crossing';started=performance.now();
  voice.play().catch(()=>{ /* The on-screen dialogue remains visible. */ });
}
action.addEventListener('click',begin);
function updateStory(now){
  if(state==='crossing'){
    const elapsed=(now-started)/1000;
    const step=Math.min(1,elapsed/1.2);
    if(!framed && elapsed>1.65){
      heading=Math.atan2(player.x-2.0,player.z+2.7);
      framed=true;
    }
    actors.dino.position.lerpVectors(dinoStart,dinoFinish,step*step*(3-2*step));
    const sequence=[0,1,2,3,4,4,4,4,3,2,1,0];
    setPose(actors.dino,actors.poses[sequence[Math.min(11,Math.floor(elapsed*6))]]);
    const u=T.MathUtils.clamp((elapsed-1.15)/2.5,0,1);
    actors.bird.position.lerpVectors(birdStart,birdFinish,u);
    actors.bird.position.z+=Math.sin(Math.PI*u)*1.7;
    actors.bird.position.y=.33+(birdFinish.y-.33)*Math.pow(u,9)+.18*Math.abs(Math.sin(Math.PI*5*u));
    if(u===1)state='together';
  }
  const message=state==='failed'?'The character art could not load. Reload to try again.'
    :!actors?'Loading the clearing…'
    :state==='crossing'?'Dino: “Let’s make room for everyone.”'
    :state==='together'?'The blue bird has joined the others.'
    :'Select Make room beside Dino, or press E.';
  if(hint.textContent!==message)hint.textContent=message;
  if(actors){
    groundShadows[0].position.x=actors.bird.position.x;
    groundShadows[0].position.z=actors.bird.position.z;
    groundShadows[0].visible=state!=='together';
    groundShadows[1].position.x=actors.dino.position.x;
    groundShadows[1].position.z=actors.dino.position.z;
    const dinoObstacle=obstacles.at(-1);
    dinoObstacle[0]=actors.dino.position.x;
    dinoObstacle[1]=actors.dino.position.z;
  }
}
const keys={ArrowUp:'w',ArrowDown:'s',ArrowLeft:'a',ArrowRight:'d'};
const key=e=>keys[e.key]||e.key.toLowerCase();
window.addEventListener('keydown',e=>{if(key(e)==='e'&&!e.repeat)begin();if('wasd'.includes(key(e))&&key(e).length===1){e.preventDefault();held.add(key(e));}});
window.addEventListener('keyup',e=>held.delete(key(e)));
window.addEventListener('blur',()=>held.clear());
for(const button of document.querySelectorAll('[data-key]')){
  button.addEventListener('pointerdown',e=>{button.setPointerCapture(e.pointerId);held.add(button.dataset.key);});
  for(const event of ['pointerup','pointercancel','lostpointercapture'])button.addEventListener(event,()=>held.delete(button.dataset.key));
}
const canvas=renderer.domElement;
canvas.addEventListener('pointerdown',e=>{canvas.setPointerCapture(e.pointerId);drag=e.clientX;});
canvas.addEventListener('pointermove',e=>{if(drag!==null){heading-=(e.clientX-drag)*.007;drag=e.clientX;}});
for(const event of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(event,()=>drag=null);
document.querySelector('.reset').addEventListener('click',reset);
function resize(){camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);}
window.addEventListener('resize',resize);resize();
function canWalk(x,z){return Math.abs(x)<10&&z>-9&&z<10&&obstacles.every(([a,b,r])=>Math.hypot(x-a,z-b)>r+.2);}
const tagPoint=new T.Vector3();
function placeAction(){
  action.hidden=!actors || (state!=='waiting' && state!=='together');
  if(action.hidden)return;
  const label=state==='together'?'Replay Make room':'Make room';
  if(action.textContent!==label)action.textContent=label;
  const dino=actors.dino;
  camera.updateMatrixWorld();
  tagPoint.copy(dino.position);
  tagPoint.y+=.55;
  tagPoint.project(camera);
  action.hidden=tagPoint.z < -1 || tagPoint.z > 1 || Math.abs(tagPoint.x)>1 || Math.abs(tagPoint.y)>1;
  if(action.hidden)return;
  const x=(tagPoint.x+1)*innerWidth/2;
  const y=(1-tagPoint.y)*innerHeight/2;
  const side=x+action.offsetWidth+45<innerWidth?1:-1;
  const left=x+side*45-(side<0?action.offsetWidth:0);
  action.style.left=Math.max(8,Math.min(innerWidth-action.offsetWidth-8,left))+'px';
  action.style.top=Math.max(8,Math.min(innerHeight-action.offsetHeight-8,y-action.offsetHeight/2))+'px';
}
const clock=new T.Clock();
renderer.setAnimationLoop(now=>{
  updateStory(now);
  const dt=Math.min(.04,clock.getDelta());
  heading+=(Number(held.has('a'))-Number(held.has('d')))*1.8*dt;
  const distance=(Number(held.has('w'))-Number(held.has('s')))*3.2*dt;
  const x=player.x-Math.sin(heading)*distance,z=player.z-Math.cos(heading)*distance;
  if(canWalk(x,player.z))player.x=x;
  if(canWalk(player.x,z))player.z=z;
  camera.position.copy(player);
  camera.rotation.set(-.045,heading,0,'YXZ');
  for(const actor of sprites)actor.rotation.y=Math.atan2(player.x-actor.position.x,player.z-actor.position.z);
  placeAction();
  renderer.render(scene,camera);
});
