import sys,base64,subprocess,cv2,numpy as np,json,os
from playwright.sync_api import sync_playwright
W,H=1080,1920;r=np.random.default_rng(1)
n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*3.4+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//6,W//6)).astype(np.float32),(0,0),3),(W,H))*9
PA=cv2.merge([np.uint8((x+n).clip(0,255)) for x in(243,248,250)])
def go(pg,i,t):return cv2.multiply(cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate(f'frame("{i}",{t})').split(',')[1]),np.uint8),1),PA,scale=1/252.)
def page(p):
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://localhost:8124/ep.html');pg.evaluate('window.ready')
    if os.path.exists('vo.json'):pg.evaluate('v=>setVO(v)',json.load(open('vo.json')))
    return pg
if __name__=='__main__':
  with sync_playwright() as p:
    pg=page(p);m=sys.argv[1]
    if m=='lines':json.dump(pg.evaluate('lines()'),open('lines.json','w'),ensure_ascii=False)
    elif m=='score':json.dump({k:pg.evaluate(f'score("{k}")') for k in pg.evaluate('Object.keys(EPS)')},open('score.json','w'))
    elif m=='sheet':
        for k in sys.argv[2].split(','):
            s=pg.evaluate(f'score("{k}")');R=[]
            for q in s['sc']:
                a=q['a'];e=(a[-1]+.35) if a else q['d']*.8
                R.append(cv2.resize(go(pg,k,q['t']+min(e,q['d']-.05)),(360,640),interpolation=3))
            R+=[R[0]*0]*(10-len(R));cv2.imwrite(f'sh_{k}.jpg',np.vstack([np.hstack(R[:5]),np.hstack(R[5:10])]));print(k,round(s['dur'],1))
    else:
        for k in sys.argv[2].split(','):
            N=round(pg.evaluate(f'score("{k}").dur')*12)
            q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 12 -i - -r 24 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -threads 1 v_{k}_t.mp4 && mv v_{k}_t.mp4 v_{k}.mp4',shell=True,stdin=subprocess.PIPE)
            for i in range(N):q.stdin.write(go(pg,k,(i+.02)/12)[...,::-1].tobytes())
            q.stdin.close();q.wait();print(k,N/12,flush=True)
