"""python build3.py stills <key> [t...] | video <key> part parts | spec <key>"""
import sys,os,json,wave,subprocess,time,re,glob
from scripts3 import V,syl
from playwright.sync_api import sync_playwright
GAP=(.1,.24)
SKIP={'post_f4'}
def spec(k):
    L=[l for l in V[k] if f'{k}_{l[0]}' not in SKIP];T={};ln={};t=.25;p=None
    for i,s,_ in L:
        if p:t+=GAP[p!=i[0]]
        p=i[0];T[i]=round(t,3);f=f'a/{k}_{i}.wav'
        if os.path.exists(f):w=wave.open(f);d=w.getnframes()/w.getframerate()
        else:d=(len(s)/15.5 if k=='us' else syl(s)/6.6)
        ln[i]=round(d,3);t+=d
    pics=sorted({os.path.basename(x)[:-4] for x in glob.glob('em/*.png')})
    src=open(f'{k}3.js' if k!='eng' else '../three/eng.js').read();pics=[x for x in pics if x in src]
    return dict(T=T,len=ln,ids=[l[0] for l in L],say={i:s for i,s,_ in L},cap={i:c for i,_,c in L},dur=round(t+{'pre':6,'post':6.9,'us':5.5,'hole':5.5,'eng':3.5}[k],2),pics=pics)
def page(p,k,d):
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1080,height=1920) if k=='eng' else dict(width=1920,height=1080))
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('E',str(e)[:500]))
    g.goto('http://localhost:8765/'+('eng.html' if k=='eng' else 'film3.html#'+k));g.evaluate('d=>init(d)',d);return b,g
if __name__=='__main__':
    m,k=sys.argv[1:3];d=spec(k)
    with sync_playwright() as p:
        b,g=page(p,k,d)
        if m=='stills':
            a=sys.argv[3:];ts=[]
            for x in a:
                if ':' in x:i,f=x.split(':');ts.append(d['T'][i]+d['len'][i]*float(f))
                else:ts.append(float(x))
            ts=ts or [d['T'][i]+d['len'][i]*.88 for i in d['ids']]
            for f in glob.glob(f'st/{k}_*.jpg'):os.remove(f)
            os.makedirs('st',exist_ok=True);t0=time.time()
            for j,t in enumerate(ts):g.evaluate('seek',t);g.screenshot(path=f'st/{k}_{j:02d}.jpg',type='jpeg',quality=88)
            print(d['dur'],'per frame',round((time.time()-t0)/len(ts),3))
            c=8 if k=='eng' else 4;subprocess.run(f"ffmpeg -v error -y -framerate 1 -i st/{k}_%02d.jpg -vf scale={300 if k=='eng' else 600}:-2,tile={c}x{-(-len(ts)//c)} -frames:v 1 st_{k}.jpg",shell=True)
        elif m=='fx':
            d['fx']=g.evaluate('sounds()');json.dump(d,open(f'spec_{k}.json','w'),ensure_ascii=False);print(d['dur'],len(d['fx']))
        else:
            q,N=int(sys.argv[3]),int(sys.argv[4]);n=int(d['dur']*30);x,y=(q,n) if N==0 else (n*q//N,n*(q+1)//N);o=f'p_{k}_{q}'
            f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(x,y):
                g.evaluate('seek',i/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
                if i%300==0:print(i,flush=True)
            f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4')
        b.close()
