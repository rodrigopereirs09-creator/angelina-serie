import er,os,base64,subprocess as sp
from playwright.sync_api import sync_playwright
os.makedirs('saida',exist_ok=True)
with sync_playwright() as p:
  for i in range(1,6):
    os.environ['EP']=f'e{i}';g=er.page(p);open(f'/tmp/c{i}.png','wb').write(base64.b64decode(g.evaluate('capa()').split(',')[1]));sp.run(['ffmpeg','-v','error','-y','-i',f'/tmp/c{i}.png','-vf','scale=1280:720','-q:v','3',f'saida/e{i}-capa.jpg'])
