"""count_words.py [fix]: a number and the word beside it are spoken in English ("4 things", "2% increase").
Without "fix" it lists every place where a counted Tamil noun still follows a number. Channels in Tanglish only."""
import re,glob,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH='fintech gtc nattu shorts kalam'.split()
# Tamil stem -> (one, many); an ending after the stem is kept with a hyphen
N={'விஷயங்கள்':('thing','things'),'விஷயத்த':('thing','things'),'விஷயம்':('thing','things'),'முறை':('time','times'),'தடவை':('time','times'),'மடங்கு':('time','times'),'வழியில':('way-ல','ways-ல'),'வழியும்':('way-ம்','ways-ம்'),'வழி':('way','ways'),'நண்பர்கள்':('friend','friends'),'நண்பர்':('friend','friends'),
'உரிமைகளையும்':('right-ஐயும்','rights-ஐயும்'),'உரிமைகளும்':('right-ம்','rights-ம்'),'உரிமைகள்':('right','rights'),'உரிமைல':('right-ல','rights-ல'),'காவலர்கள்':('guard','guards'),'தப்புகள்':('mistake','mistakes'),'திருடர்களை':('thief-ஐ','thieves-ஐ'),'திருடர்கள்ல':('thief-ல','thieves-ல'),'திருடர்கள்':('thief','thieves'),'நன்மைகள்':('benefit','benefits'),'குறைகள்':('drawback','drawbacks'),
'காரணம்':('reason','reasons'),'குடும்பம்':('family','families'),'முட்டை':('egg','eggs'),'படிகளையும்':('step-ஐயும்','steps-ஐயும்'),'படிகளும்':('step-ம்','steps-ம்'),'படிகள்':('step','steps'),'படியில':('step-ல','steps-ல'),'வாரத்துக்கு':('week-க்கு','weeks-க்கு'),'வாரம்':('week','weeks'),'நாளைக்கு':('day-க்கு','days-க்கு'),'நாள்ல':('day-ல','days-ல'),'நாளும்':('day-ம்','days-ம்'),'நாள்':('day','days'),
'மாசத்துக்கு':('month-க்கு','months-க்கு'),'மாசத்துலயே':('month-லயே','months-லயே'),'மாசத்துல':('month-ல','months-ல'),'மாசம்':('month','months'),'வருஷத்துக்கு':('year-க்கு','years-க்கு'),'வருஷத்துல':('year-ல','years-ல'),'வருஷம்':('year','years'),'நிமிஷம்':('minute','minutes'),'நிமிஷத்துல':('minute-ல','minutes-ல'),
'வயசுல':('year-ல','years-ல'),'வயசுனா':('year old-னா','years old-னா'),'வயசுக்கு':('year-க்கு','years-க்கு'),'வயசு':('year old','years old'),'பேருக்கும்':('person-க்கும்','people-க்கும்'),'பேருக்கு':('person-க்கு','people-க்கு'),'பேரையும்':('person-ஐயும்','people-ஐயும்'),'பேரோட':('person-ஓட','people-ஓட'),'பேரும்':('person-ம்','people-ம்'),'பேர்ல':('person-ல','people-ல'),'பேரை':('person-ஐ','people-ஐ'),'பேர்':('person','people'),
'தகவல்':('detail','details'),'இடம்':('place','places'),'கேள்விகள்':('question','questions'),'கேள்வி':('question','questions'),'பதில்':('answer','answers'),'பெட்டிகள்':('box','boxes'),'பெட்டியில':('box-ல','boxes-ல'),'பெட்டி':('box','boxes'),'எதிரிகள்':('enemy','enemies'),'பசங்களை':('student-ஐ','students-ஐ'),'பசங்க':('student','students'),'குழந்தைகளை':('child-ஐ','children-ஐ'),'மாடி':('floor','floors'),'துண்டா':('piece-ஆ','pieces-ஆ'),'துண்டு':('piece','pieces'),'வகைனு':('type-னு','types-னு'),'வகை':('type','types')}
# after a percentage (or any number): rises, falls and money words
P={'விழுந்துடுச்சு':'decrease ஆகிடுச்சு','விழுந்தாலும்':'decrease ஆனாலும்','விழுந்தாலே':'decrease ஆனாலே','விழுந்தா':'decrease ஆனா','விழும்போது':'decrease ஆகும்போது','விழும்':'decrease ஆகும்','குறைஞ்சுடுச்சு':'decrease ஆகிடுச்சு','குறைஞ்சது':'decrease ஆச்சு','குறைஞ்சா':'decrease ஆனா','குறையும்':'decrease ஆகும்','கூடினா':'increase ஆனா','கூடுச்சு':'increase ஆச்சு','கூடணும்':'increase ஆகணும்','வளர்ந்துச்சு':'increase ஆச்சு','வட்டி':'interest','லாபம்':'profit','லாபத்துக்கு':'profit-க்கு','நஷ்டம்':'loss','நஷ்டத்தை':'loss-ஐ','கடன்':'loan','செலவுக்கு':'expense-க்கு','செலவு':'expense','விலக்குக்குள்ள':'exemption-க்குள்ள','விலக்கு':'exemption','தள்ளுபடி':'discount','வளர்ச்சியோட':'growth-ஓட'}
D={'ஞாயிறு':'Sunday','மார்ச்':'March','ஜூன்':'June'}
E='(?![\u0b80-\u0bff])';num=r'(?<![\d.,A-Za-z])(\d[\d,.]*\d|\d)(%?)'
W={'ரெண்டு':'2','இரண்டு':'2','மூணு':'3','மூன்று':'3','நாலு':'4','அஞ்சு':'5','ஆறு':'6','ஏழு':'7','எட்டு':'8','பத்து':'10'}
def fix(s):
    k='|'.join(sorted(N,key=len,reverse=True))
    s=re.sub(r'(?<![\u0b80-\u0bff])('+'|'.join(W)+r')\s+(?='+'(?:'+k+')'+E+')',lambda m:W[m[1]]+' ',s)
    def n(m):
        a,p,w=m[1],m[2],m[3]
        if p:
            if w in('வருஷத்துக்கு','வருஷம்'):return f'{a}% per year'
            if w in('மாசத்துக்கு','மாசம்'):return f'{a}% per month'
            return m[0]
        return f"{a} {N[w][a!='1']}"
    s=re.sub(num+r'\s+('+k+')'+E,n,s)
    k2='|'.join(sorted(P,key=len,reverse=True))
    s=re.sub(num+r'\s+('+k2+')'+E,lambda m:f'{m[1]}{m[2]} {P[m[3]]}',s)
    s=re.sub(num+r'\s+மிச்சம்'+E,lambda m:f"{m[1]}{m[2]} {'saving' if m[2] else 'balance'}",s)
    for a,b in D.items():s=re.sub(a+E,b,s)
    return s
if __name__=='__main__':
    c=0
    for f in sorted(q for x in CH for q in glob.glob(f'{R}/scripts/{x}/*.txt')):
        L=open(f).read().split('\n');o=[]
        for i,l in enumerate(L,1):
            if l[:1] in '#[(' or not l:o.append(l);continue
            a,b,z=l.partition('||');a2=fix(a)
            if a2!=a:c+=1;print(f'{f[len(R)+9:]}:{i}',a.strip(),'→' if 'fix' in sys.argv else '',a2.strip() if 'fix' in sys.argv else '')
            o.append(a2+b+z)
        if 'fix' in sys.argv:open(f,'w').write('\n'.join(o))
    print(c,'lines'+(' changed' if 'fix' in sys.argv else ' to correct'))
