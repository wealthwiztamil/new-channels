"""nightly.py start|collect: the voices of the next videos, without anyone. Only processor jobs (newcpu/newen), so the older channel keeps its graphics places.
state/auto.json: ok {channel: [numbers whose scripts are finished and may be recorded]}, jobs [{f, tail, at, tries}].
start: per channel one video not begun yet, at most ROOM jobs open; collect: jobs older than 9.5 h are fetched once in one run, tried again at most twice.
Kaggle is never asked again and again; a dispatch costs the private repository about one minute."""
import datetime as D,json,os,re,sys,time,urllib.request
import control as K,lint,meta,speak,voicejob
R=K.R;F=R+'/state/auto.json';A=json.load(open(F)) if os.path.exists(F) else dict(ok={},jobs=[]);W=json.load(open(R+'/state/work.json'));NOW=D.datetime.now(D.timezone.utc);ROOM=5;MAX=5600   # letters one 12 hour job can do
def ask(job):
    """one at a time: GitHub keeps only one waiting run of the group, a third one would push the second out"""
    H={'Authorization':'Bearer '+os.environ['OLD_REPO_READ_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'nightly'}
    for _ in range(40):
        try:n=sum(json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.github.com/repos/wealthwiztamil/tamil-shorts/actions/workflows/kaggle-job.yml/runs?per_page=5&status={k}',headers=H),timeout=60))['total_count'] for k in('queued','in_progress'))
        except Exception as e:print('cannot see the runs:',type(e).__name__);time.sleep(75);break
        if not n:break
        time.sleep(15)
    r=urllib.request.Request('https://api.github.com/repos/wealthwiztamil/tamil-shorts/actions/workflows/kaggle-job.yml/dispatches',json.dumps(dict(ref='new-channels-voice',inputs=dict(job=job))).encode(),{'Authorization':'Bearer '+os.environ['OLD_REPO_READ_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'nightly'},method='POST')
    urllib.request.urlopen(r,timeout=60).read();print('asked:',job);time.sleep(12)
def lines(c,n):
    o=[]
    for f in [f'{c}/{n:03d}']+[f'cuts/{os.path.basename(x)[:-4]}' for x in meta.cuts(c,n)]:
        if c!='wallet':o+=voicejob.lines(f);continue
        i=0
        for b in lint.parse(f'{R}/scripts/{f}.txt')[1]:
            for x in b['lines']:
                if x and x['vis']!='logo':i+=1;o.append(dict(id=f.replace('/','')+f'_{i:03d}',text=x['say'].replace("Bankrate's 2026","Bankrate's twenty twenty six").replace('...',','),rate=1))
    if speak.miss and c!='wallet':raise SystemExit(f'{c} {n}: the lexicon lacks {sorted(speak.miss)}')
    return o
for w_ in W.values():   # what is posted or ready is not being made any more
    for k_ in('voice_running','voice_done','rendering'):w_[k_]=[n for n in w_.get(k_,[]) if str(n) not in w_.get('posted',{}) and n not in w_.get('ready',[])]
def save():json.dump(A,open(F,'w'),ensure_ascii=False,indent=1);json.dump(W,open(R+'/state/work.json','w'),ensure_ascii=False,indent=1)
def spare():
    """graphics hours of this Kaggle week (30, new on Saturday 05:30 IST) that our voices may still use: all of them, less 2 hours for every night in which the older channel may still record. Nothing is left over at the end (owner, 30 Dec 09:11)."""
    try:
        import limits
        used,reset=limits.gpu(NOW);t=NOW.replace(hour=21,minute=30,second=0,microsecond=0);t+=D.timedelta(days=t<NOW);k=0
        while t<reset:k+=t.date().isoformat()>=A.get('oldfrom','');t+=D.timedelta(days=1)   # oldfrom: before this day the older channel has enough voices
        h=min(30-used-2*k,(reset-NOW).total_seconds()/3600-.3);print(f'graphics: {used:.1f} h used, {2*k} h kept for the older channel, {h:.1f} h for us');return h
    except Exception as e:print('graphics hours not known:',type(e).__name__,str(e)[:100]);return 0
def fit(Q,h):
    """the waiting part that fills the hours best; when none is short enough, one is cut so that its first piece fits"""
    G=[q for q in Q if not q['en']];ok=[q for q in G if due(dict(q,gpu=1))<=h]
    if ok:q=ok[0];Q.remove(q);return q
    n=int((h-.6)*3600/1.7)-60   # letters that still fit
    if not G or n<500:return None
    q=G[0];p=f"{R}/voice/{q['f']}.json";d=json.load(open(p));P=[];L=d['lines']
    while L and sum(len(x['text']) for x in P)+len(L[0]['text'])<=n:P.append(L.pop(0))
    if not P or not L:return None
    b=q['f'][:-1];z=next((z for z in 'ghijkmnp' if not os.path.exists(f'{R}/voice/{b}{z}.json')),None)
    if not z:return None
    json.dump(dict(name=b+z,lines=P),open(f'{R}/voice/{b}{z}.json','w'),ensure_ascii=False,indent=0);json.dump(d,open(p,'w'),ensure_ascii=False,indent=0)
    return dict(f=b+z,tail=q['tail'][:-1]+z,en=False,tries=0)
def start():
    """fills every free place: first parts that wait, then the next video of the channel that has the fewest. A job that must be finished by now holds no place any more."""
    go=[];Q=A.setdefault('wait',[]);age=lambda j:(NOW-D.datetime.fromisoformat(j['at'])).total_seconds()/3600
    run=[j for j in A['jobs'] if age(j)<due(j)];H=spare();g=int(H>=.9 and not any(j.get('gpu') for j in run));free=ROOM-sum(not j.get('gpu') for j in run);two=[re.match('auto-([a-z]+)',f)[1] for f in {j['f'][:-1] for j in run+Q}];busy={c for c in two if two.count(c)>1}   # at most two videos of a channel at once
    I=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
    for c in sorted(K.CH,key=lambda c:(sum(len(W[c['id']].get(k,[])) for k in('posted','ready','rendering','voice_done','voice_running')))):
        if len(Q)>=free+g and (not g or any(not q['en'] for q in Q)):break
        c=c['id'];w=W[c]
        if K.paused(c) or c in busy:continue
        n=next((n for n in K.order(c,A['ok'].get(c,[])) if not K.skipped(c,n) and str(n) not in w['posted'] and not any(n in w.get(k,[]) for k in('voice_running','voice_done','rendering','ready'))),None)
        if n is None:continue
        P=[[]]
        try:T=lines(c,n)
        except SystemExit as e:print('SKIPPED',e);speak.miss.clear();W[c].setdefault('failed',[]).append(dict(n=n,stage='voice',why='New words need a spelling for the voice'));continue
        # sentences that are in the store already (endings, welcomes) are not recorded again
        G=set();T=[l for l in T if re.sub(r'\W','',l['text']) not in I and not(l['text'] in G or G.add(l['text']))]
        N=lambda L:sum(len(x['text']) for x in L)
        full=-(-N(T)//MAX) or 1;part=min(MAX,N(T)/full+90)   # parts of the same length: the longest one decides when the video is ready
        for l in T:
            if N(P[-1])+len(l['text'])>part and len(P)<full or N(P[-1])+len(l['text'])>MAX:P.append([])
            P[-1].append(l)
        for i,L in enumerate(P):
            f=f'auto-{c}{n:03d}{"abcdef"[i]}';json.dump(dict(name=f,lines=L),open(f'{R}/voice/{f}.json','w'),ensure_ascii=False,indent=0);Q.append(dict(f=f,tail=f'{c[0]}{n:03d}{"abcdef"[i]}',en=c=='wallet',tries=0))
        w.setdefault('voice_running',[]).append(n)
    # one graphics place, never two; spare() says for how long
    if g and (q:=fit(Q,H)):q.update(at=NOW.isoformat(timespec='minutes'),tries=0,gpu=1);go.append(q);A.setdefault('gpulog',[]).append(dict(at=q['at'],h=round(due(q),1)));free+=1
    while Q and len(go)<free:q=Q.pop(0);q.update(at=NOW.isoformat(timespec='minutes'),tries=0);go.append(q)
    A['jobs']=[j for j in A['jobs'] if j['f'] not in [g['f'] for g in go]]+go;save();json.dump(go,open('/tmp/go.json','w'));print('to start:',[g['f'] for g in go] or 'nothing','| waiting:',[q['f'] for q in Q])
def send():
    G=json.load(open('/tmp/go.json'));t=[g for g in G if not g['en'] and not g.get('gpu')]
    if t:ask('newcpu '+' '.join(g['f']+' '+g['tail'] for g in t))
    for g in G:
        if g.get('gpu'):ask(f"new {g['f']} {g['tail']}")
        elif g['en']:ask(f"newen {g['f']} {g['tail']}")
def due(j):
    """hours until a job can be finished: 6.6 s a letter and 40 minutes to get going; short ones need not wait for the long ones"""
    if j.get('en') or not os.path.exists(f"{R}/voice/{j['f']}.json"):return 9.5
    if j.get('gpu'):return min(9,sum(len(l['text']) for l in json.load(open(f"{R}/voice/{j['f']}.json"))['lines'])*1.7/3600+.6)
    return min(9.5,sum(len(l['text']) for l in json.load(open(f"{R}/voice/{j['f']}.json"))['lines'])*6.6/3600+.7)
def collect():
    d=[j for j in A['jobs'] if NOW-D.datetime.fromisoformat(j['at'])>D.timedelta(hours=due(j))]
    if not d:print('nothing to collect');return
    ask('fetch '+' '.join(j['f']+':'+j['tail'] for j in d))
    for j in d:j['tries']+=1
    # looked for four times and still not complete: recorded once more
    for j in [j for j in A['jobs'] if j['tries']>=4]:
        A['jobs'].remove(j)
        if not j.get('again'):A.setdefault('wait',[]).insert(0,dict(j,again=1,gpu=0))
    save()
def tidy(index):
    """jobs whose sentences are all in the store need no further look"""
    I=json.load(open(index));N=lambda t:re.sub(r'\W','',t);A['jobs']=[j for j in A['jobs'] if not all(N(l['text']) in I for l in json.load(open(f"{R}/voice/{j['f']}.json"))['lines'])];save()
if __name__=='__main__':
    a=sys.argv[1]
    if a=='reels':ask('reels')
    else:tidy(sys.argv[2]) if a=='tidy' else dict(start=start,send=send,collect=collect)[a]()
