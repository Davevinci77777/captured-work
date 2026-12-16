import urllib.request,urllib.parse,json,time,os,sys
from concurrent.futures import ThreadPoolExecutor
BASE=os.path.expanduser('~/workspace/harness/athena-scores-2026-12-15')
SETS={'humaneval':('openai/openai_humaneval','openai_humaneval','test',20),'gsm8k':('openai/gsm8k','main','test',30),'arc':('allenai/ai2_arc','ARC-Challenge','test',30),'mmlu':('cais/mmlu','all','test',30)}
def get(ds,cfg,split,off):
 q=urllib.parse.urlencode({'dataset':ds,'config':cfg,'split':split,'offset':off,'length':1})
 for a in range(5):
  try:
   req=urllib.request.Request('https://datasets-server.huggingface.co/rows?'+q,headers={'User-Agent':'athena-benchmark/1.0'})
   return json.load(urllib.request.urlopen(req,timeout=30))
  except Exception as e:
   print('retry',ds,off,e,flush=True);time.sleep(2+a*2)
 raise RuntimeError(f'fetch failed {ds} {off}')
os.makedirs(BASE+'/admin',exist_ok=True);os.makedirs(BASE+'/prompts',exist_ok=True)
meta={}
for name,(ds,cfg,split,n) in SETS.items():
 first=get(ds,cfg,split,0);N=first['num_rows_total']
 idx=[(i*N)//n+N//(2*n) for i in range(n)]
 print(name,'N',N,'idx',idx,flush=True)
 with ThreadPoolExecutor(5) as ex: rows=list(ex.map(lambda o:get(ds,cfg,split,o)['rows'][0]['row'],idx))
 json.dump({'dataset':ds,'config':cfg,'split':split,'N':N,'indices':idx,'rows':rows},open(f'{BASE}/admin/{name}_held.json','w'),indent=1)
 meta[name]={'dataset':ds,'config':cfg,'split':split,'N':N,'indices':idx}
 # prompts only
 p=[]
 for j,r in enumerate(rows):
  if name=='humaneval': p.append({'id':j,'task_id':r['task_id'],'prompt':r['prompt'],'entry_point':r['entry_point']})
  elif name=='gsm8k': p.append({'id':j,'question':r['question']})
  elif name=='arc': p.append({'id':j,'question':r['question'],'choices':r['choices']})
  else: p.append({'id':j,'question':r['question'],'subject':r.get('subject'),'choices':r['choices']})
 json.dump(p,open(f'{BASE}/prompts/{name}.json','w'),indent=1)
 print(name,'done',len(p),flush=True)
json.dump(meta,open(BASE+'/raw/fetch_meta.json','w'),indent=1)
print('ALL DONE')
