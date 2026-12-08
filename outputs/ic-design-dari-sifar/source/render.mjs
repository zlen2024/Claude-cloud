import {createCanvas, loadImage} from '@napi-rs/canvas';
import {readFileSync, writeFileSync, mkdirSync, existsSync} from 'node:fs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {scenes, chapters, stages} from './visuals.mjs';

const ROOT = new URL('../', import.meta.url);
const file = p => new URL(p, ROOT);
const nativePath = p => decodeURIComponent(file(p).pathname);
const ep = process.argv[2];
const shots = readFileSync(file('source/ep'+ep+'.txt'), 'utf8').trim().split(/\n\s*\n/).map(block => {
  const [head, ...narration] = block.split('\n');
  const [id, chapter, scene, title, note, source] = head.split('|');
  if (!source || !scenes[scene]) throw Error('Unknown or incomplete scene '+head);
  return {id, chapter, scene, title, note, source, narration:narration.join(' ')};
});
const shorts = process.argv[3] === 'sample';
const W=1280, H=720, FPS=8;
const canvas=createCanvas(W,H), ctx=canvas.getContext('2d');
export const C={bg:'#0a1020', panel:'#141e34', card:'#1b2942', stroke:'#3a5070', text:'#f0f5ff', faint:'#acc0db', mint:'#55ebc3', blue:'#74bfff', amber:'#ffd173', coral:'#ff90a4', muted:'#607895'};

function label(s,x,y,n=30,color=C.text,align='left',weight=650,font='DejaVu Sans') {
  ctx.font=weight+' '+n+'px "'+font+'"';
  ctx.textAlign=align;
  ctx.textBaseline='middle';
  ctx.fillStyle=color; ctx.fillText(String(s),x,y);
}
function box(x,y,w,h,fill=C.panel,stroke=null,r=18) {
  ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fillStyle=fill;ctx.fill();
  if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=2;ctx.stroke();}
}
function ln(points,color=C.stroke,w=3) {
  ctx.beginPath();ctx.moveTo(points[0][0],points[0][1]);
  for (const p of points.slice(1)) ctx.lineTo(...p);
  ctx.lineWidth=w;ctx.lineJoin='round';ctx.lineCap='round';ctx.strokeStyle=color;ctx.stroke();
}
function node(x,y,s,c=C.mint) {ctx.fillStyle=c;ctx.beginPath();ctx.arc(x,y,s,0,Math.PI*2);ctx.fill();}
function arrow(x,y,xx,yy,c=C.stroke) {
  ln([[x,y],[xx,yy]],c,3);
  const a=Math.atan2(yy-y,xx-x);
  ln([[xx-13*Math.cos(a-.48),yy-13*Math.sin(a-.48)],[xx,yy],[xx-13*Math.cos(a+.48),yy-13*Math.sin(a+.48)]],c,3);
}
function textFit(s,x,y,n,max,color=C.text,align='left') {
  while (n>12) {
    ctx.font='650 '+n+'px "DejaVu Sans"';
    if(ctx.measureText(s).width<=max) break;
    n--;
  }
  label(s,x,y,n,color,align);
}
function tile(s,x,y,w,h,active=false,accent=C.mint) {
  box(x,y,w,h,active?'#243b4a':C.card,active?accent:C.stroke);
  textFit(s,x+w/2,y+h/2,32,w-24,active?accent:C.text,'center');
}
function chip(x,y,w,h,active) {
  for(let i=0;i<8;i++) {
    const z=x+w*(i+1)/9;
    ln([[z,y-17],[z,y+11]],C.stroke,6);
    ln([[z,y+h-11],[z,y+h+17]],C.stroke,6);
  }
  box(x,y,w,h,C.card,C.blue,16);
  label('IC',x+w/2,y+h/2,60,active?C.mint:C.text,'center',750);
}
function progress(p,n){return Math.min(n-1,Math.floor(Math.max(0,p)*n));}
const threeFrames=[];
for(let i=0;i<32;i++) {
  const p='source/mos-frames/frame-'+String(i).padStart(2,'0')+'.png';
  if(existsSync(file(p))) threeFrames.push(await loadImage(file(p)));
}
const ui={label,box,ln,node,arrow,textFit,tile,chip,progress,C,ctx,threeFrames};
const backdrop=createCanvas(W,H);
const back=backdrop.getContext('2d');
back.fillStyle=C.bg;
back.fillRect(0,0,W,H);
back.fillStyle='#162238';
for(let i=0;i<45;i++) for(let j=0;j<24;j++) back.fillRect(i*29,j*29,2,2);
function paint(shot,p,overall) {
  ctx.drawImage(backdrop,0,0);
  label('IC DESIGN DARI SIFAR',54,38,18,C.mint);
  label('VIDEO '+Number(ep)+'  /  BAB '+shot.chapter+' · '+chapters[shot.chapter],1226,38,17,C.faint,'right');
  textFit(shot.title,53,103,52,1174);
  ln([[53,147],[1226,147]],C.stroke,1);
  box(53,172,1174,429,C.panel,C.stroke,24);
  scenes[shot.scene](ui,p);
  textFit(shot.note,54,633,25,1170,C.text);
  label(shot.source,54,673,17,C.faint);
  label(stages[Number(ep)-1],1226,673,17,C.mint,'right');
  ctx.fillStyle=C.stroke;ctx.fillRect(0,713,W,7);
  ctx.fillStyle=C.mint;ctx.fillRect(0,713,W*overall,7);
}
mkdirSync(file('renders'),{recursive:true});
if(shorts) {
  for(const shot of shots){
    paint(shot,.56,.5);
    writeFileSync(file('renders/preview-'+shot.id+'.png'),canvas.toBuffer('image/png'));
  }
  process.exit(0);
}
const marks=JSON.parse(readFileSync(file('renders/episode-'+ep+'.json'),'utf8'));
const total=marks.reduce((a,b)=>a+b.frames,0);
let current=0;
const ff=spawn('ffmpeg',['-hide_banner','-loglevel','warning','-y','-f','rawvideo','-pixel_format','rgba','-video_size',W+'x'+H,
  '-framerate',String(FPS),'-i','pipe:0','-i',nativePath('renders/episode-'+ep+'.wav'),'-i',nativePath('IC-Design-'+ep+'.srt'),'-map','0:v','-map','1:a','-map','2:s','-vf','fps=24,format=yuv420p',
  '-threads','3','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','128k','-metadata:s:a:0','language=msa','-c:s','mov_text','-metadata:s:s:0','language=msa','-movflags','+faststart',
  nativePath('IC-Design-'+ep+'.mp4')],{stdio:['pipe','inherit','inherit']});
const completed=once(ff,'exit');
for(let i=0;i<shots.length;i++) {
  const shot=shots[i], mark=marks[i];
  if(shot.id!==mark.id) throw Error('Timeline mismatch '+shot.id);
  const animateFrames=mark.speechFrames;
  for(let f=0;f<mark.frames;f++){
    const p=Math.min(.999,f/Math.max(1,animateFrames-1));
    paint(shot,p,current++/total);
    if(!ff.stdin.write(canvas.data())) await once(ff.stdin,'drain');
  }
  console.log(shot.id,mark.frames+' frames');
}
ff.stdin.end();
const [code]=await completed;
if(code!==0) throw Error('Failed to encode episode '+ep);
