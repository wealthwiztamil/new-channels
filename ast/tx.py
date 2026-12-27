from playwright.sync_api import sync_playwright
F="<style>@font-face{font-family:A;src:url(file:///home/claude/three/AnekTamil-Variable.ttf)}*{margin:0;box-sizing:border-box}body{font-family:A;overflow:hidden}</style>"
P=[]
poem=['பூத்த பொங்கர்த் துணையொடு வதிந்த','தாதுஉண் பறவை பேதுறல் அஞ்சி','மணிநா ஆர்த்த மாண்வினைத் தேரன்']
P.append(('leaf',1800,170,"<body style='background:linear-gradient(#c79a56,#d9b26c 40%,#c2924c)'><div style='position:absolute;inset:0;background:repeating-linear-gradient(0deg,#7a501a22 0 1px,transparent 1px 5px)'></div><div style='font-size:52px;color:#2a1704;font-weight:500;text-align:center;line-height:170px;letter-spacing:3px'>"+poem[1]+" &nbsp; "+poem[2]+"</div>"))
b=lambda t,me,y:f"<div style='position:absolute;top:{y}px;{'right:26px;background:#d3f5c4' if me else 'left:26px;background:#fff'};border-radius:26px;padding:20px 26px;font-size:42px;max-width:430px;line-height:1.25;color:#17212b;box-shadow:0 2px 3px #0003'>{t}</div>"
def phone(ms):return "<body style='background:#e8dfd4'><div style='height:130px;background:#0f7a66;color:#fff;font-size:46px;padding:44px 30px 0;font-weight:700'>என் கடை</div>"+''.join(b(*m) for m in ms)
P.append(('ph1',620,1300,phone([('கடை இன்னைக்கு இருக்கா?',0,170),('ஒரு கேக் எவ்வளவு?',0,330),('Home delivery உண்டா?',0,460),('Hello?',0,620),('யாராவது இருக்கீங்களா?',0,740),('9:50 PM',0,900)])))
P.append(('ph2',620,1300,phone([('ஒரு கேக் எவ்வளவு?',0,170),('வணக்கம்! 1 kg கேக் ₹650. என்ன flavour வேணும்?',1,300),('Chocolate',0,530),('சரி! ஆர்டர் எடுத்துக்கிட்டேன் ✔',1,660),('Super, நன்றி!',0,840)])))
P.append(('board',900,1300,"<body style='background:#23282a;color:#f4f1e6;text-align:center'><div style='font-size:120px;font-weight:700;margin-top:90px'>மெனு</div><div style='width:60%;height:6px;background:#f4f1e6aa;margin:10px auto 60px'></div>"+''.join(f"<div style='display:flex;justify-content:space-between;padding:0 90px;font-size:88px;line-height:1.75'><span>{a}</span><span style='color:#ffd86b'>{c}</span></div>" for a,c in(('டீ','₹15'),('காபி','₹20'),('வடை','₹10'),('பஜ்ஜி','₹10')))))
P.append(('goal',900,1200,"<body style='background:#fbfaf5;color:#1c2b4a;padding:110px 80px'><div style='font-size:110px;font-weight:800;color:#c8322b'>GOAL</div><div style='font-size:74px;line-height:1.5;margin-top:40px'>1. மெசேஜ் படி<br>2. விலை சொல்லு<br>3. ஆர்டர் எடு<br>4. எனக்கு சொல்லு</div>"))
P.append(('note',900,1200,"<body style='background:#fbf6e6 repeating-linear-gradient(transparent 0 98px,#9db8d8 98px 100px);color:#1b3a8a;padding:60px 70px'><div style='font-size:70px;line-height:100px'><b>கஸ்டமர்</b><br>ரவி: சர்க்கரை கம்மி<br>மீனா: 2 டீ, 1 வடை<br>குமார்: ஞாயிறு லீவ்<br>பாட்டி: சூடா வேணும்</div>"))
P.append(('home',900,1200,"<body style='background:#fbf6e6 repeating-linear-gradient(transparent 0 98px,#9db8d8 98px 100px);color:#1b3a8a;padding:60px 70px'><div style='font-size:70px;line-height:100px'><b>Home work</b><br>1. ____________<br>2. ____________<br>3. ____________</div>"))
with sync_playwright() as p:
    br=p.chromium.launch()
    for n,w,h,t in P:
        g=br.new_page(viewport=dict(width=w,height=h));open('/tmp/t.html','w').write("<meta charset=utf8>"+F+t);g.goto('file:///tmp/t.html');g.wait_for_timeout(250);g.screenshot(path=f'tx/{n}.png')
