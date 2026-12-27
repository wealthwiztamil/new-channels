exec(open('chk.py').read().split("for i,t,_ in V['us']")[0])
x,r=sf.read('out/runs/newch7/voice_en/usn_b2_s0.wav');x=trim(x,r);x,c=pauses(x,r);sf.write('a/usn_b2.wav',x,r,subtype='PCM_16')
T_=rec('ta');x,r=sf.read('a/prn_n1.wav');print(round(len(x)/r,1),hear(T_,x,r));x,r=sf.read('a/pon_k1.wav');print(round(len(x)/r,1),hear(T_,x,r))
import b2
for k in('les','prn','pon','usn','bho','egn'):d=b2.spec(k);print(k,len(d['ids']),d['dur'])
