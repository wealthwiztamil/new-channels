"""openvoice.py maya|svara <lines.json> <out> [voices]: ready-made open voices (Apache-2.0), never the owner's. Runs on a free runner without a graphics card."""
import sys,json,os,time,subprocess,re,traceback
import numpy as np,soundfile as sf
kind,src,out=sys.argv[1:4];J=json.load(open(src));V=sys.argv[4:] or J['voices'];os.makedirs(out,exist_ok=True);T0=time.time();LIMIT=float(os.environ.get('LIMIT','300'))*60
PART=os.environ.get('PART','')   # voice:part:parts:seed
SEED=None
if PART:
    a,b_,c_,d_=PART.split(':');V=[a];J['lines']=J['lines'][int(b_)::int(c_)];SEED=int(d_)
    for l in J['lines']:l['id']+=f't{SEED}'
def save(v,l,w,sr,t):
    w=np.asarray(w,np.float32).squeeze();sf.write(f"{out}/{kind}_{v.replace(' ','').replace('(','-').replace(')','')}_{l['id']}.wav",w,sr);print(kind,v,l['id'],round(len(w)/sr,2),'s in',round(time.time()-t,1),flush=True)
if kind=='maya':
    import torch,types,contextlib
    class Ev:
        def __init__(s,*a,**k):pass
        def record(s,*a,**k):pass
        def wait(s,*a,**k):pass
        def synchronize(s):pass
        def query(s):return True
        def elapsed_time(s,o):return 0.
        def wait_stream(s,o):pass
        def record_event(s,e=None):return Ev()
        def wait_event(s,e):pass
    torch.Tensor.pin_memory=lambda s,*a,**k:s;C=torch.cuda;C.Event=C.Stream=Ev;C.stream=lambda s:contextlib.nullcontext()
    for f in('synchronize','empty_cache','set_device','reset_peak_memory_stats','ipc_collect','manual_seed','manual_seed_all'):setattr(C,f,lambda *a,**k:None)
    for f in('memory_allocated','max_memory_allocated','memory_reserved','max_memory_reserved','current_device'):setattr(C,f,lambda *a,**k:0)
    C.current_stream=C.default_stream=lambda *a,**k:Ev();C.mem_get_info=lambda *a,**k:(12<<30,14<<30);C.is_bf16_supported=lambda *a,**k:True
    from maya3 import Maya3TTS
    import inspect;print(inspect.signature(Maya3TTS.from_pretrained))
    try:E=Maya3TTS.from_pretrained('maya-research/maya2-native',max_seats=1,device='cpu')
    except TypeError:E=Maya3TTS.from_pretrained('maya-research/maya2-native',max_seats=1)
    say=lambda v,x:(E.generate(x,lang=J.get('lang','ta'),voice=v,normalize=True,**({'seed':SEED} if SEED else {})),24000)
else:
    import torch
    from optimum.intel import OVModelForCausalLM
    from transformers import AutoTokenizer
    from snac import SNAC
    m='kenpath/svara-tts-v1-openvino-int4';M=OVModelForCausalLM.from_pretrained(m,device='CPU');K=AutoTokenizer.from_pretrained(m);S=SNAC.from_pretrained('hubertsiuzdak/snac_24khz').eval()
    def say(v,x):
        ids=[128000,128259,156939]+K.encode(f'{v}: {x}',add_special_tokens=False)+[128260,128009,128261,128257];i=torch.tensor([ids]);g=M.generate(i,attention_mask=torch.ones_like(i),max_new_tokens=1800,do_sample=True,temperature=.6,top_p=.9,repetition_penalty=1.1,eos_token_id=128258,pad_token_id=128263)[0][len(ids):].tolist()
        a=[q-128266 for q in g if 128266<=q<128266+7*4096];a=a[:len(a)//7*7];c=[[],[],[]]
        for k in range(0,len(a),7):
            f=[a[k+j]-4096*j for j in range(7)]
            if min(f)<0 or max(f)>4095:continue
            c[0].append(f[0]);c[1]+=[f[1],f[4]];c[2]+=[f[2],f[3],f[5],f[6]]
        with torch.inference_mode():return S.decode([torch.tensor([q]) for q in c]).numpy(),24000
for v in V:
    for l in J['lines']:
        if time.time()-T0>LIMIT:print('time is over');sys.exit()
        t=time.time()
        try:w,sr=say(v,l['text']);save(v,l,w,sr,t)
        except Exception:traceback.print_exc()
