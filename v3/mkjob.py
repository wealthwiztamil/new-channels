import json,sys
from scripts3 import V,syl
job,key=sys.argv[1:3];only=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
L=[l for l in V[key] if not only or l[0] in only];n=sum(syl(s) for _,s,_ in L);print(len(L),'lines',n,'syl',round(n/6.4/60+len(L)*.15/60,2),'min')
j=json.load(open('/home/claude/tamil-shorts/kaggle/jobs/newch4.json'));j['name']=job;j['about']='New channel sample: '+key;v=j['voicelab'];v['seeds']=1
v['lines']=[{'id':f'{key}_{i}','text':s} for i,s,_ in L]
json.dump(j,open(f'/home/claude/tamil-shorts/kaggle/jobs/{job}.json','w'),ensure_ascii=False,indent=1)
