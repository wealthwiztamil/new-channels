"""ears.py: turns what the owner says or types (Tamil, Tanglish, English) into an order.
hear(file) -> words (faster-whisper, free, on this machine) · understand(words) -> (order for bot.do, question to confirm or '') or None"""
import re,sys
import control as K
SAY=dict(fintech='money mastery|mastery|மணி ?மா|மனி ?மா|மாஸ்டரி|மாஸ்டர்|மேஸ்ட்ரி|மணிமே',gtc='galaxy|gtc|கேலக்ஸி|கேலக்சி|காலக்ஸி|கேலாக்ஸி',wallet='wallet|wall ?street|வாலட்|வாலெட்|வேலட்|வால் ?ஸ்ட்ரீ',vazhi='vazh|வழித்|வழி ?தோ|வளித்',nattu='nattu|natu|bolt|நட்டு|நாட்டு|நட்டூ|நெட்டு|போல்ட|போல்டு|போட்டு சேன',kalam='zero|light|ஜீரோ|சீரோ|ஸீரோ|லைட்')
NUM={'ஒரு':1,'ஒன்':1,'one':1,'oru':1,'ரெண்டு':2,'இரண்டு':2,'two':2,'rendu':2,'மூணு':3,'மூன்று':3,'three':3,'moonu':3,'நாலு':4,'நான்கு':4,'four':4,'naalu':4,'அஞ்சு':5,'ஐந்து':5,'five':5,'anju':5,'ஆறு':6,'six':6,'aaru':6,'ஏழு':7,'seven':7,'எட்டு':8,'eight':8,'ettu':8,'ஒன்பது':9,'nine':9,'பத்து':10,'ten':10,'pathu':10,'பதினொ':11,'eleven':11,'பன்னி':12,'பன்னெ':12,'twelve':12}
def digits(t):
    for w,n in sorted(NUM.items(),key=lambda x:-len(x[0])):t=re.sub(r'(?<!\S)'+w+r'(?=\s|மணி|நாள்|வார|$)'+('|(?<!\\S)'+w+r'\S*' if len(w)>4 and w[0]>'z' else ''),f' {n} ',t)
    return t
def channel(t):
    names={c['id']:SAY.get(c['id'],'')+('|' if SAY.get(c['id']) else '')+re.escape(c['name'].lower()) for c in K.CH};return [k for k,p in names.items() if re.search(p,t)]
def when(t):
    m=re.search(r'(?<!\d)(\d{1,2})\s*(?:[:.]\s*(\d{2}))?\s*(am|pm|a\.m|p\.m)?\s*(மணி|mani|o.?clock)?',t)
    if not m or not (m[2] or m[3] or m[4] or re.search('நேரம்|டைம்|time|neram',t)):return None
    h,n=int(m[1]),int(m[2] or 0)
    if not n and re.search('அரை|மணிக்கு அரை|arai|thirty|முப்பது',t):n=30
    pm=(m[3] or '').startswith('p') or bool(re.search('மாலை|சாயங்கால|சாயந்திர|மதிய|இரவு|ராத்திரி|நைட்|ஈவ்னிங்|evening|night|afternoon|malai|iravu',t));am=(m[3] or '').startswith('a') or bool(re.search('காலை|காலைல|மார்னிங்|morning|kaalai|kalai',t))
    if h>23 or n>59:return None
    if h<=12 and pm:h=h%12+12
    elif h<=12 and am:h=h%12
    elif h<=12:return None      # morning or evening not said: ask, do not guess
    return f'{h:02d}:{n:02d}'
def clock12(x):h,m=map(int,x.split(':'));return f"{h%12 or 12}{':%02d'%m if m else ''} {'AM' if h<12 else 'PM'}"
def understand(w):
    t=' '.join(w.lower().split());C=channel(t);d=digits(t);has=lambda p:bool(re.search(p,t));c=C[0] if len(C)==1 else None
    stop=has('நிறுத்|நிருத்|நிறுத|நிருத|நிறுட்|நிப்பாட்|ஸ்டாப்|பாஸ் பண்ண|பாஸ் பண்ணு|\\bstop|\\bpause|niruth|nippat');go=has('ஆரம்பி|ஸ்டார்ட்|மறுபடி ஓட|\\bstart|\\bresume|aarambi|arambi');no=has('வேண்டாம்|வேணாம்|கூடாது|vendam|venam|\\bdon.?t|\\bnot\\b')
    if stop and go:return None
    if (stop or go) and no:return None      # "do not stop": too easy to get wrong, so it becomes a note
    if stop:
        if not c:return ('p?','')
        m=re.search(r'(\d+)\s*(நாள்|நாளை|day|naal)',d);k=int(m[1]) if m else 7*int((re.search(r'(\d+)\s*(வார|week|vaar)',d) or [0,0])[1]);return (f'p:{c}'+(f':{k}' if 0<k<=60 else ''),f"{K.BY[c]['name']}-ஐ {f'{k} நாள் ' if 0<k<=60 else ''}நிறுத்தணுமா?")
    if go:return (f'r:{c}',f"{K.BY[c]['name']}-ஐ திரும்ப ஆரம்பிக்கணுமா?") if c else ('r?','')
    if has('நேரம்|நேரத்த|டைம்|\\btime|neram|மணிக்கு|manikku|\\b(am|pm)\\b') and not no:
        x=when(d);s='short' if has('short|reel|ஷார்ட்|ரீல்') and c and K.times(c)[1] else 'long'
        if c and x and not(s=='short' and len(K.times(c)[1])>1):return (f'set:{c}:{s}:{x}',f"{K.BY[c]['name']} {'Short' if s=='short' else 'Full video'} நேரத்தை {clock12(x)} ஆக மாத்தணுமா?")
        if c and not has('என்ன|எப்ப|எத்தனை மணி|what|when|enna|eppo'):return (f't:{c}','')
        return ('set','')
    if has('எத்தனை நாள|stock|ஸ்டாக்|ethana|evlo naal|எவ்வளவு நாள'):return ('stock','')
    if has('பிரச்சன|பிராப்ளம்|ப்ராப்ளம்|problem|issue|இஷ்யூ|அலர்ட்|alert|error|prachan'):return ('alerts','')
    if has('ரிப்போர்ட்|ரிப்போட்|ரெப்போர்ட்|report|ripor|ஸ்டேட்டஸ்|status|நிலை|அப்டேட் என்ன|என்ன அப்டேட்|எத்தனை வீடியோ|எத்தனை video|how many'):return ('status','')
    if has('settings|செட்டிங்'):return ('set','')
    return None
def hear(f):
    import subprocess,shutil,numpy as np
    from faster_whisper import WhisperModel
    if not shutil.which('ffmpeg'):subprocess.run('sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg',shell=True,stdout=subprocess.DEVNULL)
    f=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    import os
    def go(name,**k):
        s,i=WhisperModel(name,device='cpu',compute_type='int8',cpu_threads=4).transcribe(f,vad_filter=True,beam_size=5,**k);return ' '.join(x.text.strip() for x in s).strip(),i
    # A Tamil model first: Tanglish is easily taken for English by the general one. Then the general model, for English.
    d=os.path.expanduser('~/.cache/huggingface/ta-medium');t=go(d,language='ta',without_timestamps=True)[0] if os.path.exists(d+'/model.bin') else ''
    if understand(t):return t
    w,i=go('large-v3-turbo',initial_prompt='Nattu Boltu, வழித்தோன்றல், Money Mastery Tamil, Galaxy Tech Corner, Wallet and Wall Street, Zero Light Tamil. Status என்ன? நேரம் மாத்து.')
    return w if understand(w) or i.language=='en' or not t else t
if __name__=='__main__' and sys.argv[1:2]==['--text']:print(hear(sys.argv[2]))
elif __name__=='__main__':
    for a in sys.argv[1:]:w=hear(a);print(a.split('/')[-1],'|',w,'|',understand(w))
