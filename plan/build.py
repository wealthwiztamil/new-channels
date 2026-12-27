"""build.py: writes plan/site/ (index.html + one json per channel) from plan/channels.json, the title lists and scripts/"""
import json,os,sys,glob
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H);sys.path.insert(0,R+'/tools');import lint
C=json.load(open(H+'/channels.json'));os.makedirs(H+'/site/data',exist_ok=True)
def rec(f,n):
    h,B=lint.parse(f);return dict(n=n,t=h['title'],s=[[b['name'],[x['say'] for x in b['lines'] if x]] for b in B])
for c in C:
    k=c['id'];o=[];p=f'{H}/titles-{k}.txt'
    F=sorted(glob.glob(f'{R}/scripts/{k}/[0-9]*.txt'));by={int(os.path.basename(f)[:3]):f for f in F}
    T=open(p).read().strip().split('\n') if os.path.exists(p) else [None]*len(F)
    for i,t in enumerate(T,1):o.append(rec(by[i],i) if i in by else dict(n=i,t=t,s=[]))
    sp=f'{H}/shorts-{k}.txt';S2=open(sp).read().strip().split('\n') if os.path.exists(sp) else []
    sh=lambda x:([x['t'].split(' | ')[0]] if c['short'][0] else [])+S2[x['n']-1:x['n']]
    c['list']=[[x['n'],x['t'],bool(x['s']),sh(x)] for x in o];c['done']=len(F)
    open(f'{H}/site/data/{k}.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in o)+'\n]\n')
S=[rec(f,i) for i,f in enumerate(sorted(glob.glob(R+'/scripts/shorts/*.txt')),1)]
open(H+'/site/data/shorts.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in S)+'\n]\n')
C[0]['shorts']=[[x['n'],x['t'],True,[]] for x in S]
open(H+'/site/index.html','w').write(open(H+'/page.html').read().replace('/*DATA*/',json.dumps(C,ensure_ascii=False).replace('</','<\\/')))
print({c['id']:(c['done'],len(c['list'])) for c in C},len(S))
