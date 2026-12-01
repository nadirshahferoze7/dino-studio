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
async function character(name,x,z,base,height,tint=0xffffff){
  const texture = await textures.loadAsync('./'+name+'.webp');
  texture.colorSpace=T.SRGBColorSpace;
  const width=height*texture.image.width/texture.image.height;
  const actor=new T.Mesh(new T.PlaneGeometry(width,height),new T.MeshBasicMaterial({map:texture,color:tint,alphaTest:.4,side:T.DoubleSide}));
  actor.position.set(x,base+height/2,z);
  scene.add(actor);
  sprites.push(actor);
  const shadow = object(new T.CircleGeometry(1,28),0x677649,x,base+.008,z);
  shadow.rotation.x=-Math.PI/2;
  shadow.scale.set(width*.32,width*.19,1);
  shadow.castShadow=false;
}
Promise.all([character('dino',0,-2.4,0,2.65),character('bird',-3.1,-1.8,0,.66),character('bird',3.05,-2.7,.96,.57,0xffdc80),character('bird',4.01,-2.7,.96,.52,0xffcf75)]).catch(()=>{hint.textContent='Some characters could not load. Reload to try again.';});
obstacles.push([0,-2.4,.75]);

const held=new Set(), player=new T.Vector3(0,1.56,7.2);
let heading=0,drag=null, near=false;
function reset(){
  player.set(0,1.56,7.2);heading=0;near=false;
  hint.textContent='Follow the path to Dino.';
}
const keys={ArrowUp:'w',ArrowDown:'s',ArrowLeft:'a',ArrowRight:'d'};
const key=e=>keys[e.key]||e.key.toLowerCase();
window.addEventListener('keydown',e=>{if('wasd'.includes(key(e))&&key(e).length===1){e.preventDefault();held.add(key(e));}});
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
const clock=new T.Clock();
renderer.setAnimationLoop(()=>{
  const dt=Math.min(.04,clock.getDelta());
  heading+=(Number(held.has('a'))-Number(held.has('d')))*1.8*dt;
  const distance=(Number(held.has('w'))-Number(held.has('s')))*3.2*dt;
  const x=player.x-Math.sin(heading)*distance,z=player.z-Math.cos(heading)*distance;
  if(canWalk(x,player.z))player.x=x;
  if(canWalk(player.x,z))player.z=z;
  camera.position.copy(player);
  camera.rotation.set(-.045,heading,0,'YXZ');
  for(const actor of sprites)actor.rotation.y=Math.atan2(player.x-actor.position.x,player.z-actor.position.z);
  const close=Math.hypot(player.x,player.z+2.4)<3.25;
  if(close!==near){near=close;hint.textContent=near?'You’ve reached Dino. Look toward the log.':'Follow the path to Dino.';}
  renderer.render(scene,camera);
});
