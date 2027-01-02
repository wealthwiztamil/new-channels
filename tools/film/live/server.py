"""small real back end of the lesson: entries into SQLite, totals out. GET /all, POST /add {item,qty}"""
import sqlite3,json,http.server,threading
PR={'அரிசி':62,'பருப்பு':140,'எண்ணெய்':165,'சர்க்கரை':46,'காபி':210,'சோப்பு':38}
L=threading.Lock();db=sqlite3.connect('/tmp/live.db',check_same_thread=False)
db.executescript('drop table if exists sales;create table sales(id integer primary key,item text,qty int,amount int)')
for i,q in(('அரிசி',5),('எண்ணெய்',2),('காபி',1)):db.execute('insert into sales(item,qty,amount) values(?,?,?)',(i,q,q*PR[i]))
db.commit()
class H(http.server.SimpleHTTPRequestHandler):
    def out(s,o):b=json.dumps(o,ensure_ascii=False).encode();s.send_response(200);s.send_header('Content-Type','application/json');s.end_headers();s.wfile.write(b)
    def do_GET(s):
        if s.path.startswith('/all'):
            with L:r=db.execute('select id,item,qty,amount from sales order by id').fetchall()
            return s.out(dict(rows=r,total=sum(x[3] for x in r)))
        return super().do_GET()
    def do_POST(s):
        d=json.loads(s.rfile.read(int(s.headers['Content-Length'])))
        with L:db.execute('insert into sales(item,qty,amount) values(?,?,?)',(d['item'],d['qty'],d['qty']*PR[d['item']]));db.commit()
        s.out(dict(ok=1))
    def translate_path(s,p):p=p.split('?')[0];return '/home/claude'+p if p.startswith('/v3/') else '/home/claude/demo/live'+p
    def log_message(s,*a):pass
if __name__=='__main__':http.server.ThreadingHTTPServer(('127.0.0.1',8775),H).serve_forever()
