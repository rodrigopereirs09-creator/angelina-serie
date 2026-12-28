import sys,base64,subprocess,cv2,numpy as np,json,os
from playwright.sync_api import sync_playwright
W,H=1920,1080;r=np.random.default_rng(1)
n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*3.4+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//6,W//6)).astype(np.float32),(0,0),3),(W,H))*9
PA=cv2.merge([np.uint8((x+n).clip(0,255)) for x in(243,248,250)])
def go(pg,i,t):return cv2.multiply(cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate(f'frame("{i}",{t})').split(',')[1]),np.uint8),1),PA,scale=1/252.)
def page(p):
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://localhost:8125/ep.html?'+os.environ.get('EP','e1'));pg.evaluate('window.ready')
    if os.path.exists('vo.json'):pg.evaluate('v=>setVO(v)',json.load(open('vo.json')))
    return pg
