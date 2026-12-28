import sys,er,subprocess,cv2
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]);crf,sz=sys.argv[3],sys.argv[4]
with sync_playwright() as p:
    g=er.page(p);N=round(g.evaluate('score("novo").dur')*12);a,b=N*k//n,N*(k+1)//n
    q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 12 -i - -r 24 -vf scale={sz.replace("x",":")} -c:v libx264 -crf {crf} -preset medium -maxrate 2200k -bufsize 6000k -pix_fmt yuv420p -threads 1 s{k}.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b):q.stdin.write(er.go(g,'novo',(i+.02)/12).tobytes())
    q.stdin.close();assert q.wait()==0
