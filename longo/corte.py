"""Separa o mp3 do dialogo em falas, alinhando a transcricao com o roteiro.
corta(mp3, textos, inicios) -> lista de (inicio, fim) em segundos. inicios = startSeconds devolvidos pelo vidIQ (reserva)."""
import re,subprocess,numpy as np,difflib
from faster_whisper import WhisperModel
M=None
def modelo():
    global M
    M=M or WhisperModel('small',compute_type='int8');return M
def pcm(f,sr=16000):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
nw=lambda s:re.findall(r'[a-zà-ú0-9]+',re.sub(r'\[.*?\]','',s.lower()))
def corta(mp3,textos,inicios):
    a=pcm(mp3);W=[]
    for g in modelo().transcribe(a,language='pt',word_timestamps=True,condition_on_previous_text=False)[0]:
        for w in g.words:
            for k in nw(w.word):W.append((k,w.start))
    R=[(k,i,j) for i,t in enumerate(textos) for j,k in enumerate(nw(t))]
    st=[None]*len(textos)
    sm=difflib.SequenceMatcher(None,[r[0] for r in R],[w[0] for w in W],autojunk=False)
    for A,B,n in sm.get_matching_blocks():
        for k in range(n):
            _,i,j=R[A+k]
            if j==0:st[i]=W[B+k][1]
            elif j==1 and st[i] is None:st[i]=max(0,W[B+k][1]-.3)
    n=0
    for i,s in enumerate(st):
        if s is None or abs(s-inicios[i])>2.2:st[i]=inicios[i];n+=1
    e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));C=[0.]
    for i in range(1,len(st)):
        lo=max(C[-1]+.25,st[i]-.45);hi=max(lo+.05,st[i]+.12);x=e[int(lo*16000):int(hi*16000)]
        # meio do trecho mais silencioso
        q=np.where(x<=x.min()*1.6+1e-4)[0];C.append(lo+float(np.median(q))/16000)
        # se ha silencio de verdade logo antes do inicio dado pelo vidIQ, ele vale mais que o alinhamento
        # (o alinhamento pode cortar dentro da fala anterior: "Oi, | meu amor!")
        l2=max((C[-2] if len(C)>1 else 0)+.2,inicios[i]-.35);x=e[int(l2*16000):int((inicios[i]+.1)*16000)]
        if len(x) and x.min()<.003:
            q=np.where(x<=max(x.min()*1.6,.003))[0];C[-1]=l2+float(np.median(q))/16000
    C.append(len(a)/16000);print('falas sem alinhamento direto:',n);return list(zip(C[:-1],C[1:]))
def confere(audios16,textos):
    r=[]
    for x,t in zip(audios16,textos):
        g=' '.join(s.text for s in modelo().transcribe(np.pad(x,3200),language='pt',condition_on_previous_text=False)[0])
        r.append((round(difflib.SequenceMatcher(None,' '.join(nw(t)),' '.join(nw(g))).ratio(),2),t,g.strip()))
    return r
