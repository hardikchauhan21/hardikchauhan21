import * as THREE from 'three';
const W=1280,H=520,COLS=190,ROWS=84,DUR=2.6,WORDS=[['HARDIK','CHAUHAN'],['BUILDS','AI'],['BREAKS','IT'],['FIXES','IT']];
const YEL=new THREE.Color('#ffd83d'),RED=new THREE.Color('#ff4b4b'),BASE=new THREE.Color('#1b212c');
let R,S,C,mesh,masks;const rnd=(i,s)=>{const x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
function mask(lines){const c=document.createElement('canvas');c.width=COLS;c.height=ROWS;const g=c.getContext('2d');g.fillStyle='#fff';g.textBaseline='alphabetic';
 g.font='800 27px HG';lines.forEach((l,i)=>{g.letterSpacing='1px';g.textAlign='center';g.fillText(l,COLS/2,39+i*24)});const d=g.getImageData(0,0,COLS,ROWS).data;return Array.from({length:COLS*ROWS},(_,i)=>d[i*4+3]/255>.5?1:0)}
window.init=async()=>{await document.fonts.load('800 27px HG');
 R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.15;document.body.appendChild(R.domElement);
 S=new THREE.Scene();S.background=new THREE.Color('#080a0f');S.fog=new THREE.Fog('#080a0f',118,200);
 C=new THREE.PerspectiveCamera(30,W/H,1,400);
 S.add(new THREE.HemisphereLight('#a9bfff','#0a0c12',.9));
 const k=new THREE.DirectionalLight('#fff4d6',3.4);k.position.set(-50,60,45);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-85,right:85,top:55,bottom:-55,near:1,far:220});k.shadow.bias=-.0008;S.add(k);
 const p=new THREE.DirectionalLight('#4f6dff',1.1);p.position.set(70,-30,28);S.add(p);
 mesh=new THREE.InstancedMesh(new THREE.BoxGeometry(.88,.88,1),new THREE.MeshStandardMaterial({roughness:.42,metalness:.15}),COLS*ROWS);mesh.castShadow=mesh.receiveShadow=true;mesh.frustumCulled=false;S.add(mesh);masks=WORDS.map(mask)};
const back=x=>{x=Math.min(1,Math.max(0,x));const c=1.5;return 1+(c+1)*(x-1)**3+c*(x-1)**2},sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
const o=new THREE.Object3D(),col=new THREE.Color();
window.draw=t=>{const T=DUR*4;t%=T;const ph=Math.floor(t/DUR),u=t-ph*DUR,prev=(ph+3)%4,a=2*Math.PI*t/T;
 C.position.set(-15+8*Math.sin(a),-31+3*Math.cos(a),118);C.lookAt(-1.5,.6,0);
 for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){const i=r*COLS+c,d=Math.min(1,Math.max(0,(c-32)/126))*.75+rnd(i,1)*.22+(r/ROWS)*.12;
  const inn=back((u-d)/.45),out=1-sm((u-d+.05)/.35),A=masks[ph][i],B=masks[prev][i];
  let on=A&&B?Math.max(inn,out):A?inn:B?out:0;
  const breakAmt=(ph===2?sm((u-1.15)/.5):0)+(prev===2?out:0),isBr=(ph===2&&A)||(prev===2&&B&&!A)||(prev===2&&A&&B);
  let h=.6+.35*Math.sin(c*.16+a*2)*Math.cos(r*.2-a)+on*4.2,rx=0,ry=0,dx=0,dy=0,z=0;
  const pulse=Math.exp(-(((u-d)/.16)**2));h+=pulse*1.6;
  if(isBr&&breakAmt>0){const q=rnd(i,2);const e=breakAmt*(q>.62?1:.16);rx=(rnd(i,3)-.5)*1.5*e;ry=(rnd(i,4)-.5)*1.5*e;z=(rnd(i,5)-.35)*4.5*e;dx=(rnd(i,6)-.5)*1.4*e;dy=(rnd(i,7)-.6)*1.8*e}
  h=Math.max(.1,h);o.position.set(c-COLS/2+dx,ROWS/2-r+dy,h/2+z);o.rotation.set(rx,ry,0);o.scale.set(1,1,h);o.updateMatrix();mesh.setMatrixAt(i,o.matrix);
  const w=Math.min(1,Math.max(0,on));col.copy(BASE).lerp(YEL,w);if(isBr&&prev===2)col.copy(BASE).lerp(YEL,w).lerp(RED,A?1-sm((u-d)/.3):w);if(isBr&&ph===2&&A)col.copy(BASE).lerp(YEL,w).lerp(RED,sm((u-.95)/.2)*w);col.lerp(new THREE.Color('#fff1b0'),pulse*.35);mesh.setColorAt(i,col)}
 mesh.instanceMatrix.needsUpdate=true;mesh.instanceColor.needsUpdate=true;R.render(S,C);return R.domElement.toDataURL('image/jpeg',.95)};
