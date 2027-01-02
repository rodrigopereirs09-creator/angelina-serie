// TED: yorkshire de 3 anos, visita que vive pirraçando a Angelina. Mesmo traco da Angelina, menor que ela.
// Poses: tsit (sentado) | tbow (convite pra brincar, traseiro pra cima) | trun (correndo, virado para a esquerda) | thead (cabeca) | tloaf (dormindo)
// Opcoes: pup 0..1, gx, gy, lid, happy, tilt, tongue:1, mouth:'smile'|'o'|'flat', wag (velocidade do rabo), ball:1
const TP={f:'#d69a5b',fl:'#edc48c',fd:'#b3743d',b:'#5c6172',bd:'#434857',bl:'#7c8294',in:'#8c4a35'};
function teye(x,y,o,sd){const l=o.lid||0;if(o.happy){line([[x-32,y+10],[x-16,y-12],[x,y-18],[x+16,y-12],[x+32,y+10]],12);return}if(l>.9){line([[x-32,y],[x,y+17],[x+32,y]],12);return}
 el(x,y,40,43,'#1d1620',0);const gx=(o.gx||0)*9,gy=(o.gy||0)*8;el(x+gx,y+6+gy,29,31,'#4c2c1d',0);el(x+gx,y+3+gy,19,22,'#17101a',0);c.fillStyle='#fff';c.beginPath();c.ellipse(x+gx*1.3+12,y+gy-15,12,14,.3,0,7);c.fill();c.beginPath();c.arc(x+gx*1.3-12,y+gy+15,6,0,7);c.fill();
 if(l>.05){c.save();c.beginPath();c.rect(x-60,y-60,120,18+l*90);c.clip();el(x,y,45,48,TP.fl,0);c.restore();line([[x-42,y-42+l*90],[x+42,y-42+l*90]],10)}}
function thead(o={}){const e=o.ear||0;
 for(const s of[-1,1])at(s*112,-92,1,s*(.16+e*.35),()=>{shape(fluff([[-58,30],[-54,-90],[-10,-196],[46,-110],[62,30]].reverse(),36,20,.2,(x,y)=>y<-20?1:0),TP.fd,10,()=>blob([[-30,40],[-26,-70],[-2,-146],[26,-80],[34,40]],TP.in));for(let i=0;i<3;i++)line([[-24+i*22,26],[-18+i*18,-50]],9,TP.fl,2)});
 shape(fluff([[0,-158],[-96,-146],[-164,-82],[-186,10],[-176,100],[-120,176],[0,214],[120,176],[176,100],[186,10],[164,-82],[96,-146]].reverse(),40,36,.35,(x,y)=>y>150?1.2:1),TP.f,11,()=>{blob([[-100,-200],[-70,-60],[0,-10],[70,-60],[100,-200]],TP.fl);blob([[-150,60],[-80,20],[0,0],[80,20],[150,60],[150,260],[-150,260]],TP.fl);for(const s of[-1,1])for(let i=0;i<3;i++)line([[s*(150-i*14),-30+i*50],[s*(176-i*8),30+i*52]],9,TP.fd,2)});
 teye(-70,-18,o,-1);teye(70,-18,o,1);
 for(const s of[-1,1])line([[s*36,-86+(o.brow||0)*-10],[s*78,-94-(o.brow||0)*16],[s*112,-76]],11,TP.fd,2);
 for(const x of[-44,-15,15,44])line([[x*.5,-96],[x*1.3,-150],[x*2.3,-196+Math.abs(x)*.5]],10,x%2?TP.fd:TP.fl,2);
 for(const s of[-1,1]){shape(fluff([[s*4,60],[s*50,50],[s*92,84],[s*84,132],[s*30,128]].reverse(),30,12,.3,()=>s>0?1:0),TP.fl,0);line([[s*30,112],[s*70,128],[s*104,116]],6,TP.fd,2);line([[s*36,94],[s*84,100]],6,TP.fd,2)}
 shape([[-32,34],[0,24],[32,34],[22,62],[0,72],[-22,62]],P.nose,6);c.fillStyle='#9a94a6';c.beginPath();c.ellipse(-9,40,9,4,0,0,7);c.fill();
 const am=CUR.T>.1&&!o.mute,mo=o.mouth||'smile';
 if(am||o.tongue||mo=='o'){const q=am?cl(CUR.T*1.6,.25,1):.6;line([[0,72],[0,88]],8);shape([[-50,90],[0,98],[50,90],[36,116+q*36],[0,126+q*46],[-36,116+q*36]],'#5b2434',8,()=>el(0,138+q*34,28,26,'#e8808e'));if(o.tongue&&!am)shape([[-20,116],[20,116],[24,168],[2,186],[-20,168]],'#e8808e',7,()=>line([[2,120],[2,164]],5,'#c9606f'))}
 else if(mo=='smile'){line([[0,72],[0,92],[-28,110],[-60,92]],8);line([[0,92],[28,110],[60,92]],8)}
 else line([[0,72],[0,96],[-30,100],[30,100]],8);
 if(o.ball)at(0,126,1,0,()=>bola(0,0,54))}
function bola(x,y,r,a=0){at(x,y,1,a,()=>{el(0,0,r,r,'#c6dc4a',9);line([[-r*.8,-r*.45],[-r*.1,-r*.1],[-r*.2,r*.9]],7,'#fff',0)})}
const ttoes=(x,y,s=1)=>at(x,y,s,0,()=>{shape([[-42,14],[-44,-16],[0,-40],[44,-16],[42,14],[0,20]],TP.fl,9);line([[-13,14],[-14,-6]],7,INK,2);line([[13,14],[14,-6]],7,INK,2)});
function ttail(x,y,e,w,s=1){const q=sin(e*w)*.55;at(x,y,s,.5+q,()=>shape(fluff([[-28,10],[-38,-70],[-20,-150],[20,-160],[40,-80],[28,10]].reverse(),32,20,.3,(x,y)=>y<-20?1:0),TP.b,9,()=>blob([[-10,-40],[0,-180],[60,-180],[60,-20]],TP.bl)))}
function tsit(o={}){const e=o.e||0,w=o.wag??16;ttail(120,-70,e,w);
 shape(fluff([[0,-330],[-96,-300],[-146,-190],[-160,-70],[-130,8],[130,8],[160,-70],[146,-190],[96,-300]].reverse(),42,24,.5,(x,y)=>y<-10?1:0),TP.b,11,()=>{blob([[-220,-60],[-120,-110],[-60,40],[-220,60]],TP.bd);blob([[220,-60],[120,-110],[60,40],[220,60]],TP.bd)});
 shape(fluff([[-76,-320],[-84,-200],[-50,-110],[0,-80],[50,-110],[84,-200],[76,-320]].reverse().reverse(),34,0,.3),TP.fl,7);
 for(const s of[-1,1]){tube([[s*52,-150],[s*56,-70],[s*56,-20]],74,62,TP.f,9);ttoes(s*56,2)}
 if(!o.nocol){shape([[-92,-306],[0,-268],[92,-306],[88,-274],[0,-232],[-88,-274]],'#2f7fb8',8);el(0,-230,17,17,'#f6c445',6)}
 at(0,-400+sin(e*6)*4,1,o.tilt||0,()=>thead(o))}
function tbow(o={}){const e=o.e||0,j=Math.abs(sin(e*9))*16;ttail(228,-318-j,e,26,1.05);
 for(const x of[150,214]){tube([[x,-220-j],[x+18,-120],[x,-26]],82,58,x>200?TP.f:TP.fd,9);ttoes(x-6,2)}
 shape(fluff([[-170,-190],[-60,-250],[90,-330-j],[220,-340-j],[284,-250-j],[250,-150],[120,-130],[-40,-70],[-160,-60]].reverse(),42,24,.5),TP.b,11,()=>{blob([[-60,-90],[120,-170],[300,-170],[300,0],[-100,0]],TP.bd);line([[-20,-210],[80,-270-j],[190,-290-j]],12,TP.bl)});
 for(const x of[-250,-120]){tube([[x+80,-90],[x+20,-34],[x-50,-20]],76,60,TP.f,9);ttoes(x-62,2)}
 at(-170,-236+j*.5,.94,(o.tilt||0)-.06,()=>thead(o))}
function trun(e,o={}){const ph=e*24,b=Math.abs(sin(ph))*26;at(0,-b,1,.05*sin(ph),()=>{ttail(236,-250,e,22);
 const lg=(x,p,f)=>{const X=x+cos(p)*74;tube([[x,-170],[(x+X)/2+10,-90],[X,-30-Math.max(0,sin(p))*40]],74,54,f,9);ttoes(X-8,-8-Math.max(0,sin(p))*40,.9)};
 lg(-120,ph+PI,TP.fd);lg(170,ph+PI*1.4,TP.fd);
 shape(fluff([[-180,-270],[-60,-320],[120,-310],[240,-270],[262,-180],[200,-120],[0,-100],[-150,-120],[-200,-190]].reverse(),42,26,.8),TP.b,11,()=>{blob([[-240,-150],[0,-170],[300,-170],[300,0],[-240,0]],TP.bd);line([[-90,-286],[40,-290],[180,-266]],12,TP.bl)});
 lg(-140,ph,TP.f);lg(160,ph+PI*.4,TP.f);at(-200,-370,.94,sin(ph)*.05,()=>thead(o))});
 if(!o.nodust)for(let i=0;i<4;i++){const q=(e*3+i*.25)%1;c.globalAlpha=1-q;el(290+q*240,-16-q*50*h(i,81),36*(1-q)+14,28*(1-q)+12,'#fff7ea',6);c.globalAlpha=1}}
function tloaf(e,o={}){const y=-sin(e*2.1)*6;ttail(250,-90,e,o.wag||0,.8);shape(fluff([[-190,-40],[-150,-170+y],[0,-226+y],[170,-200+y],[260,-100],[230,8],[0,16],[-180,10]].reverse(),42,24,.6),TP.b,11,()=>line([[-60,-180+y],[60,-196+y],[180,-160+y]],12,TP.bl));ttoes(-210,6,1.1);ttoes(-90,10,1.1);at(-150,-180+y,.94,-.06,()=>thead({lid:1,...o}))}
