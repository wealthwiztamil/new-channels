"""lint.py [channel...]: checks every script. Format, one file per video:
# title: ..   # short: first-last   # desc: ..   # src: url ; url
[scene | what the picture shows]
spoken line || text on screen || visual (calc:.. list:.. big)          a line with only (gap) = 1 second of silence"""
import re,sys,glob,os
L=dict(fintech=(3.8,13),vazhi=(3.0,10),wallet=(3.4,10),nattu=(2.9,10),gtc=(2.2,11),kalam=(2.5,12))
BAD='பார்த்துக்கலாம் கேட்டுக்கலாம் பாத்துடலாம் மறந்துடாதீங்க பண்ணுடா வாடா போடா '.split()
def syl(t):
    t=re.sub(r'\d[\d,]*(\.\d+)?',lambda m:'அ'*max(2,int(len(re.sub(r'\D','',m.group()))*2.4)),t)
    ta=sum(1 for i,c in enumerate(t) if 'அ'<=c<='ஹ' and t[i+1:i+2]!='்');en=sum(max(1,len(re.findall('[aeiouy]+',w.lower()))) if not w.isupper() else len(w) for w in re.findall('[A-Za-z]+',t));return ta+en
def parse(f):
    h={};B=[];n=0
    for l in open(f):
        l=l.strip()
        if not l:continue
        if l[0]=='#':
            k,_,v=l[1:].partition(':');h[k.strip()]=v.strip();continue
        if l[0]=='[':
            a,_,b=l.strip('[]').partition('|');B.append(dict(name=a.strip(),pic=b.strip(),lines=[]));continue
        if l=='(gap)':B[-1]['lines'].append(None);continue
        n+=1;p=[x.strip() for x in l.split('||')]+['','']
        B[-1]['lines'].append(dict(n=n,say=p[0],show=p[1],vis=p[2]))
    return h,B
if __name__=='__main__':
    tot=0
    for c in sys.argv[1:] or L:
        for f in sorted(glob.glob(f'{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/scripts/{c}/[0-9]*.txt')):
            h,B=parse(f);ls=[x for b in B for x in b['lines'] if x];g=sum(x is None for b in B for x in b['lines']);rate=dict(vazhi=5.2,wallet=4.3).get(c,6.0)
            m=(sum(syl(x['say']) for x in ls)/rate+len(ls)*(.65 if c=='vazhi' else .42)+g*.8+len(B)*.5)/60;tot+=1;e=[]
            if not (L[c][0] if int(os.path.basename(f)[:3])<=6 else 12 if c=='fintech' and '# day: market' in open(f).read() else 6)<=m<=(16 if c=='fintech' else L[c][1]):e.append('LENGTH')
            for k in('title','desc','short'):
                if k not in h:e.append('no '+k)
            for x in ls:
                for w in BAD:
                    if re.search(w+r'(?![஀-௿])',x['say']):e.append(f"{x['n']}:{w}")
                if c in('fintech','nattu','gtc','kalam') and (q:=[w for w in re.findall(r'\d%?\s+([஀-௿]+)',x['say']) if not re.match('வ|இ|அ|உ|ஆ|எ|ம|க|ப|த|ஞ|ஒ|ர|ந',w) or re.match('பேர்|நாள|மணி|மாச|வருஷ|நிமிஷ|மடங்கு|தடவ|ரூபா|விஷய|கேள்வி|வகை|பங்கு',w)]):e.append(f"{x['n']}: number+Tamil {q}")
                if c=='vazhi' and re.search('[A-Za-z0-9]',x['say']+x['show']):e.append(f"{x['n']}: English/digit")
                if c=='wallet' and re.search('[஀-௿]',x['say']):e.append(f"{x['n']}: Tamil")
                if len(x['show'])>64:e.append(f"{x['n']}: long screen text")
            print(f"{c}/{os.path.basename(f)} {m:.1f} min, {len(ls)} lines, {len(B)} scenes",'OK' if not e else e)
    print(tot,'scripts')
