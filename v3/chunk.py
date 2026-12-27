"""python chunk.py <build3|b3d> <key> <worker> <workers>: draws 240-frame pieces, skips finished ones"""
import sys,os,subprocess,importlib
from playwright.sync_api import sync_playwright
B=importlib.import_module(sys.argv[1]);k=sys.argv[2];w,N=int(sys.argv[3]),int(sys.argv[4]);d=B.spec(k);n=int(d['dur']*30);os.makedirs('ch',exist_ok=True)
with sync_playwright() as p:
    b,g=B.page(p,k,d)
    for c in range(0,n,240):
        if c//240%N!=w:continue
        o=f'ch/{k}_{c//240:03d}'
        if os.path.exists(o+'.mp4'):continue
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(c,min(n,c+240)):g.evaluate('seek',i/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4');print(c,flush=True)
    b.close()
