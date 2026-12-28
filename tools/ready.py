"""ready.py <channel> <n>...: brings a script to the owner's fixed frame: hook, "come, let us see", welcome (recorded logo opening), video, one closing sentence, two short last lines.
Also cuts its Short from the full script: the hook, then the part that the head line "# short: a-b,c-d" names, about 60 seconds, and "the rest is in the full video"."""
import re,sys
import lint
W=dict(fintech='This is Jeeva, welcome to Money Mastery Tamil! || Welcome to Money Mastery Tamil || logo',gtc='This is Jeeva, welcome to Galaxy Tech Corner! || Welcome to Galaxy Tech Corner || logo',wallet='This is Jeeva, welcome to Wallet and Wall Street. || Welcome to Wallet & Wall Street || logo',vazhi='வழித்தோன்றலுக்கு அன்புடன் வரவேற்கிறோம். || வழித்தோன்றலுக்கு அன்புடன் வரவேற்கிறோம் || logo',nattu='Welcome to Nattu Boltu! || Welcome to Nattu Boltu || logo',kalam='Welcome to Zero Light Tamil! || Welcome to Zero Light Tamil || logo')
SEE=dict(wallet="Come on, let's find out. || Let's Find Out || ",vazhi='வாருங்கள், பார்ப்போம். || வாருங்கள், பார்ப்போம் || ');SEE_='வாங்க, எப்படினு பாக்கலாம். || வாங்க, பாக்கலாம் || '
NEXT=dict(wallet="We'll look at the next topic in the next video. || Next Topic: Next Video ||",vazhi='அடுத்த பாடலை, அடுத்த காணொளியில் பார்ப்போம். || அடுத்த பாடல்: அடுத்த காணொளி ||');NEXT_='இதோட அடுத்த topic-ஐ, அடுத்த video-ல பாக்கலாம். || Next Topic: Next Video ||'
E1={'fintech':'பிடிச்சிருந்தா ஒரு like பண்ணிடுங்க, friends-க்கும் share பண்ணுங்க. || Like & Share பண்ணுங்க || end','kalam':'பிடிச்சிருந்தா ஒரு like பண்ணிடுங்க, friends-க்கும் share பண்ணுங்க. || Like & Share || end','wallet':'Like this video, and share it with a friend. || Like & Share || end','vazhi':'பிடித்திருந்தால் விருப்பம் தெரிவியுங்கள், பகிருங்கள். || விருப்பம் · பகிர்வு || end'};E1_='Like பண்ணுங்க, share பண்ணுங்க. இதை save பண்ணி வச்சுக்கோங்க, future-ல use ஆகும். || Like, Share, Save || end'
E2=dict(wallet='Tell me what you want next in the comments, and subscribe. Thank you! || Comment & Subscribe || end',vazhi='அடுத்து எந்தப் பாடல் வேண்டும் என்று எழுதுங்கள். வழித்தோன்றலில் இணைந்திருங்கள். நன்றி. || வழித்தோன்றல் · நன்றி || end');E2_='Next என்ன video வேணும்னு comment பண்ணுங்க. Subscribe பண்ணிக்கோங்க. Thank you! || Comment & Subscribe || end'
DROP=r'subscribe and follow|^subscribe|வழித்தோன்றலைப் பின்தொடருங்கள்|வழித்தோன்றலுக்கு வரவேற்|welcome to |^next time|^அடுத்த (video|வீடியோ)|^இதோட அடுத்த topic|like பண்ணுங்க|like பண்ணிடுங்க|next என்ன video|hit like|we.ll look at the next topic|like this video|tell me what you want next'
def make(c,n):
    import os;f=os.path.abspath(__file__).rsplit('/tools/',1)[0]+f'/scripts/{c}/{n:03d}.txt';L=[l.rstrip('\n') for l in open(f,encoding='utf8')]
    H=[l for l in L if l.startswith('#') and not l.startswith('# cuts')];B=[];
    for l in L:
        if l.startswith('#') or not l.strip():continue
        if l[0]=='[':B.append([l])
        else:B[-1].append(l) if B else 0
    say=lambda l:l.split('||')[0].strip()
    num=[];k=0   # the old line numbers, for "# short"
    for b in B:
        for i,l in enumerate(b):
            if i and l!='(gap)':k+=1;num.append((k,l))
    old=dict(num);isw=lambda l:l!='(gap)' and re.search(r'welcome to |வழித்தோன்றலுக்கு (அன்புடன் )?வரவேற்',say(l),re.I)
    # opening
    h=B[0];w=next((i for i,l in enumerate(h) if i and isw(l)),None)
    if w is None:raise SystemExit(f'{c} {n}: no welcome in the first scene')
    hook=h[1:w];part=re.sub(r'\s*வழித்தோன்றலுக்கு (அன்புடன் )?வரவேற்கிறோம்\.?','',say(h[w])) if c=='vazhi' else ''
    if part and len(part)>12:hook.append(part+' || '+part.rstrip('.')[:60]+' || ')
    rest=[l for l in h[w+1:]]
    if not re.search(r"பாக்கலாம்|பார்ப்போம்|find out|let's look",say(hook[-1]) if hook else '',re.I):hook.append(SEE.get(c,SEE_))
    B[0]=[h[0]]+hook+[W[c]]+rest
    for b in B[1:]:b[1:]=[l for l in b[1:] if l=='(gap)' or not re.search(DROP,say(l),re.I)]
    B=[b for b in B if [l for l in b[1:] if l!='(gap)'] and not re.match(r'\[(End|முடிவு) \|',b[0])]
    t=B[-1]
    while t[-1]=='(gap)':t.pop()
    q=t.pop() if '?' in t[-1] or 'omment' in t[-1] or 'கருத்து' in t[-1] else None   # his question to the viewer stays the last thing
    t.append(NEXT.get(c,NEXT_));q and t.append(q)
    B.append(['[முடிவு | lamp beside the palm leaf, buttons appear one by one]' if c=='vazhi' else '[End | finger presses like, share, comment, subscribe one by one]',E1.get(c,E1_),E2.get(c,E2_)])
    # the Short
    m=next((x.split(':',1)[1] for x in H if x.startswith('# short:')),'');cut=None
    if m.strip():
        R=[tuple(map(int,(p.split('-')*2)[:2])) for p in m.replace(' ','').split(',') if p]
        head=[l for l in hook if not re.search(r"^(வாங்க|வாருங்கள்|come on)",say(l),re.I)][:4];body=[old[i] for a,b in R[1:] for i in range(a,b+1) if i in old] if len(R)>1 else [old[i] for i in range(R[0][0],R[0][1]+1) if i in old]
        body=[l for l in body if not re.search(DROP,say(l),re.I) and l not in head];rate=dict(vazhi=5.2,wallet=4.3).get(c,6.0);sec=lambda l:lint.syl(say(l))/rate+.45;tot=sum(map(sec,head));keep=[]
        last=(R[1:] or R)[-1][1];more=[old[i] for i in range(last+1,last+12) if i in old and not re.search(DROP,say(old[i]),re.I) and not isw(old[i])]
        for l in body+more:
            if tot+sec(l)>58:break
            keep.append(l);tot+=sec(l)
        title=next(x for x in H if x.startswith('# title:'))[8:].split('|')[0].strip();nm=dict(fintech='Money Mastery Tamil',gtc='Galaxy Tech Corner',nattu='Nattu Boltu',kalam='Zero Light Tamil').get(c)
        end=('The rest is in the full video, on our YouTube channel, Wallet and Wall Street. || Full Video: Wallet & Wall Street || fullvid','Like it, share it, and save it for later. || Like, Share, Save || end') if c=='wallet' else ('முழுக் காணொளி, வழித்தோன்றல் தளத்தில் இருக்கிறது. வந்து பாருங்கள். || முழுக் காணொளி: வழித்தோன்றல் || fullvid','விருப்பம் தெரிவியுங்கள், நண்பர்களுடன் பகிருங்கள். || விருப்பம் · பகிர்வு || end') if c=='vazhi' else (f'அது full video-ல இருக்கு. நம்ம YouTube channel, {nm}-ல போய் பாருங்க! || முழு வீடியோ: {nm} || fullvid','Like பண்ணுங்க, share பண்ணுங்க, save பண்ணி வச்சுக்கோங்க. || Like, Share, Save || end')
        if c in('fintech','gtc','nattu','kalam'):end=(f'இதோட மீதி, full video-ல இருக்கு. நம்ம YouTube channel, {nm}-ல போய் பாருங்க! || முழு வீடியோ: {nm} || fullvid',end[1])
        where={};
        for b in B:
            for l in b[1:]:where.setdefault(l,b[0])
        o=[f'# title: {title} #Shorts' if c!='vazhi' else f'# title: {title}',f'# full: {c}/{n:03d}'];last=''
        for l in head+keep:
            s=where.get(l,B[0][0])
            if s!=last:o.append(s);last=s
            o.append(l)
        o+=['[முடிவு | the full video itself: thumbnail, title, channel logo, a finger opens it]' if c=='vazhi' else '[End | the full video itself: thumbnail, title, channel logo, a finger opens it; then like, share, save]',*end];cut=f.replace(f'/{c}/{n:03d}',f'/cuts/{c}{n:03d}');open(cut,'w',encoding='utf8').write('\n'.join(o)+'\n')
    H=[x for x in H]+([f'# cuts: cuts/{c}{n:03d}.txt'] if cut else [])
    open(f,'w',encoding='utf8').write('\n'.join(H)+'\n'+'\n'.join('\n'.join(b) for b in B)+'\n');return bool(cut)
if __name__=='__main__':
    for n in sys.argv[2:]:print(sys.argv[1],n,'short' if make(sys.argv[1],int(n)) else 'full only')
