import json,os,subprocess,sys,re
B=os.path.expanduser('~/workspace/harness/athena-scores-2026-12-15')
def load(p): return json.load(open(p))
res={}
# HumanEval: run each isolated subprocess
held=load(f'{B}/admin/humaneval_held.json'); ans={a['id']:a for a in load(f'{B}/answers_humaneval.json')}
items=[]
for j,r in enumerate(held['rows']):
 code=ans.get(j,{}).get('code','')
 prog=code+"\n"+r['test']+f"\ncheck({r['entry_point']})\nprint('PASS')\n"
 try:
  p=subprocess.run([sys.executable,'-c',prog],capture_output=True,text=True,timeout=10)
  ok=p.returncode==0 and 'PASS' in p.stdout; err=(p.stderr or '')[-500:]
 except subprocess.TimeoutExpired: ok=False;err='TIMEOUT'
 items.append({'id':j,'index':held['indices'][j],'task_id':r['task_id'],'pass':ok,'error':'' if ok else err})
res['humaneval']=items
# GSM8K
held=load(f'{B}/admin/gsm8k_held.json'); ans={a['id']:a for a in load(f'{B}/answers_gsm8k.json')}
items=[]
for j,r in enumerate(held['rows']):
 gold=r['answer'].split('####')[-1].strip().replace(',','').replace('$','')
 got=str(ans.get(j,{}).get('answer','')).strip().replace(',','').replace('$','')
 try: ok=float(got)==float(gold)
 except: ok=got==gold
 items.append({'id':j,'index':held['indices'][j],'pass':ok,'got':got,'gold':gold})
res['gsm8k']=items
# ARC
held=load(f'{B}/admin/arc_held.json'); ans={a['id']:a for a in load(f'{B}/answers_arc.json')}
res['arc']=[{'id':j,'index':held['indices'][j],'pass':str(ans.get(j,{}).get('answer','')).strip()==str(r['answerKey']).strip(),'got':ans.get(j,{}).get('answer'),'gold':r['answerKey']} for j,r in enumerate(held['rows'])]
# MMLU answer may be int or letter
held=load(f'{B}/admin/mmlu_held.json'); ans={a['id']:a for a in load(f'{B}/answers_mmlu.json')}
items=[]
for j,r in enumerate(held['rows']):
 g=r['answer']; gold='ABCD'[g] if isinstance(g,int) else str(g)
 items.append({'id':j,'index':held['indices'][j],'subject':r.get('subject'),'pass':str(ans.get(j,{}).get('answer','')).strip().upper()==gold,'got':ans.get(j,{}).get('answer'),'gold':gold})
res['mmlu']=items
summary={k:{'correct':sum(x['pass'] for x in v),'n':len(v),'pct':round(100*sum(x['pass'] for x in v)/len(v),1)} for k,v in res.items()}
json.dump({'summary':summary,'items':res},open(f'{B}/raw/results.json','w'),indent=1)
print(json.dumps(summary,indent=1))
for k,v in res.items(): print(k,'fails',[x['id'] for x in v if not x['pass']])
