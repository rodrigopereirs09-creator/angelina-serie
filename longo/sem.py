# quanto do tempo foi esticado para chegar a 8 min
import er,os,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  for ep in sys.argv[1:]:
    os.environ['EP']=ep;g=er.page(p);print(ep,g.evaluate('''(()=>{const v=EPS.novo.sc;let t=0;for(const s of v){let q=.18;(s.L||[]).forEach((l,j)=>q+=(l[2]??.16)+l[1].length*.07);t+=Math.max(s.d||0,(s.L||[]).length?q+1:0)+.6}return [Math.round(t),v.length,(490-t)/v.length]})()'''))
