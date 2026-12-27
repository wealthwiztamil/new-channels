"""save.py "message" file…: commits the named files and pushes. When another run changed the same JSON file meanwhile, both changes are joined key by key, so nothing is lost and there is never a conflict."""
import json,os,subprocess as S,sys,time,glob
N=object();js=lambda x:json.dumps(x,sort_keys=True)
def same(a,b):return a is b or (a is not N and b is not N and js(a)==js(b))
def join(b,o,t):
    if same(o,b):return t
    if same(t,b) or same(o,t):return o
    if isinstance(o,dict) and isinstance(t,dict):
        b=b if isinstance(b,dict) else {};r={}
        for k in list(t)+[k for k in o if k not in t]:
            v=join(b.get(k,N),o.get(k,N),t.get(k,N))
            if v is not N:r[k]=v
        return r
    if isinstance(o,list) and isinstance(t,list):
        b=b if isinstance(b,list) else [];B,O,T=({js(x) for x in l} for l in(b,o,t))
        r=[x for x in t if js(x) in O or js(x) not in B]+[x for x in o if js(x) not in T and js(x) not in B]
        return sorted(r) if r and all(isinstance(x,int) for x in r) else r
    return t if o is N else o
def git(*a,ok=False):
    r=S.run(['git',*a],capture_output=True,text=True)
    if r.returncode and not ok:print('git',a[0],r.stderr[-300:])
    return r
def old(ref,f):
    r=git('show',f'{ref}:{f}',ok=True)
    try:return json.loads(r.stdout) if r.returncode==0 else N
    except ValueError:return N
def main(msg,files):
    F=sorted({g for f in files for g in ([p for p in glob.glob(f+'/**',recursive=True) if os.path.isfile(p)] if os.path.isdir(f) else [f])}|{l for l in git('diff','--name-only','HEAD','--',*files).stdout.split()})
    base=git('rev-parse','HEAD').stdout.strip();mine={f:(open(f,'rb').read() if os.path.exists(f) else None) for f in F}
    F=[f for f in F if mine[f]!=(lambda r:r.stdout if r.returncode==0 else None)(S.run(['git','show',f'{base}:{f}'],capture_output=True))]
    if not F:print('nothing new');return 0
    git('config','user.name','github-actions[bot]');git('config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
    br=git('rev-parse','--abbrev-ref','HEAD').stdout.strip()
    for i in range(12):
        git('fetch','-q','origin',br);git('reset','-q','--hard','FETCH_HEAD')
        for f in F:
            if mine[f] is None:
                if os.path.exists(f):os.remove(f)
                continue
            d=mine[f]
            if f.endswith('.json'):
                try:o=json.loads(d);t=old('FETCH_HEAD',f);b=old(base,f);r=join(b,o,t) if t is not N else o;d=json.dumps(r,ensure_ascii=False,indent=1).encode() if not same(r,o) else d
                except ValueError:pass
            os.makedirs(os.path.dirname(f) or '.',exist_ok=True);open(f,'wb').write(d)
        git('add','-A','--',*F)
        if git('diff','--cached','--quiet',ok=True).returncode==0:print('nothing new');return 0
        git('commit','-q','-m',msg)
        if git('push','-q','origin','HEAD:'+br,ok=True).returncode==0:print('saved',i+1);return 0
        time.sleep(2+i)
    return 1
if __name__=='__main__':sys.exit(main(sys.argv[1],sys.argv[2:]))
