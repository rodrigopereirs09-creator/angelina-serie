// Motor de desenho: personagem Angelina e tracos basicos
const W=1080,H=1920,cv=document.createElement('canvas');cv.width=W;cv.height=H;let c=cv.getContext('2d');
const PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),bk=x=>{x=cl(x)-1;return 1+2.9*x*x*x+1.9*x*x},sin=Math.sin,cos=Math.cos;
const h=(a,b=0)=>{let x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
let B=0,ID=0;const CUR={A:0,R:0,C:0,V:0,W:0,T:0,D:0,M:0};const INK='#231d2b';
const P={g:'#6a7081',gd:'#4d5263',gl:'#868da0',far:'#474b5b',w:'#fbf6ec',ws:'#d9d3dc',ear:'#c08e8c',nose:'#33303d',y:'#d5d64a',y2:'#8fae35'};
function sam(p,cls,st=9){const n=p.length,o=[];const J=ID++;const q=p.map((v,i)=>[v[0]+(h(i+J*13,B)-.5)*3,v[1]+(h(i+J*13+.5,B)-.5)*3,v[2]||0]);const T=i=>{if(q[i][2])return[0,0];const a=q[(i-1+n)%n],b=q[(i+1)%n];if(!cls&&(i==0||i==n-1))return[0,0];return[(b[0]-a[0])/6,(b[1]-a[1])/6]};
for(let i=0;i<(cls?n:n-1);i++){const a=q[i],b=q[(i+1)%n],k=(i+1)%n,t=T(i),u=T(k),c1=[a[0]+t[0],a[1]+t[1]],c2=[b[0]-u[0],b[1]-u[1]],L=Math.hypot(b[0]-a[0],b[1]-a[1]),m=Math.max(2,Math.ceil(L/st));for(let j=0;j<m;j++){const s=j/m,r=1-s;o.push([0,1].map(d=>r*r*r*a[d]+3*r*r*s*c1[d]+3*r*s*s*c2[d]+s*s*s*b[d]))}}
if(!cls)o.push([q[n-1][0],q[n-1][1]]);return o}
function tr(o){c.beginPath();o.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));}
function ink(o,cls,w=9,col=INK,tap=0){const n=o.length,A=[],C=[],J=ID++;for(let i=0;i<n;i++){const a=o[cls?(i-1+n)%n:Math.max(0,i-1)],b=o[cls?(i+1)%n:Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;const s=i/(n-1||1);let k=w*.5*(.78+.42*sin(i*.13+J*2.1)+.12*(h(i>>2,J)-.5));if(tap)k*=tap==2?Math.pow(1-s,.8):Math.pow(sin(PI*cl(s*.96+.02)),.55);const x=-dy/l*k,y=dx/l*k;A.push([o[i][0]+x,o[i][1]+y]);C.push([o[i][0]-x,o[i][1]-y])}
c.fillStyle=col;if(cls){c.beginPath();A.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();C.reverse().forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();c.fill('evenodd')}else{tr(A.concat(C.reverse()));c.closePath();c.fill()}}
function shape(p,f,w=9,inn,col=INK){const o=sam(p,1);tr(o);c.closePath();c.fillStyle=f;c.fill();if(inn){c.save();tr(o);c.closePath();c.clip();inn();c.restore()}if(w)ink(o,1,w,col);return o}
const line=(p,w=7,col=INK,tap=1)=>ink(sam(p,0),0,w,col,tap),blob=(p,f)=>shape(p,f,0);
const ell=(x,y,a,b,n=10,r=0)=>Array.from({length:n},(_,i)=>{const q=i/n*2*PI,X=cos(q)*a,Y=sin(q)*b;return[x+X*cos(r)-Y*sin(r),y+X*sin(r)+Y*cos(r)]});
const el=(x,y,a,b,f,w=0,inn,r=0)=>shape(ell(x,y,a,b,10,r),f,w,inn);
function fluff(p,step,amp,lean=.5,ran=()=>1){const s=B;B=0;const o=sam(p,1,6);B=s;const r=[];let ac=0,k=0;const n=o.length;for(let i=0;i<n;i++){const a=o[i],b=o[(i+1)%n],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(ac<=0){const nx=(b[1]-a[1])/l,ny=-(b[0]-a[0])/l,tx=(b[0]-a[0])/l,ty=(b[1]-a[1])/l,g=ran(a[0],a[1]),S=step*(.7+.7*h(k,7)),A=amp*g*(.6+.8*h(k,3));r.push([a[0],a[1]]);if(g>.05)r.push([a[0]+nx*A+tx*S*lean,a[1]+ny*A+ty*S*lean,1]);ac=S*(g>.05?1:1.3);k++}ac-=l}return r}
function tube(p,w0,w1,f,w=9,inn){const q=sam(p,0,14),m=q.length,A=[],C=[];for(let i=0;i<m;i+=2){const a=q[Math.max(0,i-1)],b=q[Math.min(m-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,k=mix(w0,w1,i/(m-1))/2;A.push([q[i][0]-dy/l*k,q[i][1]+dx/l*k]);C.push([q[i][0]+dy/l*k,q[i][1]-dx/l*k])}return shape(A.concat(C.reverse()),f,w,inn)}
const at=(x,y,s,r,fn,sx=s,sy=s)=>{c.save();c.translate(x,y);c.rotate(r||0);c.scale(sx,sy);fn();c.restore()};
const txt=(s,x,y,z,col=INK,o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(o.s??1,o.s??1);c.font=`${o.w||900} ${z}px Hand`;c.textAlign=o.a||'center';c.textBaseline='middle';c.lineJoin='round';if(o.st){c.lineWidth=o.sw||24;c.strokeStyle=o.st;c.strokeText(s,0,0)}c.fillStyle=col;c.fillText(s,0,0);c.restore()};
function eye(x,y,o,sd){const R=62,Q=66,l=o.lid||0,hp=o.happy||0;if(l>.93||hp>.5){if(hp>.5)line([[x-54,y+14],[x-30,y-20],[x,y-30],[x+30,y-20],[x+54,y+14]],14);else line([[x-56,y+2],[x-28,y+26],[x,y+32],[x+28,y+26],[x+56,y+2]],14);return}
shape(ell(x,y,R+7,Q+7),'#2c2735',0);const top=y-Q+2*Q*l;c.save();c.beginPath();c.rect(x-120,top,240,260);c.clip();
shape(ell(x,y,R,Q),P.y,0,()=>{el(x,y+34,R,Q*.72,'#e9ea7c');c.globalAlpha=.55;el(x,y-60,R*1.25,46,P.y2);c.globalAlpha=1;const p=o.pup??.5,gx=(o.gx||0)*24-sd*(o.cross||0)*26,gy=(o.gy||0)*20;el(x+gx,y+gy,R*mix(.16,.86,p),Q*mix(.72,.88,p),'#1b1722');
c.fillStyle='#fff';c.beginPath();c.ellipse(x+gx*.5+20,y+gy*.4-26,16,19,.3,0,7);c.fill();c.beginPath();c.arc(x+gx*.5-20,y+gy*.4+24,8,0,7);c.fill();if(o.spark){c.beginPath();c.arc(x-4,y-34,8,0,7);c.fill();c.beginPath();c.ellipse(x-22,y+4,10,14,0,0,7);c.fill()}});c.restore();
if(l>.03){c.save();tr(sam(ell(x,y,R+7,Q+7),1));c.closePath();c.clip();c.beginPath();c.rect(x-120,y-140,240,top-y+140);c.clip();c.fillStyle=P.gd;c.fillRect(x-120,y-140,240,280);c.restore()}
const ly=top,half=(R+6)*Math.sqrt(Math.max(.05,1-Math.pow((ly-y)/(Q+6),2)));
if(l>.12)line([[x-Math.max(half,30)-4,ly+4],[x,ly-6],[x+Math.max(half,30)+4,ly+4]],15);else line([[x-R-8,y-8],[x-R*.72,y-Q*.72-4],[x,y-Q-7],[x+R*.72,y-Q*.72-4],[x+R+8,y-8]],17);
line([[x+sd*(R-2),y-30],[x+sd*(R+26),y-46]],11,INK,2)}
function head(o={}){const T=(o.turn||0),fx=T*46,e=o.ear||0;
 for(const s of[-1,1]){const k=1-s*T*.12,ea=(s<0?e:-e*.3);at(s*146*k,-112,.9,s*.05+ea*s*.25,()=>{shape([[-78*s,10],[-50*s,-120],[28*s,-262,1],[92*s,-150],[104*s,40]],P.g,10,()=>{blob([[-30*s,20],[-14*s,-96],[34*s,-206,1],[72*s,-110],[76*s,50]],P.ear);blob([[-90*s,20],[-60*s,-130],[-20*s,-190],[-22*s,-60],[-34*s,40]],P.gd)});for(let i=0;i<4;i++)line([[(66-i*20)*s,34],[(44-i*17)*s,-30-i*8],[(-6-i*7)*s,-88-i*15]],9,P.w,2)})}
 const base=[[0,-196],[-100,-190],[-190,-128],[-232,-20],[-236,80],[-190,160],[-100,206],[0,218],[100,206],[190,160],[236,80],[232,-20],[190,-128],[100,-190]].reverse();
 shape(fluff(base,34,40,.55,(x,y)=>y>18&&Math.abs(x)>90?1:(y<-170&&Math.abs(x)<70?.55:0)),P.g,11,()=>{blob([[-300,40],[-190,70],[-120,170],[0,196],[120,170],[190,70],[300,40],[300,320],[-300,320]],P.gd);blob([[-130+fx*.4,-260],[-60+fx*.6,-90],[fx,-30],[60+fx*.6,-90],[130+fx*.4,-260]],P.gl);c.globalAlpha=.5;blob([[-96+fx,60],[-60+fx,20],[fx,10],[60+fx,20],[96+fx,60],[80+fx,140],[fx,160],[-80+fx,140]],P.gl);c.globalAlpha=1});
 for(const x of[-46,0,46])line([[x*1.1+fx*.5,-186],[x*.8+fx*.7,-126-(x?0:14)]],11,P.gd,2);
 if(o.blush){c.globalAlpha=.5;el(-158+fx*.7,74,36,20,'#e58a93');el(158+fx*.7,74,36,20,'#e58a93');c.globalAlpha=1}
 eye(-94*(1+T*.08)+fx,-14,o,-1);eye(94*(1-T*.08)+fx,-14,o,1);
 const m=fx*1.25;shape([[m-34,62,1],[m,54],[m+34,62,1],[m+16,88],[m,96],[m-16,88]],P.nose,5);c.fillStyle='#8d8798';c.beginPath();c.ellipse(m-9,67,9,4,0,0,7);c.fill();
 const mo=o.mouth||(CUR.A>.10&&!o.mute?'tk':'w');
 if(mo=='tk'){const q=cl(CUR.A*1.5,.15,1);line([[m,94],[m,108]],8);shape([[m-34,112],[m,106],[m+34,112],[m+24,120+q*34],[m,126+q*44],[m-24,120+q*34]],'#5b2434',8,()=>el(m,132+q*36,22,18,'#e8808e'))}
 if(mo=='yawn')shape([[m-70,96],[m,84],[m+70,96],[m+58,180],[m,214],[m-58,180]],'#5b2434',10,()=>{el(m,196,44,40,'#e8808e');for(const s of[-1,1])shape([[m+s*46,92,1],[m+s*24,92,1],[m+s*34,130,1]],'#fff',4)});
 if(mo=='w'){line([[m,94],[m,112],[m-24,132],[m-58,118]],9);line([[m,112],[m+24,132],[m+58,118]],9)}
 else if(mo=='o'){line([[m,94],[m,106]],8);el(m,128,20,24,'#5b2434',8)}
 else if(mo=='smile'){line([[m,94],[m,112],[m-32,136],[m-80,112]],9);line([[m,112],[m+32,136],[m+80,112]],9)}
 else if(mo=='lick'){line([[m,94],[m,112],[m-30,132],[m-66,116]],9);line([[m,112],[m+30,132],[m+66,116]],9);const k=o.lk||0;shape([[m-22+k*46,122],[m-16+k*60,162-Math.abs(k)*16],[m+4+k*66,172-Math.abs(k)*30],[m+22+k*56,156-Math.abs(k)*20],[m+22+k*40,122]],'#e8808e',7)}
 const wd=o.wd||0;for(const s of[-1,1])for(let i=0;i<4;i++){const y0=92+i*13,L=250+30*h(i,s);line([[m+s*(70+i*2),y0],[m+s*170,y0-26+i*22+wd*s*8],[m+s*(70+L),y0-6+i*46+wd*s*18]],8,P.w,2)}
 for(const s of[-1,1])for(let i=0;i<2;i++)line([[s*(88+i*30)+fx,-98],[s*(112+i*46)+fx,-170-i*4],[s*(170+i*66),-236+i*30]],6,P.w,2)}
function toes(x,y,s=1){at(x,y,s,0,()=>{shape([[-52,18],[-56,-18],[-34,-46],[0,-52],[36,-46],[58,-18],[54,18],[0,26]],P.w,9,()=>blob([[-70,4],[0,14],[70,4],[70,50],[-70,50]],P.ws));line([[-17,20],[-18,-8]],8,INK,2);line([[17,20],[18,-8]],8,INK,2)})}
function collar(x,y,w,r=0){at(x,y,1,r,()=>{shape([[-w,-20],[0,26],[w,-20],[w-4,18],[0,66],[-w+4,18]],'#c22f3d',8);for(let i=-2;i<3;i++){c.fillStyle='#fff';c.beginPath();c.arc(i*w*.36,38-Math.abs(i)*13,6,0,7);c.fill()}el(0,72,20,20,'#f6c445',6)})}
// sentada de frente (0,0 = chao)
function sit(o={}){const f=o.fat||0,br=(o.br||0),tw=o.tail||0;
 tailf([[150,-60],[290,-50],[370,-130],[352,-260+tw*20],[400+tw*46,-360]],38,44);
 const b=[[0,-520],[-120,-500],[-172-f*20,-380],[-205-f*90-br*4,-210],[-226-f*100,-80],[-190-f*60,8],[0,16],[190+f*60,8],[226+f*100,-80],[205+f*90+br*4,-210],[172+f*20,-380],[120,-500]].reverse();
 shape(fluff(b,46,24,.6,(x,y)=>y<-60&&y>-420?1:0),P.g,11,()=>{blob([[-400,-120],[-210,-90],[-90,-40],[90,-40],[210,-90],[400,-120],[400,80],[-400,80]],P.gd);if(f)blob(ell(0,-160,150+f*40,140+f*20),P.gl)});
 shape([[-130,-440],[-150,-380,1],[-104,-366,1],[-116,-310,1],[-66,-316,1],[-60,-250,1],[-20,-290,1],[4,-206-f*30,1],[26,-290,1],[66,-250,1],[70,-318,1],[118,-312,1],[106,-368,1],[150,-384,1],[130,-440],[0,-470]],P.w,8,()=>blob([[-200,-470],[200,-470],[150,-400],[0,-360],[-150,-400]],P.ws));
 if(o.belly)el(0,-120,120+f*50,92+f*24,'#e6bfc0',0);if(!o.nocol)collar(0,-452,150+f*8);
 for(const s of[-1,1]){const sp=f*26;line([[s*(118+sp),-190],[s*(112+sp),-90],[s*(120+sp),-24]],9);line([[s*(18+sp*.8),-150],[s*(16+sp*.8),-40]],8);toes(s*(68+sp),2,1)}
 at(0,-600+br*3,1,o.tilt||0,()=>head(o))}
// andando, virada para a esquerda
function walk(ph,o={}){const bob=sin(ph*2)*8;const leg=(hx,p,far)=>{const st=o.still?0:1;const x=hx+cos(p)*70*st,y=-Math.max(0,sin(p))*52*st;tube([[hx+(hx>0?14:0),-250+bob],[hx+(hx>0?52:-10)+(x-hx)*.3,-140],[x+6,y-36]],hx>0?130:100,66,far?P.far:P.g,10);toes(x-6,y,.86)};
 tailf([[250,-330+bob],[350,-430],[352,-570],[410+sin(ph)*36,-690]],30,48);
 leg(-150,ph+PI,1);leg(190,ph+PI*1.5,1);
 const b=[[-230,-420+bob],[-120,-470+bob],[60,-452+bob*.6],[230,-452+bob],[320,-350+bob],[310,-220+bob],[220,-160],[40,-138],[-130,-150],[-240,-230],[-270,-330]];
 shape(fluff(b,48,26,.7),P.g,11,()=>{blob([[-400,-250],[-100,-226],[120,-206],[400,-250],[400,-60],[-400,-60]],P.gd);c.globalAlpha=.7;blob([[-200,-500],[60,-480],[280,-470],[250,-420],[60,-410],[-160,-420]],P.gl);c.globalAlpha=1});
 for(let i=0;i<4;i++)line([[-40+i*70,-330+(i%2)*46+bob],[-14+i*70,-300+(i%2)*46+bob]],8,P.gd,2);
 leg(-168,ph,0);leg(178,ph+PI*.5,0);blob(ell(-160,-262+bob,86,62),P.g);blob(ell(200,-262+bob,96,62),P.g);
 shape([[-330,-330+bob],[-300,-262+bob,1],[-272,-292+bob,1],[-240,-222+bob,1],[-216,-286+bob,1],[-176,-250+bob,1],[-160,-340+bob]],P.w,8);
 if(!o.nocol)collar(-250,-352+bob,112,.06);
 at(-250,-500+bob*1.3,.86,(o.tilt||0)+sin(ph*2+.6)*.02,()=>head(o))}
const cam=(x,y,z,r=0)=>{c.translate(W/2,H/2);c.scale(z,z);c.rotate(r);c.translate(-x,-y)};
const blink=(t,a)=>a.reduce((m,q)=>Math.max(m,cl(1.35-Math.abs(t-q)/.09)),0);
// deitada, dormindo
function loaf(e,o={}){const br=sin(e*2.1),y=-br*9;const b=[[210,1180+y*.5],[330,1010+y],[560,970+y],[800,1010+y],[980,1130+y],[1030,1270],[960,1370],[620,1400],[280,1390],[180,1310]];
 tailf([[960,1310],[1010,1420],[950,1540],[830+sin(e*1.6)*60,1610]],34,42);
 shape(fluff(b,50,28,.7),P.g,12,()=>{blob([[100,1260],[500,1290],[800,1250],[1100,1200],[1100,1500],[100,1500]],P.gd);c.globalAlpha=.7;blob([[420,940+y],[620,930+y],[860,1000+y],[780,1050+y],[560,1010+y]],P.gl);c.globalAlpha=1});for(let i=0;i<6;i++)line([[560+i*62,1120+(i%2)*60+y],[592+i*62,1152+(i%2)*60+y]],9,P.gd,2);
 tube([[330,1330],[240,1400],[190,1440]],120,96,P.g,11);toes(176,1462,1.1);tube([[470,1350],[450,1420],[440,1450]],120,96,P.g,11);toes(436,1474,1.1);
 at(330,1170+y*.7,1,-.10+br*.01,()=>head({lid:1,mouth:CUR.A>.1?undefined:'smile',blush:1,...o}))}
// copo e cozinha
function glass(x,y,s=1){at(x,y,s,0,()=>{el(6,6,112,34,'rgba(60,40,40,.22)');shape([[-122,-350,1],[122,-350,1],[92,-6],[0,16],[-92,-6]],'rgba(255,255,255,.55)',0);shape([[-115,-290,1],[115,-290,1],[88,-14],[0,6],[-88,-14]],'#b77fc4',0,()=>blob([[30,-400],[160,-400],[160,60],[20,60]],'#a068b2'));el(0,-290,115,30,'#d3a3dc',6);line([[-122,-350],[-92,-6],[-60,10],[0,16],[60,10],[92,-6],[122,-350]],11,INK,0);ink(sam(ell(0,-350,122,32),1),1,9);line([[-84,-280],[-66,-70]],13,'#fff')})}
function wall(){c.fillStyle='#f6d9a8';c.fillRect(-300,-300,1700,2600);c.fillStyle='#f1cd94';for(let i=0;i<9;i++)c.fillRect(-300+i*200,-300,86,1600);c.globalAlpha=.35;c.fillStyle='#fff4cf';c.beginPath();c.moveTo(-300,200);c.lineTo(700,1250);c.lineTo(250,1250);c.lineTo(-300,700);c.fill();c.globalAlpha=1}
