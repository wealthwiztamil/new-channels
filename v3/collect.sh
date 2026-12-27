# after the ONE GitHub run "fetch newch7 newch8:b newch9:c"
cd /home/claude/tamil-shorts && git fetch -q origin +new-channels-out:refs/remotes/origin/new-channels-out && rm -rf /tmp/o && mkdir /tmp/o && git archive origin/new-channels-out | tar -x -C /tmp/o && cp -r /tmp/o/runs/* /home/claude/v3/out/runs/
cd /home/claude/v3; ls out/runs/newch{7,8,9}/voice* | grep -c wav
python3 ta.py les prm pom bho egn prn pon
python3 - <<'P'
import scripts3 as S,smon,shutil,os
new={i for i,_ in smon.NEW}
for k,o in(('prn','prm'),('pon','pom')):
    for i,_,_ in S.V[k]:
        if f'{k}_{i}' not in new:
            if os.path.exists(f'a/{o}_{i}.wav'):shutil.copy(f'a/{o}_{i}.wav',f'a/{k}_{i}.wav')
            else:print('MISSING',k,i)
for k in('les','bho','egn','prn','pon','usn'):print(k,'missing',[i for i,_,_ in S.V[k] if not os.path.exists(f'a/{k}_{i}.wav')])
P
