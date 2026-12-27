"""chunk2.py <key> <worker> <workers>: draws 600-frame pieces with the fast engine, skips finished ones"""
import sys,os,subprocess
from playwright.sync_api import sync_playwright
import b2
k=sys.argv[1];w,N=int(sys.argv[2]),int(sys.argv[3]);d=b2.spec(k);n=min(int(d["dur"]*30),int(__import__("os").environ["MAXF"]));os.makedirs('ch',exist_ok=True)
with sync_playwright() as p:
    b,g=b2.page(p,k,d)
    for c in range(0,n,600):
        if c//600%N!=w:continue
        o=f'ch/{k}_{c//600:03d}'
        if os.path.exists(o+'.mp4'):continue
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(c,min(n,c+600)):f.stdin.write(b2.shot(g,i/30))
        f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4');print(c,flush=True)
    b.close()
