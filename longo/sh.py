import er,cv2,numpy as np,sys,time,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=er.page(p);s=g.evaluate('score("novo")');L=g.evaluate('EPS.novo.sc.map(s=>(s.L||[]).map(l=>(l[3]?"["+l[3]+"] ":"")+l[1]))');n=sum(len(x) for r in L for x in r);print(round(s['dur']/60,2),'min',len(s['sc']),'cenas',sum(map(len,L)),'falas',n,'letras')
    us=eval(sys.argv[1]) if len(sys.argv)>1 else [.6];sel=eval(sys.argv[2]) if len(sys.argv)>2 else range(len(s['sc']));R=[]
    for i in sel:
        q=s['sc'][i]
        for u in us:
            m=cv2.resize(er.go(g,'novo',q['t']+q['d']*u),(480,270),interpolation=3);cv2.putText(m,str(i),(6,28),0,.9,(0,0,255),2);R.append(m)
    R+=[R[0]*0]*(-len(R)%4)
    for k in range(0,len(R),32):cv2.imwrite(f'fo{k//32}.jpg',np.vstack([np.hstack(R[j:j+4]) for j in range(k,min(k+32,len(R)),4)]))
