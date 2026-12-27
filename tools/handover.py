"""handover.py [out.docx]: the whole handover in ONE file for any AI: HANDOVER.md, every title, one full sample script per channel"""
import json,os,sys,subprocess,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));o=[open(f'{R}/HANDOVER.md').read()]
C=[(c['id'],c['name']) for c in json.load(open(f'{R}/plan/channels.json'))]
o.append('\n# All titles\n\nMoney Mastery 1-30, Vazhithondral 1-30, Wallet 1-30, Nattu Boltu 1-30, Galaxy 1-4 and Zero Light 1 have a script.\n')
for i,n in C:
    f=f'{R}/plan/titles-{i}.txt'
    if os.path.exists(f):o.append(f'\n## Titles: {n}\n\n'+'\n'.join(f'{k}. {l.strip()}' for k,l in enumerate((q for q in open(f) if q.strip()),1))+'\n')
o.append('\n## Titles: Money Mastery, second Shorts\n\n'+'\n'.join(f'{k}. {l.strip()}' for k,l in enumerate((q for q in open(f'{R}/plan/shorts-fintech.txt') if q.strip()),1))+'\n')
o.append('\n# Official links for every NISM video\n\n'+'\n'.join('- '+' : '.join(x.strip() for x in l.split('|')) for l in open(f'{R}/plan/links-fintech.txt') if l[0]!='#')+'\n')
o.append('\n# Sample scripts\n\nOne full script per channel, to show format and tone. They were written before the newest rules: hooks, length and Shorts follow the rules above, not these samples.\n')
for i,n in C:
    f=f'{R}/scripts/{i}/001.txt'
    if os.path.exists(f):o.append(f'\n## Sample script: {n}\n\n'+'\n'.join('| '+l.rstrip('\n') for l in open(f) if l.strip())+'\n')
md='\n'.join(o);t='/tmp/handover.md';open(t,'w').write(md);print(len(md.split()),'words')
if len(sys.argv)>1:subprocess.run(['pandoc',t,'-f','markdown-tex_math_dollars-raw_tex+line_blocks','-o',sys.argv[1],*(['--reference-doc',R+'/tools/ref.docx'] if os.path.exists(R+'/tools/ref.docx') else [])],check=True)
