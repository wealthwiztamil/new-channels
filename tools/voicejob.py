"""voicejob.py fintech/001 ...: writes voice/<channel>-<number>.json, the lines the voice job must record"""
import json,os,sys
import speak as S
R=os.path.dirname(S.H)
def lines(k):
    c,n=k.split('/');o=[];i=0
    for q in S.script(f'{R}/scripts/{k}.txt'):
        if q[0]=='say':i+=1;t=S.split(S.speak(q[1]));o.append(dict(id=f'{c}{n}_{i:03d}',text=t,rate=5.0 if S.syl(t)<13 else 6.0))   # very short lines came out hurried at 6.0
    return o
if __name__=='__main__':
    os.makedirs(R+'/voice',exist_ok=True)
    for k in sys.argv[1:]:
        L=lines(k)
        if S.miss:sys.exit(f'{k}: lexicon lacks {sorted(S.miss)}')
        json.dump(dict(name=k.replace('/','-'),lines=L),open(f"{R}/voice/{k.replace('/','-')}.json",'w'),ensure_ascii=False,indent=0);print(k,len(L),'lines, about',round(sum(S.syl(x['text']) for x in L)/6/60,1),'min of speech')
