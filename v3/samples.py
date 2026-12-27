"""samples of 27 Dec: which ready voice lines each sample uses"""
import json,os,shutil
A='/home/claude/v3/a/';F='/home/claude/new-channels/work/fintech001/voice/'
def fin(M):
    S={x['id'][-3:]:x['text'] for x in json.load(open('/home/claude/new-channels/voice/fintech-001.json'))['lines']};S['004']='திஸ் இஸ் ஜீவா, வெல்கம் டு மணி மாஸ்டரி தமிழ்!'
    return [(i,S[n],F+f'fintech001_{n}.wav') for i,n in M]
T=('t1','title')
LOGO=dict(mx1='fintech',gx1='gtc',wx1='wallet',vr1='vazhi',nr1='nattu',zx1='kalam')
PAUSE={('mx2','a2'):.9,('mx2','d2'):.7,('mx2','c1'):.6,('gt1','c1'):1,('gt1','c2'):.8,('gt1','c3'):.8,('gt1','c4'):.8,('gt1','c5'):.8,('nb1','c0'):1,('nb2','c0'):1,('nb1','c2'):.8,('nb1','d1'):.8,('nb1','e1'):.8,('nb2','c1'):.7,('nb2','d1'):.7,('nb2','e1'):.7,('vz1','d1'):1,('vz1','d2'):.8,('vz1','d3'):.8,('vz1','d4'):.8}
def old(V,k,M):
    M=list(M);S={'title':' '};S.update({i:s for i,s,_ in V[k]});return [(i,S[n].replace('|',' ').replace('  ',' '),A+(f'{k}_{n}.wav' if n!='title' else 'title.wav')) for i,n in M]
def make(V):
    K='/home/claude/new-channels/work/samples2/'
    J={x['id']:x['text'] for f in('samples-v2','samples-v5','samples-v6') for x in json.load(open(f'/home/claude/new-channels/voice/{f}.json'))['lines']}
    nw=lambda i,n:(i,J[n],K+n+'.wav')
    fo=lambda i,n:fin([(i,n)])[0]
    O=dict(
     mx1=[nw('a1','mm_a1'),nw('a2','mm_a2'),nw('a3','mm_a3'),('l0',' ',A+'logo0.wav'),fo('b1','005'),fo('c1','011'),fo('c2','012'),fo('c3','013'),nw('d1','mm_d1'),nw('d2','mm_d2'),fo('d3','045'),nw('e1','mm_e1'),fo('e2','047'),nw('e3','mm_e3'),nw('e4','mm_e4'),nw('e5','mm_e5'),nw('f1','mm_f1'),nw('f2','mm_f2'),nw('f3','mm_f3'),nw('f4','mm_f4'),fo('g1','052'),fo('g2','053'),('h1','நீங்க எந்த எக்ஸாம் எழுதப் போறீங்க? ஃபைவ், ஃபிஃப்டீன், எய்ட், ஒரு நம்பரை மட்டும் கமெண்ட் பண்ணுங்க. சப்ஸ்கிரைப் பண்ண மறக்காதீங்க. தேங்க் யூ!','/home/claude/v3/logo/end_now.wav')],
     ox1=[('h1','நீங்க எந்த எக்ஸாம் எழுதப் போறீங்க? ஃபைவ், ஃபிஃப்டீன், எய்ட், ஒரு நம்பரை மட்டும் கமெண்ட் பண்ணுங்க. சப்ஸ்கிரைப் பண்ண மறக்காதீங்க. தேங்க் யூ!','/home/claude/v3/logo/end_now.wav')],
     mx2=[nw('a1','mm_d2'),fo('a2','045'),nw('b1','mm_e1'),fo('b2','047'),nw('b3','mm_e3'),nw('b4','mm_e4'),nw('b5','mm_e5'),fo('d1','052'),fo('d2','053'),nw('e1','mm_f1'),nw('e2','mm_f4'),nw('c1','mm_s1'),nw('c2','mm_s2'),old(V,'una',[('c3','f2')])[0]],
     mx3=[nw('a1','mm_t1'),fo('a2','014'),fo('a3','015'),fo('b1','011'),nw('c1','mm_t2'),nw('c2','mm_s2')],
     mm1=fin([('a1','001'),('a2','002'),('a4','004'),('b1','005'),('c1','011'),('c2','012'),('c3','013'),('d1','043'),('d2','044'),('d3','045'),('e1','046'),('e2','047'),('e3','048'),('f1','049'),('f2','050'),('f3','051'),('g1','052'),('g2','108')]),
     mm2=fin([('a1','001'),('a2','002'),('b0','044'),('b1','046'),('b2','047'),('b3','048'),('c1','049'),('c2','050'),('c3','051'),('d1','108')]),
     gt1=old(V,'una',[('a1','a1'),T]+[(x,x) for x in('b1','b2','b3','b4','b5','c1','c2','c3','c4','c5','c6','d1','d2','e1','e3','f2')]),
     gt2=old(V,'una',[('a1','a1'),('b1','b2'),('b2','b3'),('b3','b4'),('c1','d1'),('c2','d2'),('d1','f2')]),
     wl1=old(V,'usn',[('a1','q1'),('a2','q2'),('a3','a0'),('b1','e2'),('c1','f1'),('c2','f2'),('d1','g1'),('d2','g2'),('e1','h1'),('e2','h2'),('e3','h3'),('f1','l2')]),
     wl2=old(V,'usn',[('a1','q1'),('a2','q2'),('a3','q3'),('b1','h1'),('b2','h2'),('c1','l2')]),
     nb1=old(V,'enr',[(x,x) for x in('a1','a2','b1','b2','c0','c1','c2','d1','e1','f1','g1')])+old(V,'una',[('h1','f2')]),
     nr1=[(i,)+old(V,'enr',[(i,i)])[0][1:] if i not in('c0','g1') else nw(i,'nb_'+i) for i in('a1','a2','b1','b2','c0','c1','c2','d1','e1','f1','g1')]+old(V,'una',[('h1','f2')]),
     nb2=old(V,'enr',[(x,x) for x in('a1','c0','c1','d1','e1','f1')])+old(V,'una',[('g1','f2')]),
     zl1=old(V,'bho',[('a1','a1'),('a2','a2'),T,('c1','c1'),('c2','c2'),('c3','c3'),('e1','e2'),('f1','f1'),('f2','f2'),('f4','f4'),('f5','f5'),('h2','h2')]),
     vz1=old(V,'vaz',[('a1','a1'),T]+[(x,x) for x in('b1','b2','b3','b4','c1','c2','c3','c4','d1','d2','d3','d4','d5','e1','e2','e3')]),
     vz2=old(V,'vaz',[('a1','a1'),('b1','b4'),('c1','c1'),('c2','c2'),('c3','c3'),('d1','e3')]))
    for k,L in O.items():
        for i,s,f in L:
            t=A+f'{k}_{i}.wav'
            if os.path.exists(f) and not os.path.exists(t):shutil.copy(f,t)
        mk={}
        for i,s,f in L:
            b=os.path.basename(f)[:-4]
            if b.startswith('fintech') or '_' not in b:continue
            q,w=b.split('_');p=f'/home/claude/v3/mk_{q}.json'
            if os.path.exists(p):
                m=json.load(open(p))
                if w in m:mk[i]=m[w]
        if mk:json.dump(mk,open(f'/home/claude/v3/mk_{k}.json','w'),ensure_ascii=False)
        V[k]=[(i,s,'') for i,s,_ in L]
