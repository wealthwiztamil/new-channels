"""sums.py: recalculates every calc: directive in every script"""
import re,glob,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));n=0
for f in sorted(glob.glob(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/scripts/*/*.txt')):
  for l in open(f):
    m=re.search(r'calc:([^=]+)=([\d.]+)\s*$',l)
    if m:
      n+=1;v=eval(m[1]);r=float(m[2])
      if abs(v-r)>max(.012*abs(r),.006):print(f,m[0].strip(),v)
print(n,'sums checked')
