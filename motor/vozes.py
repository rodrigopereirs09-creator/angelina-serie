"""Encaixa as falas. Uso: python3 vozes.py fala.mp3 "6.56,2.72,2.32"
fala.mp3 = dialogo do vidIQ; numeros = duracao de cada turno (campo lines/durationSeconds do resultado).
Ordem dos turnos = ordem das falas em novo.js, com a fala final 'Tchau, humano! Segue a gente!' por ultimo."""
import json,os,subprocess as s,sys,numpy as np
from scipy.io import wavfile
SR=44100;P={'A':1.2,'V':.93,'X':1.13,'W':1.08}
VS={'T':1.2,'D':1,'M':1}  # Ted e visitas: so varispeed (tom e velocidade juntos), sem esticar o audio, que deixa a voz robotica
def run(*a):s.run(['ffmpeg','-v','error','-y',*a],check=True)
def rd(f):run('-i',f,'-ac','1','-ar',str(SR),'tmp.wav');return wavfile.read('tmp.wav')[1]/32768
def pit(y,p):
    wavfile.write('p.wav',SR,np.float32(y));run('-i','p.wav','-af',f'asetrate={int(SR*p)},aresample={SR},atempo={1/p*(1.03 if p>1 else 1):.4f}','q.wav');z=wavfile.read('q.wav')[1];return z/32768 if z.dtype==np.int16 else z.astype(float)
def vs(y,p):
    if p==1:return y
    wavfile.write('p.wav',SR,np.float32(y));run('-i','p.wav','-af',f'asetrate={int(SR*p)},aresample={SR}:resampler=soxr','-c:a','pcm_f32le','q.wav');return wavfile.read('q.wav')[1].astype(float)
def limpa(y):  # corta as pontas e nivela sem saturar
    e=np.sqrt(np.convolve(y**2,np.ones(882)/882,'same'));n=np.where(e>max(.004,e.max()*.03))[0];a,b=max(0,n[0]-900),n[-1]+3000;y=y[a:b].copy();e=e[a:b][:len(y)];r=np.sqrt((y[e>.3*e.max()]**2).mean());y*=min(.16/r,.9/np.abs(y).max());k=min(900,len(y)//4);y[-k:]*=np.linspace(1,0,k);return y
def trim(y):
    e=np.sqrt(np.convolve(y**2,np.ones(882)/882,'same'));n=np.where(e>max(.004,e.max()*.03))[0];a,b=max(0,n[0]-900),n[-1]+3000;y=y[a:b];e=e[a:b][:len(y)];r=np.sqrt((y[e>.3*e.max()]**2).mean());y=np.tanh(y/r*.17);k=min(900,len(y)//4);y[-k:]*=np.linspace(1,0,k);return y
s.run(['rm','-rf','vo']);os.makedirs('vo');X=rd(sys.argv[1]);D=[float(x) for x in sys.argv[2].split(',')];L=json.load(open('lines.json'))['novo']
if any(w=='C' for r in L for w,_ in r):VS['M']=.93  # Camila e M usam a mesma voz: na mesma historia, M fica um pouco mais grave
assert len(D)==sum(len(r) for r in L),('turnos',len(D),'falas',sum(len(r) for r in L))
t=0;it=iter(D);out=[]
for i,r in enumerate(L):
    row=[]
    for j,(w,tx) in enumerate(r):
        d=next(it);y=X[int(t*SR):int((t+d)*SR)];t+=d
        if w in VS:y=limpa(vs(y,VS[w]))
        else:
            if w in P:y=pit(y,P[w])
            y=trim(y)
        np.save(f'vo/novo_{i}_{j}.npy',y.astype(np.float32));h=SR//12
        row.append({'d':round(len(y)/SR,3),'env':[round(float(min(1,np.sqrt((y[q:q+h]**2).mean())/.2)),2) for q in range(0,len(y),h)]})
    out.append(row)
json.dump({'novo':out},open('vo.json','w'));[os.remove(f) for f in('tmp.wav','p.wav','q.wav') if os.path.exists(f)]
