import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0; s.cur=[]
    def handle_starttag(s,t,a):
        if t in ('script','style','noscript'): s.skip+=1
        if t in ('p','div','br','li','h1','h2','h3','h4','tr'): s.flush()
    def handle_endtag(s,t):
        if t in ('script','style','noscript'): s.skip-=1
        if t in ('p','div','li','h1','h2','h3','h4','tr'): s.flush()
    def handle_data(s,d):
        if not s.skip: s.cur.append(d)
    def flush(s):
        t=''.join(s.cur).strip(); s.cur=[]
        if t: s.out.append(t)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8',errors='ignore').read()); p.flush()
    print('=====',f)
    seen=set()
    for t in p.out:
        t=re.sub(r'\s+',' ',html.unescape(t))
        if len(t)>=25 and t not in seen and not t.startswith(('©','Copyright')):
            seen.add(t); print(t)