import sys;_V=sys.modules["scripts3"].V if "scripts3" in sys.modules else sys.modules["__main__"].V
O={i:s for i,s,_ in _V['us']}
N=dict(
a0="This is Jeeva. Welcome to Wallet and Wall Street.",
a2="Quick note before we start. This is only an educational video. Nothing here is a recommendation to buy or sell anything.",
b1="Let's start with the scoreboard. The S and P 500 rose sixty point three seven points, or point eight two percent. It closed at seven thousand, three hundred seventy eight, point four four.",
b2="The Dow gained three hundred twenty five points, or point six five percent, and closed at fifty thousand, one hundred six.",
b3="And the Nasdaq did best of all, up two hundred eighty three points, or one point one four percent, to twenty five thousand, twenty nine.",
m1="Now, let's look at the chart. This is the S and P 500 in December, one candle for each trading day. Green means the index closed higher than it opened. Red means it closed lower.",
m2="It has been a bumpy month. On December tenth, the index fell almost three percent in a single day. By the fifteenth, it had closed below six thousand nine hundred.",
m3="Then it turned. On December seventeenth alone, it jumped more than three percent. From that low close on the fifteenth, it has gained about seven percent in six trading days.",
m4="Look at Wednesday's candle. It opened at seven thousand, three hundred seventeen, and closed just two points below the high of the day. That tells you buyers stayed until the end.",
m5="Traders also watch a few levels. The pivot is simply the average of the day's high, low and close. That gives us about seven thousand, three hundred fifty four.",
m6="From the same numbers, the first resistance is near seven thousand, four hundred five, and the first support is near seven thousand, three hundred twenty seven. These are arithmetic, not a forecast.",
m7="And one candle never tells the whole story. A surprise headline can break any level on any day.",
d3="Here is the chain. Prices rise faster, so the Fed keeps its rate higher. Banks follow the Fed. And most credit card rates move with the banks.",
q1="Quick quiz. You owe one thousand dollars at twenty four percent a year. About how much interest is added in one month? Ten dollars, twenty dollars, or fifty dollars?",
q2="The answer is twenty dollars. Twenty four percent a year is two percent a month, and two percent of one thousand is twenty.",
q3="So a payment of twenty dollars would only cover the interest. Your debt would not move at all.",
r1="If you have more than one card, there are two popular ways to pay them off. The avalanche method goes after the highest rate first. It usually costs you the least interest.",
r2="The snowball method goes after the smallest balance first. It can cost a little more, but quick wins keep people going. The best method is the one you will actually finish.",
l2="Remember, this is only an educational video, not financial advice. If it helped, subscribe, and I'll see you after the next closing bell.")
order='a1 a0 a2 b1 b2 b3 b4 c1 c2 c3 c4 m1 m2 m3 m4 m5 m6 m7 d1 d2 d3 e1 e2 f1 f2 g1 g2 g3 h1 h2 h3 i1 i2 q1 q2 q3 r1 r2 j1 k1 l1 l2'.split()
L=[(i,N.get(i,O.get(i)),'') for i in order]
if __name__=='__main__':
    import json,os,shutil
    new=[i for i in order if i in N]
    for i in order:
        if i not in N:shutil.copy(f'a/us_{i}.wav',f'a/usn_{i}.wav')
    print(sum(len(s) for _,s,_ in L)/15.5+len(L)*.16,len(new))
    j=json.load(open('/home/claude/tamil-shorts/kaggle/jobs/newch7.json'))
    o=json.load(open('/home/claude/tamil-shorts/kaggle/jobs/newch1.json'))['voice_en'];j['steps']=['voice_en','voicelab2'];j['voice_en']={**o,'lines':[{'id':'usn_'+i,'text':N[i]} for i in new],'seeds':3}
    print({k:v for k,v in j['voice_en'].items() if k!='lines'})
    json.dump(j,open('/home/claude/tamil-shorts/kaggle/jobs/newch7.json','w'),ensure_ascii=False,indent=1)
