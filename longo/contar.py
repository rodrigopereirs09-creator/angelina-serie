import er,sys
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
  for ep in sys.argv[1:]:
    os.environ['EP']=ep;g=er.page(p);L=g.evaluate('EPS.novo.sc.map(s=>(s.L||[]).map(l=>[l[0],(l[3]?"["+l[3]+"] ":"")+l[1]]))');F=[x for r in L for x in r][:-1]
    print(ep,round(g.evaluate('score("novo").dur')/60,2),'min',len(L),'cenas',len(F),'falas a gravar',sum(len(x[1]) for x in F),'letras')
