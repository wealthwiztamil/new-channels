"""hear.py <folder> <lines.json>: a speech reader (whisper) writes down what it hears in every wav, so that wrong words are found without ears -> heard.txt"""
import sys,glob,json,re,difflib,wave
from faster_whisper import WhisperModel
L={l['id']:l['text'] for l in json.load(open(sys.argv[2]))['lines']}
import time,numpy as np
for k in range(8):
    try:m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8');break
    except Exception as e:print('waiting',type(e).__name__,flush=True);time.sleep(80)
o=open(sys.argv[1]+'/heard.txt','w');c=lambda s:re.sub(r'[^\u0b80-\u0bffa-z0-9]','',s.lower())
for f in sorted(glob.glob(sys.argv[1]+'/*.wav')):
    i=f.rsplit('_',1)[1][:-4];w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;q=w.getframerate();a=np.interp(np.arange(0,len(a),q/16000),np.arange(len(a)),a).astype(np.float32);S,_=m.transcribe(a,language='ta',beam_size=3);S=list(S);t=' '.join(s.text.strip() for s in S);w=wave.open(f);d=w.getnframes()/w.getframerate();r=difflib.SequenceMatcher(None,c(L.get(i.split('t')[0],'')),c(t)).ratio();x=f"{f.split('/')[-1]} {d:.1f}s {r:.2f} | {t}";print(x,flush=True);o.write(x+'\n')
