export const chapters={1:'Peta jalan',2:'Binari & heks',3:'Boolean & get logik',4:'Litar gabungan & adder',5:'Latch & flip-flop',6:'Counter, register & FSM',7:'MOS & CMOS',8:'Delay & kuasa',9:'Verilog asas',10:'Verilog berjujukan',11:'DSCH & Microwind',12:'Kajian & projek',13:'Kuiz & glosari'};
export const stages=['BIT → GET → ADDER','MEMORI → TRANSISTOR','CMOS → RTL → TESTBENCH','LAYOUT → PROJEK CIP'];

function flow(u,p,items,caption='',start=110,end=1170) {
  const {tile,arrow,label,C,progress,node}=u, active=progress(p,items.length);
  const gap=29, width=(end-start-gap*(items.length-1))/items.length;
  items.forEach((s,i)=>{
    const x=start+i*(width+gap);
    tile(s,x,332,width,100,i<=active);
    if(i<items.length-1) arrow(x+width+4,382,x+width+gap-4,382,i<active?C.mint:C.stroke);
    if(i===active) node(x+width/2,465,5,C.mint);
  });
  if(caption) label(caption,640,534,25,C.faint,'center');
}
function bits(u,p,word,formula) {
  const {tile,label,C,progress,arrow}=u, active=progress(p,5);
  [8,4,2,1].forEach((v,i)=>{
    const x=188+i*238;
    label(v,x+86,260,32,C.blue,'center');
    tile(word[i],x,298,172,115,word[i]==='1' && i<=active);
    if (word[i]==='1' && i<=active) arrow(x+86,426,x+86,465,C.mint);
  });
  label(formula[Math.min(active,formula.length-1)],640,512,39,C.mint,'center');
}
function boolean(u,p,exclusive=false) {
  const {tile,label,C,progress,ln,node}=u;
  const idx=progress(p,4), a=idx>>1,b=idx&1, y=exclusive?a^b:1-(a&b);
  tile('A = '+a,120,278,133,64,a===1,C.blue);
  tile('B = '+b,120,413,133,64,b===1,C.blue);
  ln([[253,310],[325,310],[325,349],[395,349]],a?C.blue:C.stroke,5);
  ln([[253,444],[325,444],[325,409],[395,409]],b?C.blue:C.stroke,5);
  tile(exclusive?'XOR':'NAND',395,312,187,132,true);
  ln([[582,378],[670,378]],y?C.mint:C.stroke,5);
  node(675,378,8,y?C.mint:C.muted);
  label('Y = '+y,583,467,32,C.mint);
  ['A','B','Y'].forEach((v,i)=>label(v,805+i*130,230,27,C.blue,'center'));
  for(let i=0;i<4;i++){
    const aa=i>>1,bb=i&1, yy=exclusive?aa^bb:1-(aa&bb);
    if(i===idx) u.box(747,258+i*70,373,58,'#23403e',C.mint,12);
    [aa,bb,yy].forEach((v,j)=>label(v,805+j*130,286+i*70,31,i===idx?C.mint:C.text,'center'));
  }
}
function adder(u,p,overflow=false) {
  const {tile,arrow,label,C,progress}=u;
  const a=overflow?15:5,b=overflow?1:3, active=progress(p,5), data=[];
  let carry=0;
  for(let i=0;i<4;i++) {
    const aa=(a>>i)&1,bb=(b>>i)&1, s=aa+bb+carry;
    data[i]={a:aa,b:bb,ci:carry,s:s&1,co:s>>1};
    carry=s>>1;
  }
  label('Bit',104,237,21,C.faint);label('A',105,301,27,C.blue);
  label('B',105,358,27,C.blue);label('Jumlah',80,507,25,C.mint);
  for(let i=0;i<4;i++) {
    const x=920-200*i,d=data[i];
    label('2^'+i,x+55,237,22,C.faint,'center');
    label(d.a,x+55,301,35,C.blue,'center');label(d.b,x+55,358,35,C.blue,'center');
    tile('FA '+i,x,398,110,64,i<=active);
    label(i<=active?d.s:'·',x+55,509,40,i<=active?C.mint:C.faint,'center');
    if(i<=active) {
      arrow(x-5,430,x-85,430,d.co?C.amber:C.stroke);
      label(d.co,x-44,391,25,C.amber,'center');
    }
  }
  label(active>=3?data[3].co:'·',192,509,40,C.amber,'center');
  label('carry akhir',188,551,18,C.faint,'center');
}
function half(u,p,full=false) {
  const {tile,label,arrow,C,progress}=u, k=progress(p,4);
  if(full){
    const lanes=[[303,282,'XOR'],[534,282,'XOR'],[303,438,'AND'],[534,438,'AND'],[838,438,'OR']];
    lanes.forEach(([x,y,v],i)=>tile(v,x,y,120,64,k>=Math.min(i,3)));
    label('A, B',130,323,29,C.blue);
    label('Cᵢₙ',137,235,29,C.amber);
    const wire=(pts,active)=>u.ln(pts,active?C.mint:C.stroke,3);
    wire([[218,314],[302,314]],true);
    wire([[246,314],[246,470],[303,470]],k>=2);
    wire([[423,313],[534,313]],k>=1);
    wire([[481,313],[481,470],[534,470]],k>=2);
    wire([[204,235],[509,235],[509,297],[534,297]],k>=1);
    wire([[509,235],[509,454],[534,454]],k>=2);
    wire([[655,313],[1020,313]],k>=1);
    wire([[423,470],[451,470],[451,530],[799,530],[799,482],[838,482]],k>=3);
    wire([[654,469],[838,469]],k>=2);
    wire([[958,470],[1020,470]],k>=3);
    label('S',1051,311,34,C.mint);
    label('Cₒᵤₜ',1051,470,34,C.amber);
    label('Contoh: 1 + 1 + 1 = 11₂  ·  S = 1, Cₒᵤₜ = 1',642,564,25,C.text,'center');
  } else {
    tile('A = 1',132,265,140,73,true,C.blue);tile('B = 1',132,430,140,73,true,C.blue);
    arrow(272,301,504,301,C.blue);arrow(272,466,504,466,C.blue);
    u.ln([[288,301],[377,301],[377,465],[488,465]],C.stroke,3);
    u.ln([[288,466],[424,466],[424,301],[488,301]],C.stroke,3);
    tile('XOR',506,254,181,96,k>=1);tile('AND',506,420,181,96,k>=2);
    arrow(687,301,842,301,C.stroke);arrow(687,467,842,467,C.stroke);
    tile('S = ?',845,254,233,96,k>=1);
    tile('Carry = ?',845,420,233,96,k>=2,C.amber);
  }
}
function wave(u,p,kind) {
  const {ln,label,node,C}=u, x0=240, w=910, rows=3, base=260, height=98;
  const D=kind==='latch'?[0,1,0,1,0,1,0,0]:[0,1,1,0,0,0,0,1];
  const control=kind==='latch'?[0,1,1,0,0,1,1,0]:[0,0,1,0,0,0,1,0];
  let val=0;
  const Q=D.map((v,i)=>{ if(kind==='latch'?control[i]:control[i]&&!control[i-1]) val=v; return val; });
  const timeline=kind==='dff'?Math.min(4.7,8*p+.2):Math.min(8,Math.max(kind==='hold'?3.5:.2,8*p));
  for(let i=0;i<=8;i++) ln([[x0+w*i/8,214],[x0+w*i/8,526]],C.stroke,1);
  for(let r=0;r<rows;r++){
    const y=base+r*height;
    label(['D',kind==='latch'?'EN':'CLK','Q'][r],110,y,28,C.text);
    label('1',185,y-27,15,C.faint);label('0',185,y+26,15,C.faint);
    const data=[D,control,Q][r], pts=[];
    for(let i=0;i<data.length&&i<=timeline;i++) {
      const x=x0+w*i/8, yv=y+(data[i]?-26:26);
      if(i>0) pts.push([x,y+(data[i-1]?-26:26)]);
      pts.push([x,yv],[x0+w*Math.min(timeline,i+1)/8,yv]);
    }
    ln(pts,[C.blue,C.amber,C.mint][r],4);
  }
  const x=x0+w*timeline/8;
  ln([[x,210],[x,530]],C.text,2); node(x,531,4,C.text);
  for(const e of kind==='latch'?[]:[2,6]) {
    const xx=x0+w*e/8;
    ln([[xx,216],[xx,518]],'#ba9352',1.5);
    label('↑',xx,547,27,C.amber,'center');
  }
  label('Masa →',1129,568,20,C.faint,'right');
}
function mos(u,p,on) {
  const {threeFrames,ctx,label,arrow,C,progress}=u, phase=progress(p,4);
  if (!threeFrames.length) throw Error('Three.js MOS frames required');
  const n=on?16+Math.min(15,Math.floor(16*p)):Math.min(15,Math.floor(16*p));
  ctx.drawImage(threeFrames[n],108,198,780,376);
  label(on?'Saluran terbentuk':'Saluran belum terbentuk',918,253,23,on?C.mint:C.faint);
  [['Gate',C.amber],['Oksida',C.blue],['Source / drain',C.mint],['Substrat jenis p',C.coral]].forEach(([s,c],i)=>{
    u.node(939,315+i*53,7,c); label(s,957,315+i*53,20,phase>=i?C.text:C.faint);
  });
  label('Model konseptual',1120,553,16,C.faint,'right');
}
function transistor(u,p,nand=false) {
  const {tile,ln,label,progress,node,C}=u, index=progress(p,nand?4:2), a=nand?index>>1:index,b=index&1;
  const up=nand?!(a&&b):!a, down=!up;
  label('VDD',655,219,26,C.coral,'center');
  label('GND',655,560,26,C.blue,'center');
  label(nand?'A = '+a+'   B = '+b:'A = '+a,160,373,34,C.text);
  const top=C.coral,bottom=C.blue,x=655;
  ln([[x,248],[x,266]],up?top:C.stroke,6);
  ln([[x,354],[x,425]],up?top:bottom,6);
  ln([[x,510],[x,538]],down?bottom:C.stroke,6);
  if(nand) {
    ln([[x,266],[x-108,266],[x-108,356],[x+108,356],[x+108,266],[x,266]],up?top:C.stroke,4);
    tile('pA',x-151,285,86,51,!a,top);
    tile('pB',x+65,285,86,51,!b,top);
    tile('nA',x-43,427,86,41,a!==0,bottom);
    tile('nB',x-43,471,86,41,b!==0,bottom);
  }else{
    tile('pMOS',x-75,270,150,82,up,top);
    tile('nMOS',x-75,428,150,82,down,bottom);
  }
  ln([[x,386],[970,386]],up?top:bottom,5);node(x,386,8,up?top:bottom);
  label('Y = '+Number(up),1000,388,34,C.mint);
  label(up?'tarik naik':'tarik turun',975,445,24,C.faint);
}
function code(u,p,lines,outputs) {
  const {box,label,tile,progress,C,textFit}=u, k=progress(p,lines.length);
  box(84,218,720,335,'#0e172a',C.stroke,20);
  lines.forEach((line,i)=>{
    const y=249+i*Math.min(49,284/lines.length);
    if(i===k) box(102,y-18,680,38,'#263f4c',null,8);
    label(String(i+1).padStart(2,'0'),123,y,18,C.muted);
    label(line,165,y,line.length>44?20:24,i===k?C.mint:C.text,'left',550,'DejaVu Sans Mono');
  });
  outputs.forEach((t,i)=>tile(t,841,250+i*90,343,70,k>=i,C.blue));
}
function timing(u,p) {
  const {ln,label,node,arrow,C}=u, left=170,right=1110, top=233,base=514,x0=350;
  arrow(left,base,right,base);arrow(left,base,left,top-14);
  label('V / VDD',110,229,19,C.faint);label('Masa relatif',1110,550,19,C.faint,'right');
  [0,.5,1].forEach(v=>label(v,left-20,base-v*(base-top),18,C.faint,'right'));
  const mid=(base+top)/2;
  ln([[left,mid],[right,mid]],C.stroke,2);
  ln([[left,base],[x0,base],[x0,top],[right,top]],C.blue,3);
  const tau=[115,233], colors=[C.mint,C.amber];
  for(let i=0;i<2;i++){
    const pts=[];
    const xmax=Math.max(x0+1,x0+p*(right-x0));
    for(let x=x0;x<=xmax;x+=3) pts.push([x,top+(base-top)*Math.exp(-(x-x0)/tau[i])]);
    ln(pts,colors[i],4);
    const x=x0+tau[i]*Math.LN2;
    if(x<=xmax) {
      node(x,mid,7,colors[i]);
      ln([[x,mid],[x,base]],colors[i],1.5);
    }
  }
  label('Input',855,309,21,C.blue);
  label('Output, C kecil',855,349,21,C.mint);
  label('Output, C lebih besar',855,389,21,C.amber);
  label('Titik 50%',742,mid+29,20,C.faint);
}
function power(u,p) {
  const {label,box,C,ln,progress}=u, k=progress(p,4);
  label('P ≈ α C V² f',640,242,52,C.text,'center');
  [[210,1,'V'],[520,4,'2V']].forEach(([x,n,v],i)=>{
    const h=n*48, show=(i===0 || k>=2);
    if(show){
      box(x,505-h,178,h,i===0?'#26574c':'#7c572c',i===0?C.mint:C.amber,10);
      label(n+'× P',x+89,484-h,32,i===0?C.mint:C.amber,'center');
    }
    label(v,x+89,534,27,C.text,'center');
  });
  ln([[160,505],[755,505]],C.stroke,2);
  label('Pembolehubah lain tetap',805,358,24,C.blue);
  label('α: peralihan naik / kitar',805,405,22,C.faint);
  label('C: beban  ·  f: frekuensi',805,451,22,C.faint);
}
function splitFigure(u,p,items) {
  const {box,textFit,label,C,progress}=u,k=progress(p,items.length);
  const width=(1080-(items.length-1)*22)/items.length;
  items.forEach(([eyebrow,title,detail],i)=>{
    const x=100 + i*(width+22);
    box(x,249,width,264,i<=k?'#243749':C.card,i===k?C.mint:C.stroke,18);
    textFit(eyebrow,x+22,286,19,width-44,C.blue);
    textFit(title,x+22,358,44,width-44,i<=k?C.mint:C.text);
    textFit(detail,x+22,453,23,width-44,C.faint);
  });
}
function encoding(u,p) {
  const {ln,label,node,C}=u,x0=315,w=245;
  const B=[1,0,1];
  let last=0;
  const M=B.flatMap(b=>[1-b,b]), F=B.flatMap(b=>{
    const first=1-last;
    last=b?first:1-first;
    return [first,last];
  });
  for(let i=0;i<=3;i++) ln([[x0+i*w,223],[x0+i*w,533]],C.stroke,2);
  B.forEach((b,i)=>{
    label('Bit '+b,x0+(i+.5)*w,238,25,C.text,'center');
    ln([[x0+(i+.5)*w,260],[x0+(i+.5)*w,533]],C.stroke,1);
  });
  [['Manchester',M,C.blue],['FM0',F,C.mint]].forEach(([name,d,color],j)=>{
    const y=333+j*142;
    label(name,112,y,27,color);
    const t=Math.max(.08,6*p), pts=[];
    for(let i=0;i<d.length&&i<=t;i++){
      const x=x0+i*w/2, b=y+(d[i]?-31:31);
      if(i>0) {
        pts.push([x,y+(d[i-1]?-31:31)]);
        if(d[i]!==d[i-1])node(x,y,7,C.amber);
      }
      pts.push([x,b],[x0+Math.min(t,i+1)*w/2,b]);
    }
    ln(pts,color,4);
  });
  label('Sempadan bit',x0,554,20,C.faint);
  label('● peralihan',1022,554,19,C.amber,'right');
}
function checkDiagram(u,p,answer=false) {
  const {box,label,C,arrow,progress}=u;
  label('Dua laluan logam',338,241,28,C.text,'center');
  box(156,290,382,63,'#4a80ae',C.blue,8);
  box(156,365,382,63,'#447e72',C.mint,8);
  arrow(559,359,692,359,C.amber);
  label('Jarak minimum?',341,497,25,C.amber,'center');
  u.tile(answer?'DRC: GAGAL':'DRC: ?',739,260,348,78,answer,C.coral);
  u.tile(answer?'LVS: boleh lulus':'LVS: ?',739,397,348,78,answer,C.mint);
}
function physical(u,p) {
  const {box,label,ln,arrow,C,progress}=u,k=progress(p,4);
  const steps=['RTL','Netlist','Letak sel','Lalukan wayar'];
  steps.forEach((t,i)=>{
    const x=122+i*262;
    u.tile(t,x,217,222,62,i===k);
    if(i<3)arrow(x+226,247,x+256,247);
  });
  const cell=[[310,337],[694,337],[501,469],[881,469]];
  const nodes=[[407,377],[791,377],[598,509],[978,509]];
  if(k===0) {
    label('q <= full_sum;',640,417,50,C.mint,'center',650,'DejaVu Sans Mono');
  } else {
    for(let i=0;i<cell.length;i++){
      const [x,y]=cell[i];
      const pos=k===1?[238+i*224,370]:[x,y];
      box(pos[0],pos[1],193,79,C.card,i%2?C.blue:C.mint);
      label(['XOR','AND','OR','DFF'][i],pos[0]+97,pos[1]+41,27,C.text,'center');
      if(k===1&&i<3) arrow(pos[0]+195,411,pos[0]+222,411,C.blue);
    }
    if(k===3){
      ln([[407,417],[407,447],[598,447],[598,468]],C.amber,6);
      ln([[791,417],[791,449],[598,449]],C.amber,6);
      ln([[694,510],[880,510]],C.blue,6);
      u.node(598,449,6,C.amber);
      label('Lapisan logam berbeza, sambungan melalui via',640,570,22,C.faint,'center');
    }
  }
}
function clockRegister(u,p) {
  const {box,tile,label,C,progress}=u,k=progress(p,5);
  label('D · jumlah pada input',110,271,25,C.blue);
  label('Q · nilai tersimpan',110,430,25,C.mint);
  const d=k<2?'01000':'01001', q=k===0?'00000':k<4?'01000':'01001';
  for(let i=0;i<5;i++){
    const x=460+i*113;
    tile(d[i],x,228,86,82,d[i]==='1',C.blue);
    u.arrow(x+43,320,x+43,397,k===1||k===4?C.amber:C.stroke);
    tile(q[i],x,399,86,82,q[i]==='1',C.mint);
  }
  label(k===1||k===4?'↑ Tepi menaik · sampel baharu':'Di antara tepi · Q dipegang',640,544,29,C.amber,'center');
}
function traceCounter(u,p,withCode=false) {
  const {tile,label,C,progress}=u, k=progress(p,5);
  ['00','01','10','11','00'].forEach((x,i)=>{
    tile(x,131+i*207,307,166,114,i===k);
    label(i===0?'Reset':'Tepi '+i,214+i*207,471,24,C.faint,'center');
  });
  if(withCode)label('q <= q + 1;',640,246,32,C.blue,'center');
}
function fsm(u,p) {
  const {tile,arrow,label,C}=u, open=p>.36&&p<.78;
  tile('Terkunci',155,330,300,105,!open);
  tile('Terbuka',828,330,300,105,open);
  arrow(467,346,816,346,C.blue);
  arrow(816,417,467,417,C.amber);
  label('Akses lulus',641,310,25,C.blue,'center');
  label('Isyarat tutup',641,457,25,C.amber,'center');
  label('Keadaan berubah di tepi clock',640,537,27,C.faint,'center');
}
function path(u,p) {
  const {tile,chip,label,C,arrow,progress}=u,k=progress(p,4);
  tile('5 + 3',136,324,254,120,k>=0,C.blue);
  arrow(410,386,519,386,C.blue);
  chip(543,298,194,169,k>=1);
  arrow(756,386,866,386,k>=2?C.mint:C.stroke);
  tile(k>=2?'8':'?',891,324,254,120,k>=2);
  label('Input',263,493,24,C.faint,'center');
  label('Litar digital',640,493,24,C.faint,'center');
  label('Output',1018,493,24,C.faint,'center');
}
export const scenes={
  path,
  flow:(u,p)=>flow(u,p,['Spesifikasi','Reka','Uji','Susun atur'],'Alat EDA membantu setiap langkah'),
  bits5:(u,p)=>bits(u,p,'0101',['Berat tempat','4','4','4 + 1','5']),
  bitshex:(u,p)=>bits(u,p,'1010',['Berat tempat','8','8 + 2','10','A dalam heks']),
  nand:(u,p)=>boolean(u,p),
  xor:(u,p)=>boolean(u,p,true),
  half:(u,p)=>half(u,p),
  full:(u,p)=>half(u,p,true),
  add:(u,p)=>adder(u,p),
  overflow:(u,p)=>adder(u,p,true),
  keep:(u,p)=>flow(u,p,['5 + 3','01000','Register'],'Bolehkah Q kekal apabila input berubah?'),
  latch:(u,p)=>wave(u,p,'latch'),
  dff:(u,p)=>wave(u,p,'dff'),
  dffhold:(u,p)=>wave(u,p,'hold'),
  register:clockRegister,
  counter:traceCounter,
  fsm,
  mos:(u,p)=>mos(u,p,false),
  moson:(u,p)=>mos(u,p,true),
  inverter:(u,p)=>transistor(u,p),
  cmosnand:(u,p)=>transistor(u,p,true),
  delay:timing,
  power,
  verilog:(u,p)=>code(u,p,['module demo (input a, b,','             output y1, y2);','  assign y1 = a & b;','  assign y2 = a ^ b;','endmodule'],['A & B  →  Y1','A XOR B  →  Y2']),
  width:(u,p)=>code(u,p,["wire [3:0] a, b;","wire [4:0] sum;","assign sum = {1'b0, a}","+ {1'b0, b};"],['A dan B: 4 bit','Jumlah: 5 bit','15 + 1 = 10000']),
  regcode:(u,p)=>code(u,p,['always @(posedge clk) begin','  if (reset)','    q <= 0;','  else','    q <= full_sum;','end'],['↑ Tepi aktif','Reset: Q = 0','Q baharu ← jumlah']),
  shift:(u,p)=>{
    const k=u.progress(p,3);
    flow(u,p,['Data = '+(k===2?0:1),'R1 = '+(k===1?1:0),'R2 = '+(k===2?1:0)],['Selepas reset','Tepi 1 · R2 menerima nilai lama R1','Tepi 2 · bit 1 tiba di R2'][k]);
  },
  countercode:(u,p)=>traceCounter(u,p,true),
  sim:(u,p)=>flow(u,p,['Reset','Masukkan A, B','↑ Clock','Semak Q'],'16 × 16 = 256 pasangan'),
  edgequiz:(u,p)=>flow(u,p,['A = 5, B = 3','↑ CLK','Q = ?'],'Ramal dahulu sebelum lihat jawapan'),
  pass:(u,p)=>flow(u,p,['Jumlah = 8','Q = 01000','PASS 256'],'Pemeriksaan dijalankan dengan Icarus Verilog'),
  dsch:(u,p)=>flow(u,p,['Skematik','Stimulus','Timing diagram'],'DSCH · aliran latihan'),
  physical,
  checks:(u,p)=>checkDiagram(u,p),
  checkanswer:(u,p)=>checkDiagram(u,p,true),
  alu:(u,p)=>flow(u,p,['Operasi logik','Pilihan MUX','Output ALU'],'Tambah atau pilih fungsi logik'),
  cdma:(u,p)=>flow(u,p,['Pengesan','Correlator','Penjumlah','Paparan'],'Aliran fungsi yang diringkaskan daripada rajah kajian'),
  tg:(u,p)=>flow(u,p,['A XOR B','MUX 2:1',p<.55?'Carry = B':'Carry = Cᵢₙ'],p<.55?'P = 0: A dan B sama':'P = 1: A dan B berbeza'),
  encoding,
  cpu:(u,p)=>flow(u,p,['PC','Memori','Pengawal','Register','ALU'],'Jejak alamat, arahan dan data'),
  cpuout:(u,p)=>flow(u,p,['Fetch','Decode','Execute','Output 8'],'Contoh konsep · satu operasi tambah'),
  bug:(u,p)=>splitFigure(u,p,[['PEPIJAT','0000','4-bit membuang carry'],['UJIAN','16 ≠ 0','A = 15, B = 1'],['PEMBAIKAN','10000','Lebarkan kedua-dua operand']]),
  quiz:(u,p)=>splitFigure(u,p,[['SOALAN SATU','15 + 1 = ?','Tulis jawapan dalam 5 bit'],['SOALAN DUA','Q berubah?','Input berubah di antara tepi']]),
  recap:(u,p)=>splitFigure(u,p,[['BUKTI 1','Spesifikasi','Tulis kontrak input dan output'],['BUKTI 2','RTL dan ujian','Simulasi dan log PASS'],['BUKTI 3','Gelombang','Anotasi nilai dan tepi clock']])
};
