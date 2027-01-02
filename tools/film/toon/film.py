# film.py f [durations.json]: draws film f with two workers -> out/f.mp4 (no sound) and out/f.json (moments for the sound)
import sys,base64,json,subprocess,os,time
from multiprocessing import Process
from playwright.sync_api import sync_playwright
A=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'];f=sys.argv[1];os.makedirs('out',exist_ok=True)
X=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
def work(k,n):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A);g=b.new_page()
        if X:g.add_init_script(f"window.DUR={json.dumps(X['d'])};window.ENV={json.dumps(X['e'])}")
        g.goto(f'file:///home/claude/toon/run.html?f={f}');g.wait_for_function('window.ok',timeout=90000);N=g.evaluate('total()');a,z=N*k//n,N*(k+1)//n
        q=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','24','-i','-','-vf','scale=1080:1920:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast',f'out/{f}_{k}.tmp.mp4'],stdin=subprocess.PIPE);t=time.time()
        for i in range(a,z):q.stdin.write(base64.b64decode(g.evaluate(f'(to({i}),jpg())').split(',')[1]))
        q.stdin.close();q.wait();os.rename(f'out/{f}_{k}.tmp.mp4',f'out/{f}_{k}.mp4');print(k,z-a,round(time.time()-t))
        if k==n-1:json.dump(g.evaluate('info()'),open(f'out/{f}.json','w'))
        b.close()
if __name__=='__main__':
    n=2;P=[Process(target=work,args=(k,n)) for k in range(n)];[p.start() for p in P];[p.join() for p in P]
    open(f'out/{f}.txt','w').write(''.join(f"file '{f}_{k}.mp4'\n" for k in range(n)));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',f'out/{f}.txt','-c','copy',f'out/{f}.mp4'],check=True);print('done',f)
