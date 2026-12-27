// Episodio do dia. Exemplo minimo (2 cenas); trocar a cada novo episodio.
for(const k in EPS)if(k!='novo')delete EPS[k];
EPS.novo={t:['EPISODIO','DE TESTE'],mus:0,sc:[
{m:'sneak',L:[['A','Só um centímetro.']],f(e){coz();shape([[-200,1200,1],[860,1200,1],[860,1290,1],[-200,1290,1]],'#b98755',12);at(330,1200,.86,0,()=>sit({pup:.6,gx:e>2.6?1:0,gy:e>2.6?.5:0,lid:bl(e),tail:sin(e*2)}));glass(690,1196,.8)}},
{m:'office',L:[['R','Angelina... nem pense nisso, hein?'],['A','Pensar? Eu já decidi!']],f(e,S){sala();person('C',210,640,.86,{e,gx:1,brow:.6});person('R',870,620,.9,{e,brow:-1,gx:-1,gy:.6,mouth:'flat'});at(540,1500,.8,0,()=>sit({pup:.3,lid:.42,tail:sin(e*3)}))}}],
capa(e){coz();shape([[-200,1240,1],[860,1240,1],[860,1330,1],[-200,1330,1]],'#b98755',12);at(320,1240,.9,0,()=>sit({pup:.35,lid:.42,gx:1,tail:sin(e*3),mouth:CUR.A>.1?undefined:'smile'}));glass(740,1236,.9)}};
