"""Transcreve cada fala do video final e compara com o roteiro. Uso: python3 confere.py e1 (logo depois do montar.py)"""
import json,sys,corte
EP=sys.argv[1];S=json.load(open('score.json'))['novo'];V=json.load(open('vo.json'))['novo'];T=[x['text'] for x in json.load(open(f'falas_{EP}.json'))['turns']]
a=corte.pcm(f'saida/{EP}.mp4');X=[];k=0
for i,r in enumerate(V):
    for j,v in enumerate(r):
        z=S['sc'][i]['t']+S['sc'][i]['a'][j];X.append(a[int(max(0,z-.1)*16000):int((z+v['d']+.15)*16000)])
r=corte.confere(X[:len(T)],T);print('falas reconhecidas',round(100*sum(x[0]>=.6 for x in r)/len(r)),'%');print(*[x for x in sorted(r) if x[0]<.6],sep='\n')
