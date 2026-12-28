import re
s=open('e1.js').read()
s=re.sub(r"(,[\d.]+),'(?!shouting)([a-z ]+)'(?=\])",r"\1",s)
def cut(k):
    global s
    i=s.index(k);a=s.rfind('\n',0,i)+1;b=s.index('\n',i)+1;s=s[:a]+s[b:]
cut("O monstro recuou")
for a,b in [("Boa noite. Podem dormir. Eu trabalho.","Podem dormir. Eu trabalho."),("Agora ele é roxo.","Está roxo."),
("Todo mundo acha que gato dorme de dia por preguiça.","Acham que gato dorme por preguiça."),
("Porque nesta casa, embaixo daquele cobertor... mora uma coisa.","Embaixo daquele cobertor... mora uma coisa."),
("Aparece quando apaga a luz. Tem cinco cabeças. E nenhuma tem olho.","Tem cinco cabeças. E nenhuma tem olho."),
("Depois, a rebolada. Sem a rebolada, não funciona.","Agora, a rebolada."),
("E a Camila também tem dois! São quatro! É uma ninhada!","São quatro! É uma ninhada!"),
("Eu pesquisei. A gente tem que cansar ela antes de dormir.","A gente tem que cansar ela."),
("Vou ficar parado. Se eu não mexer, ela cansa.","Se eu não mexer, ela cansa."),
("Dona Pezona, seus filhos não deixam ninguém dormir.","Dona Pezona, controle os seus filhos."),
(",['A','Eu exijo uma providência.',.4]",""),("Angelina, vem cá. Vou te mostrar uma coisa.","Angelina, vem ver uma coisa."),
("Pensa, Angelina. Não dá para vencer o monstro na mordida.","Na mordida, eu não venço."),
("Então eu vou usar a arma mais pesada que eu tenho.","Vou usar minha arma mais pesada."),(",['R','E eu fiquei sem arroz.',.4]",""),
("Ele está comendo o Rodrigo! Já comeu até a canela!","Ele está comendo o Rodrigo!"),("Amor, desiste. Vamos dormir.","Amor, desiste."),
("Espera aí. Tem outro. Atrás de mim.","Tem outro. Atrás de mim.")]:
    assert a in s,a;s=s.replace(a,b,1)
gag="""{m:'win',d:9,L:[],x:S=>[['type',.3],['nhac',2],['type',3.3],['nhac',5],['type',6.3],['nhac',8]],f(e){const k=Math.min(2,Math.floor(e/3)),u=e-k*3;rays(['#5f8fc4','#8d6bc0','#e4785a'][k],['#6f9dd0','#9c7ccb','#ee8d70'][k],e,960,540);if(u<1.9){pe(1320,1010,2,{e,w:.6});gata(560,1010,.85,{pup:.4+.3*u,lid:k==2?.93:.1,gx:.9,tail:sin(e*9),tilt:.05*sin(e*12)});legenda(['TÉCNICA 1: SURPRESA','TÉCNICA 2: ESPIRAL','TÉCNICA 3: SONECA FALSA'][k],u,110,0,96)}else{pe(1500,1010,2,{e,w:2});at(1100,620,.75,k==1?e*9:0,()=>splay({pup:1,mouth:'o',w:240,h:220}))}}},
{m:'office',d:9.5,L:[],x:S=>[['pop',.4],['pop',2.6],['pop',4.8],['crash',7.2]],f(e){wide('#8a9cc4','#98a9ce','#7d86a8',900);prancheta(960,560,1.12,.01,'DEFESAS',[['MEIA','FALHOU'],['MURALHA','FALHOU'],['PÉ FALSO','FALHOU'],['DORMIR','HA HA']].slice(0,1+Math.floor(e/2.2)));pes('R',300,{e,gx:.8,mess:1,brow:1,lid:.4},420,.7);gata(1650,1010,.7,{pup:.4,lid:.45,mouth:'smile',tail:sin(e*3)})}},
"""
k="{m:'sneak',L:[['R','Se eu não mexer";i=s.index(k);s=s[:i]+gag+s[i:]
open('e1.js','w').write(s)
t=open('final.js').read();n=t.replace("(s.m=='sleep'?.9:.55)","(s.m=='sleep'?1.5:1.0)").replace("S.d=Math.ceil(S.d*12)/12","S.d=Math.ceil((S.d+(s.d<3?0:.6))*12)/12");assert n!=t;open('final.js','w').write(n)
