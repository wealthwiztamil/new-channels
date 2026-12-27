import re,sys;sys.path.insert(0,'tools');import pub
for u in('@MoneyMasteryTamil','@MoneyMasteryTamil/about','@marketingtipstamil'):
    p=pub.get('https://www.youtube.com/'+u+'?hl=en&gl=US');print(u,len(p),re.findall(r'.{50}subscriber.{20}',p)[:6],re.findall(r'.{30}\bvideos?"',p)[:5],re.findall(r'.{30} views"',p)[:3])
