# mostra os turnos para o vidIQ (json) e a contagem. Uso: python3 falas.py e1
import er,sys,os,json
from playwright.sync_api import sync_playwright
N={'A':'Angelina','R':'Rodrigo','C':'Camila','W':'Diego'};V={'Angelina':'33B4UnXyTNbgLmdEDh5P','Rodrigo':'CstacWqMhJQlnfLPxRG4','Camila':'RGymW84CSmfVugnA5tvA','Diego':'rpNe0HOx7heUulPiOEaG'}
os.environ['EP']=sys.argv[1]
with sync_playwright() as p:
    L=er.page(p).evaluate('EPS.novo.sc.slice(0,-1).flatMap(s=>(s.L||[]).map(l=>[l[0],(l[3]?"["+l[3]+"] ":"")+l[1]]))')
T=[{'speakerName':N[w],'text':t} for w,t in L];S=[{'name':n,'voiceId':v} for n,v in V.items() if any(x['speakerName']==n for x in T)]
json.dump({'speakers':S,'turns':T},open(f'falas_{sys.argv[1]}.json','w'),ensure_ascii=False);print(json.dumps({'speakers':S,'turns':T},ensure_ascii=False));print(len(T),'falas',sum(len(x['text']) for x in T),'letras',file=sys.stderr)
