"""Monta um episodio longo.
Previa sem voz:   python3 montar.py e1 previa
Final com voz:    python3 montar.py e1 fala.mp3 resultado.json   (resultado.json = 'result' do vidiq_job_poll, com turns)
Saida: saida/<ep>.mp4 + saida/<ep>-capa.jpg + saida/<ep>-folha.jpg + saida/<ep>-falas.txt"""
import sys,os,json,subprocess as sp,numpy as np,base64,shutil
EP=sys.argv[1];os.environ['EP']=EP;PREV=sys.argv[2]=='previa'
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('saida',exist_ok=True)
if sp.run('curl -s -o /dev/null localhost:8125/ep.html',shell=True).returncode:sp.Popen('exec setsid python3 -m http.server 8125 >/dev/null 2>&1',shell=True);import time;time.sleep(1.5)
shutil.rmtree('vo',ignore_errors=True);os.makedirs('vo');[os.remove(f) for f in('vo.json',) if os.path.exists(f)]
import er
from playwright.sync_api import sync_playwright
src=open('vozes.py').read().split('os.makedirs')[0];g={};exec(src,g);SR=44100;rd,pit,trim,P=g['rd'],g['pit'],g['trim'],g['P']
with sync_playwright() as p:L=er.page(p).evaluate('EPS.novo.sc.map(s=>(s.L||[]).map(l=>[l[0],l[1]]))')
F=[(i,j,w,t) for i,r in enumerate(L) for j,(w,t) in enumerate(r)];out=[[None]*len(r) for r in L]
def put(i,j,y):
    np.save(f'vo/novo_{i}_{j}.npy',y.astype(np.float32));h=SR//12
    out[i][j]={'d':round(len(y)/SR,3),'env':[round(float(min(1,np.sqrt((y[q:q+h]**2).mean())/.2)),2) for q in range(0,len(y),h)]}
if PREV:
    # balbucio de brinquedo no lugar da voz: so para sentir o tempo e a boca
    f0={'A':520,'R':170,'C':300,'W':210};r=np.random.default_rng(3)
    for i,j,w,t in F:
        d=max(.5,len(t)*.068);y=np.zeros(int(d*SR));q=0.
        while q<d-.12:
            n=int(.085*SR);k=np.arange(n)/SR;f=f0[w]*r.uniform(.88,1.18);y[int(q*SR):int(q*SR)+n]=(np.sin(6.283*f*k)+.35*np.sin(12.566*f*k))*np.hanning(n)*.16;q+=r.uniform(.11,.17)
        put(i,j,y)
else:
    import corte
    mp3=sys.argv[2];R=json.load(open(sys.argv[3]));R=R.get('result',R);G=F[:-1];S=[t['startSeconds'] for t in R['turns']]
    assert len(S)==len(G),('turnos',len(S),'falas',len(G))
    C=corte.corta(mp3,[x[3] for x in G],S);A=rd(mp3)
    for (i,j,w,t),(a,b) in zip(G,C):
        y=A[int(a*SR):int(b*SR)];put(i,j,trim(pit(y,P[w]) if w in P else y))
    i,j,w,t=F[-1];put(i,j,trim(pit(rd('tchau.wav'),P['A'])))
json.dump({'novo':out},open('vo.json','w'))
with sync_playwright() as p:
    pg=er.page(p);s=pg.evaluate('score("novo")');json.dump({'novo':s},open('score.json','w'));open('capa.png','wb').write(base64.b64decode(pg.evaluate('capa()').split(',')[1]))
print('duracao',round(s['dur'],1),'s');assert s['dur']>=485,'menos de 8 minutos'
sp.run(['python3','mix.py'],check=True)
q=[sp.Popen(['python3','seg.py',str(k),'2','28' if PREV else '24','1280x720' if PREV else '1920x1080']) for k in(0,1)]
assert not any(x.wait() for x in q)
open('l.txt','w').write('file s0.mp4\nfile s1.mp4\n');o=f'saida/{EP}{"-previa" if PREV else ""}.mp4'
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt','-i','a_novo.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-2,aresample=48000,alimiter=limit=0.82:level=false','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o],check=True)
sp.run(['ffmpeg','-v','error','-y','-i','capa.png','-vf','scale=1280:720','-q:v','3',f'saida/{EP}-capa.jpg'],check=True)
sp.run(['ffmpeg','-v','error','-y','-i',o,'-vf','fps=1/7,scale=320:-2,tile=8x9','-frames:v','1',f'saida/{EP}-folha.jpg'],check=True)
print(sp.run(['ffprobe','-v','error','-show_entries','format=duration,size','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip(),o)
if not PREV:
    a=corte.pcm(o);X=[];T=[]
    for (i,j,w,t) in F:
        z=s['sc'][i]['t']+s['sc'][i]['a'][j];X.append(a[int(max(0,z-.1)*16000):int((z+out[i][j]['d']+.15)*16000)]);T.append(t)
    r=corte.confere(X,T);ok=sum(x[0]>=.6 for x in r)/len(r)
    open(f'saida/{EP}-falas.txt','w').write('\n'.join(map(str,sorted(r))));print('falas reconhecidas',round(ok*100),'%');print(*[x for x in sorted(r) if x[0]<.6],sep='\n')
