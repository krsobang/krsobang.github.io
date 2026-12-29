/* 블로그용 추가 기구 — 소방기구 라이브러리(fire_lib.js) 안에 끼워 넣어 같은 도구(Kit)·재질로 만든다.
   라이브러리 원본은 공개 저장소에 올리지 않는다(.gitignore). 단위 mm, Y 위, +Z 앞. 모두 대표 형상(치수는 예시). */
function anchorL(k,x,z,s,y0){/* ㄱ자 앵커 브래킷 + 앵커볼트: s=바깥 방향(±1) */y0=y0||0;
 k.box('dark',[x-55,y0,Math.min(z,z+s*110)],[x+55,y0+10,Math.max(z,z+s*110)]);k.box('dark',[x-55,y0,Math.min(z,z+s*10)],[x+55,y0+110,Math.max(z,z+s*10)]);
 [-1,1].forEach(q=>k.plate('dark',[[0,0],[85,0],[0,85]],8,[x+q*47+(q>0?0:-8)+4,y0+10,z+s*10],'x').rotation.set(0,s>0?-Math.PI/2:Math.PI/2,0));
 const c=z+s*68;k.cyl('sts',21,[x,y0+10,c],[x,y0+14,c]);k.hex('sts',30,[x,y0+14,c],[x,y0+30,c]);k.thread('steel',10,[x,y0+30,c],[x,y0+62,c],3);
 k.hex('sts',22,[x-30,y0+75,z+s*10],[x-30,y0+75,z+s*20]);k.hex('sts',22,[x+30,y0+75,z+s*10],[x+30,y0+75,z+s*20]);}
B.g01=k=>{/* 비상발전기(디젤) 대표 형상 L2330 — 엔진은 라이브러리 엔진펌프의 엔진 */
 const W=900,H=150,y=440,E0=0,E1=1480;channelBase(k,-40,2330,H,W,[],'dark');
 [[-1],[1]].forEach(([s])=>[150,1230,2200].forEach(x=>anchorL(k,x,s*W/2,s,0)));
 engine(k,E0,E1,y,'green');k.box('dark',[E0+10,H,-260],[E0+180,y-188,260]);
 [-1,1].forEach(q=>[.27,.74].forEach(f=>{const x=E1*f;k.box('dark',[x-45,H,q*165-45],[x+45,H+14,q*165+45]);k.cyl('rubber',32,[x,H+14,q*165],[x,H+58,q*165]);k.box('dark',[x-35,H+58,q*165-40],[x+35,H+70,q*165+40]);k.box('dark',[x-12,H+70,q*165-30],[x+12,y-100,q*165+8*q]);}));
 /* 발전기(교류) */const a=E1-60,r=265;k.S=48;k.lathe('dark',[[200,0],[250,18],[262,60],[262,110],[0,110]],[a,y,0],'x');
 k.lathe('blue',[[0,0],[r,0],[r,12],[r-8,20],[r-8,600],[r,608],[r,630],[r-30,668],[150,690],[0,690]],[a+110,y,0],'x');
 for(let i=0;i<34;i++){const t=i/34*Math.PI*2;if(Math.sin(t)>.86||Math.sin(t)<-.9)continue;const b=k.box('blue',[0,0,0],[520,18,7]);b.position.set(a+420,y+Math.sin(t)*(r-2),Math.cos(t)*(r-2));b.rotation.x=-t+Math.PI/2;}
 for(let i=0;i<5;i++)k.tor('dark',60+i*26,3,[a+110+688-i*3,y,0],'x');k.cyl('dark',48,[a+110+685,y,0],[a+110+702,y,0]);
 [-1,1].forEach(q=>{k.box('blue',[a+200,H+60,q*190-45],[a+690,H+78,q*190+45]);k.box('blue',[a+215,H+78,q*190-9],[a+675,y-120,q*190+9]);[240,650].forEach(x=>{k.cyl('rubber',32,[a+x,H,q*190],[a+x,H+60,q*190]);k.hex('sts',28,[a+x,H+78,q*190],[a+x,H+94,q*190]);});});
 /* 단자함 + 제어반 */k.box('lgrey',[a+190,y+r-22,-210],[a+700,y+r+150,210],8);for(let i=0;i<7;i++)k.box('dark',[a+230,y+r+20+i*14,209],[a+420,y+r+26+i*14,211.5]);
 [[a+250],[a+640]].forEach(([x])=>k.box('dark',[x-20,y+r+150,-60],[x+20,y+r+200,60]));k.box('ivory',[a+170,y+r+200,-130],[a+720,y+r+640,130],10);const z=130;
 k.label(490,380,[a+445,y+r+420,z],'z',(x,w,h)=>{x.fillStyle='#e9e6dc';x.fillRect(0,0,w,h);x.fillStyle='#1c3f72';x.fillRect(0,0,w,h*.15);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font=`bold ${h*.1}px "Noto Sans CJK KR",sans-serif`;x.fillText('비상발전기 제어반',w/2,h*.08);
  for(let i=0;i<3;i++){const X=w*(.18+i*.2),Y=h*.36,R=w*.085;x.fillStyle='#fff';x.strokeStyle='#222';x.lineWidth=5;x.beginPath();x.arc(X,Y,R,0,7);x.fill();x.stroke();x.lineWidth=2;for(let j=0;j<=10;j++){const t=Math.PI*(.8+j*.14);x.beginPath();x.moveTo(X+Math.cos(t)*R*.85,Y+Math.sin(t)*R*.85);x.lineTo(X+Math.cos(t)*R*.65,Y+Math.sin(t)*R*.65);x.stroke();}x.strokeStyle='#c00';x.lineWidth=4;x.beginPath();x.moveTo(X,Y);x.lineTo(X+R*.45,Y-R*.5);x.stroke();x.fillStyle='#222';x.font=`bold ${R*.42}px sans-serif`;x.fillText('VAH'[i]==='H'?'Hz':'VAH'[i],X,Y+R*.5);}
  x.fillStyle='#0d1b12';x.fillRect(w*.7,h*.24,w*.24,h*.24);x.fillStyle='#4dff7c';x.font=`bold ${h*.08}px sans-serif`;x.fillText('AUTO',w*.82,h*.36);
  ['#24b34a','#f2a100','#d22','#d22','#26c'].forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.arc(w*(.14+i*.11),h*.68,h*.045,0,7);x.fill();x.strokeStyle='#555';x.lineWidth=3;x.stroke();});x.fillStyle='#222';x.font=`bold ${h*.055}px "Noto Sans CJK KR",sans-serif`;['운전','충전','정지','고장','전원'].forEach((s,i)=>x.fillText(s,w*(.14+i*.11),h*.8));
  x.fillStyle='#b01010';x.beginPath();x.arc(w*.83,h*.7,h*.095,0,7);x.fill();x.fillStyle='#f2c417';x.beginPath();x.arc(w*.83,h*.7,h*.06,0,7);x.fill();x.fillStyle='#222';x.fillText('비상정지',w*.83,h*.88);});
 k.cyl('red',17,[a+445+490*.33,y+r+420-380*.2,z],[a+445+490*.33,y+r+420-380*.2,z+32]);
 k.tube('black',14,[[a+560,y+r+205,-90],[a+560,y+r+170,-90],[a+560,y+r+140,-90]],10);
 /* 기동용 축전지 */[0,1].forEach(i=>{const x=560+i*330;k.box('galv',[x-12,H,300],[x+292,H+12,440]);k.box('black',[x,H+12,305],[x+280,H+205,435],6);k.box('dark',[x-2,H+190,303],[x+282,H+206,437],3);k.cyl('ledr',11,[x+40,H+206,370],[x+40,H+226,370]);k.cyl('steel',11,[x+240,H+206,370],[x+240,H+226,370]);k.text(150,60,[x+140,H+110,435],'z','기동용 축전지',{bg:'#f2f2ee',fg:'#1c3f72'});});
 k.tube('red',8,[[600,H+222,370],[600,H+270,330],[560,y-60,190]],40,8);k.tube('black',8,[[1130,H+222,370],[1130,H+280,330],[1180,y-70,190]],40,8);
 k.text(240,56,[1720,H/2+2,W/2+1],'z','비상발전기',{bg:'#2d343b',fg:'#f2c417'});k.clear([-600,0,-1050],[2930,2000,1050],'점검공간(가정)');};
/* 배기관(발전기 배기구 X=1480*.84, y=770, z=-165 에서 벽 z=-zw 까지) + 소음기 */
B.g02=k=>{const x=1480*.84,y=770,z=-165,zw=-1380,yt=1900;k.flange('steel',[130,100,4,14,12],[x,y+12,z],'y',70);k.flange('steel',[130,100,4,14,12],[x,y+12,z],'-y',70);k.bolts('sts',100,4,16,[x,y+24,z],'y',9);
 k.S=32;const p=[];for(let i=0;i<=44;i++)p.push([i%2?50:41,i*5]);k.lathe('sts',p,[x,y+24,z],'y');k.flange('steel',[130,100,4,14,12],[x,y+256,z],'y',70);
 k.cyl('alu',62,[x,y+256,z],[x,yt-130,z]);for(let q=y+400;q<yt-150;q+=250)k.tor('sts',62,3,[x,q,z],'y');
 k.tube('alu',62,[[x,yt-132,z],[x,yt,z],[x,yt,z-180]],120,24);k.lathe('alu',[[62,0],[150,40],[158,60],[158,560],[150,580],[62,620]],[x,yt,z-178],'-z',40);k.tor('sts',158,4,[x,yt,z-290],'z');k.tor('sts',158,4,[x,yt,z-680],'z');
 k.cyl('alu',62,[x,yt,z-796],[x,yt,zw]);k.plate('galv',[[-140,-140],[140,-140],[140,140],[-140,140]],8,[x,yt,zw],'z',[[0,0,64]]);[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(q=>k.hex('sts',18,[x+q[0]*115,yt+q[1]*115,zw+8],[x+q[0]*115,yt+q[1]*115,zw+18]));
 [z-290,z-680].forEach(q=>{[-1,1].forEach(s=>k.cyl('steel',6,[x+s*172,yt,q],[x+s*172,2740,q]));k.box('galv',[x-200,yt-175,q-18],[x+200,yt-163,q+18]);[-1,1].forEach(s=>k.cyl('steel',6,[x+s*172,yt-175,q],[x+s*172,yt,q]));});};
function cab(k,x0,W,H,D,open,title){const B0=100,t=24;k.box('dark',[x0,0,0],[x0+W,B0,D-6]);k.box('lgrey',[x0,B0,0],[x0+t,H,D],3);k.box('lgrey',[x0+W-t,B0,0],[x0+W,H,D],3);k.box('lgrey',[x0,B0,0],[x0+W,H,10]);k.box('lgrey',[x0,H-60,0],[x0+W,H,D],3);k.box('lgrey',[x0,B0,0],[x0+W,B0+30,D]);
 k.text(W*.62,40,[x0+W/2,H-30,D],'z',title,{bg:'#1c3f72',fg:'#fff'});
 const door=q=>{q.box('lgrey',[0,0,0],[W-12,H-B0-100,22],4);q.box('dark',[W-70,(H-B0)/2-70,22],[W-46,(H-B0)/2+50,34],4);q.cyl('sts',9,[W-58,(H-B0)/2-95,21],[W-58,(H-B0)/2-95,27]);for(let i=0;i<10;i++){q.box('dark',[W*.28,70+i*13,21],[W*.72,76+i*13,23.2]);}q.box('yellow',[W*.1,H-B0-330,21.5],[W*.1+110,H-B0-220,23],3);q.text(96,70,[W*.1+55,H-B0-275,23],'z','⚡\n감전주의',{bg:'#f2c417',fg:'#111'});};
 if(open){k.sub(door,[x0+6,B0+34,D],[0,-1.92,0]);const n=4,gp=(H-B0-170)/n;for(let i=0;i<n;i++){const y=B0+40+i*gp;k.box('galv',[x0+t,y,14],[x0+W-t,y+10,D-30]);k.box('galv',[x0+t,y,D-38],[x0+W-t,y+34,D-30]);
   const m=4,bw=(W-2*t-20)/m;for(let j=0;j<m;j++){const X=x0+t+12+j*bw;k.box('black',[X,y+12,120],[X+bw-10,y+205,D-60],5);k.box('dark',[X-1,y+190,118],[X+bw-9,y+214,D-58],3);k.box('sky',[X+12,y+70,D-60],[X+bw-22,y+140,D-58.6]);
    k.cyl('ledr',10,[X+28,y+214,D-110],[X+28,y+232,D-110]);k.cyl('iron',10,[X+bw-38,y+214,D-110],[X+bw-38,y+232,D-110]);if(j<m-1)k.box('copper',[X+bw-46,y+230,D-120],[X+bw+36,y+236,D-100]);}
   [-1,1].forEach(s=>k.box('galv',[s<0?x0+t:x0+W-t-26,y+10,D-36],[s<0?x0+t+26:x0+W-t,y+gp-6,D-28]));}}
 else{k.sub(door,[x0+6,B0+34,D]);k.label(W*.6,200,[x0+W/2,H-480,D+23],'z',(x,w,h)=>{x.fillStyle='#20262c';x.fillRect(0,0,w,h);x.fillStyle='#dfe7ef';x.fillRect(w*.06,h*.12,w*.4,h*.5);x.fillStyle='#1c3f72';x.font=`bold ${h*.17}px sans-serif`;x.fillText('DC V',w*.12,h*.45);['#27e05a','#f2a100','#d22'].forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.arc(w*(.58+i*.14),h*.38,h*.09,0,7);x.fill();});});}
 }
B.g03=k=>{cab(k,0,760,2000,620,true,'축 전 지 반');[-1,1].forEach(s=>[130,500].forEach(z=>cabA(k,s<0?0:760,z,s)));};
B.g04=k=>{cab(k,0,760,2000,620,true,'축 전 지 반');cab(k,766,700,2000,620,false,'충 전 기 반');[-1,1].forEach(s=>[130,500].forEach(z=>cabA(k,s<0?0:1466,z,s)));};
function cabA(k,x,z,s){const g=new Kit();anchorL(g,0,0,1,0);g.g.rotation.y=s*Math.PI/2;g.g.position.set(x,0,z);k.g.add(g.g);}
/* 전기저장시설·UPS(2026-12-30): 배터리 랙(문 열림) · UPS 본체(문 닫힘) — 대표 형상 */
B.g05=k=>{cab(k,0,760,2000,620,true,'배 터 리 랙');[-1,1].forEach(s=>[130,500].forEach(z=>cabA(k,s<0?0:760,z,s)));};
B.g06=k=>{cab(k,0,900,2000,700,false,'U P S');[-1,1].forEach(s=>[130,560].forEach(z=>cabA(k,s<0?0:900,z,s)));};
[['g01','비상발전기'],['g02','발전기 배기관'],['g03','축전지반'],['g04','축전지반·충전기반'],['g05','배터리 랙'],['g06','UPS 본체']].forEach(([id,n])=>{BY[id]={id,n,md:'대표 형상',sizes:{std:{}},src:[0,''],g:'C',spec:[],est:'대표 형상'};});
Object.assign(SPEC,{genset:{id:'g01',a:'port'},genEx:{id:'g02',a:'port'},batt:{id:'g03',a:'port'},battCh:{id:'g04',a:'port'},bRack:{id:'g05',a:'port'},upsCab:{id:'g06',a:'port'}});
