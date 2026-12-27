"""spoken.py: the spoken part of every script the way people really say it (owner, 27 Dec 21:10): பாக்கலாம், not பார்க்கலாம். Vazhithondral stays written Tamil, Wallet is English.
python3 tools/spoken.py   changes the scripts and prints how many lines"""
import glob,os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=[(r'பார்க்க',r'பாக்க'),(r'பார்த்த',r'பாத்த'),(r'பார்ப்ப',r'பாப்ப'),(r'(?<![\u0b80-\u0bff])இருக்கிற',r'இருக்குற'),(r'(?<![\u0b80-\u0bff])சேர்க்கிற',r'சேக்குற'),(r'(?<![\u0b80-\u0bff])கேட்கிற',r'கேக்குற'),(r'(?<![\u0b80-\u0bff])கேட்க',r'கேக்க')]
def spoken(t):
    for a,b in P:t=re.sub(a,b,t)
    return t
if __name__=='__main__':
    n=0
    for f in sorted(glob.glob(R+'/scripts/*/*.txt')):
        if '/vazhi' in f or '/wallet' in f:continue
        o=[]
        for l in open(f,encoding='utf-8').read().split('\n'):
            s=l.strip()
            if s and s[0] not in '#[(' and not re.match(r'[a-z]+:',s):p=l.split('||',1);q=spoken(p[0]);n+=q!=p[0];l=q+('||'+p[1] if len(p)>1 else '')
            o.append(l)
        open(f,'w',encoding='utf-8').write('\n'.join(o))
    print(n,'lines')
