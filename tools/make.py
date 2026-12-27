"""make.py <channel/number> [workers]: picture + sound -> work/<id>/<id>.mp4. Finished pieces are kept, so it can go on after a stop."""
import sys,os,subprocess
import render as V,sound
k=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else os.cpu_count();P=V.plan(k);d=P['dir'];N=int(P['dur']*30);sound.mix(k);C=900;H=os.path.dirname(os.path.abspath(__file__));todo=[(a,min(N,a+C),f'{d}/p{a//C:03d}.mp4') for a in range(0,N,C)];run=[];q=[x for x in todo if not os.path.exists(x[2])]
while q or run:
    while q and len(run)<n:a,b,o=q.pop(0);run.append(subprocess.Popen([sys.executable,H+'/render.py',k,str(a),str(b),o]))
    p=run.pop(0)
    if p.wait():sys.exit('piece failed')
open(d+'/list.txt','w').write(''.join(f"file '{o}'\n" for *_,o in todo))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',d+'/list.txt','-i',f"{d}/{P['id']}.wav",'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f"{d}/{P['id']}.mp4"],check=True)
print('done',f"{d}/{P['id']}.mp4")
