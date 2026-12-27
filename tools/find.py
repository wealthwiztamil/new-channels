import sys,re;sys.path.insert(0,'tools');import pub,urllib.parse,json
for q in sys.argv[1:]:
    try:
        p=pub.get('https://www.youtube.com/results?hl=en&gl=IN&sp=EgIQAg%253D%253D&search_query='+urllib.parse.quote(q))
        for m in re.finditer(r'"channelRenderer":\{"channelId":"(UC[\w-]{22})","title":\{"simpleText":"(.*?)"\}.{0,2500}?',p):
            s=p[m.start():m.start()+6000];h=re.search(r'"canonicalBaseUrl":"/(@[^"]+)"',s);c=re.search(r'([\d.,]+[KM]?) subscribers',s);print(q,'|',m[1],m[2],h and urllib.parse.unquote(h[1]),c and c[1])
    except Exception as e:print(q,type(e).__name__)
