import sys,json,random,urllib.request
from playwright.sync_api import sync_playwright
import rec;random.seed(3)
def run(name,cells,out,chip,col,bg):
    r=rec.Rec(name,None)
    nb=dict(cells=[dict(cell_type='code',execution_count=None,metadata={},outputs=[],source='')],metadata=dict(kernelspec=dict(name='python3',display_name='Python 3',language='python')),nbformat=4,nbformat_minor=5)
    q=urllib.request.Request(f'http://localhost:8899/api/contents/{name}.ipynb',json.dumps(dict(type='notebook',content=nb)).encode(),{'Content-Type':'application/json'},method='PUT');urllib.request.urlopen(q).read()
    for x in json.load(urllib.request.urlopen('http://localhost:8899/api/sessions')):urllib.request.urlopen(urllib.request.Request('http://localhost:8899/api/sessions/'+x['id'],method='DELETE'))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1120,height=630),device_scale_factor=2)
        g.goto(f'http://localhost:8899/doc/tree/{name}.ipynb');g.wait_for_selector('.jp-Notebook .cm-content');g.wait_for_timeout(6000)
        sh=lambda n,snd=None:r.add(g.screenshot(type='jpeg',quality=93),n,snd)
        g.add_style_tag(content='.jp-Toast,.Toastify{display:none!important}')
        g.locator('.cm-content').first.click();r.cap=cells[0][0];sh(40)
        for i,(cap,code,after,foc,hold) in enumerate(cells):
            r.cap=cap;ed=g.locator('.jp-Notebook .jp-CodeCell .cm-content').nth(i);ed.click();bb=ed.bounding_box();r.foc=(.36,min(.9,(bb['y']+60)/630),1.5);sh(14)
            for ch in code:
                if ch=='\n':
                    g.keyboard.press('Enter');g.keyboard.press('Home') if 0 else None
                else:g.keyboard.type(ch)
                sh(random.choice([1,1,2,2,3]) if ch!='\n' else 6,'key')
            sh(12);g.keyboard.press('Shift+Enter')
            r.cap=after;sh(8,'run')
            for _ in range(60):
                g.wait_for_timeout(250)
                if g.evaluate("(i)=>{const c=document.querySelectorAll('.jp-Notebook .jp-CodeCell')[i];return /\\[\\d+\\]/.test(c.querySelector('.jp-InputPrompt').innerText)}",i):break
            g.wait_for_timeout(700);o=g.locator('.jp-Notebook .jp-CodeCell').nth(i).locator('.jp-OutputArea-output').last
            if o.count():o.scroll_into_view_if_needed();g.wait_for_timeout(300);bb=o.bounding_box();r.foc=(foc[0],max(.1,min(.9,(bb['y']+bb['height']/2)/630)),foc[1])
            sh(hold,'done')
        b.close()
    rec.film(r,out,chip,col,bg)
if __name__=='__main__':
    if sys.argv[1]=='py':run('python_demo',[
        ('Python-ல *ஒரு வருஷ கடை கணக்கு*','import pandas as pd\ndf = pd.read_csv("sales.csv")\ndf.head()','*2,183 பில்.* முதல் 5 இதோ',(.4,1.45),80),
        ('எந்த பொருள் *அதிகம்* வித்துச்சு?','total = df.groupby("item")["amount"].sum()\ntotal.sort_values().plot.barh(color="#ffb300", figsize=(7,3));','*அரிசி* தான் முதல் இடம்!',(.45,1.06),110)],
        'out/python.mp4','Python','#ffd43b',((92,50,20),(26,14,8)))
    else:run('sql_demo',[
        ('கடை database-ஐ *இணைக்கிறோம்*','%load_ext sql\n%sql sqlite:///shop.db','*Connected.* இப்போ கேள்வி கேட்கலாம்',(.4,1.45),40),
        ('SQL: *எந்த பொருள், எவ்வளவு காசு?*','%%sql\nSELECT item, SUM(amount) AS total\nFROM sales\nGROUP BY item\nORDER BY total DESC;','ஒரே கேள்வி, *ஒரு வருஷ பதில்*',(.34,1.6),100)],
        'out/sql.mp4','SQL','#4dd0e1',((80,60,10),(22,18,6)))
