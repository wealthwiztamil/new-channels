"""lines.py: lengths of the spoken lines of a sample: dur/<name>.json (real voice) or an estimate."""
import json,os
def lines(n):
    L=[l for l in open(f'/home/claude/new-channels/scripts/samples/{n}.txt',encoding='utf8').read().split('\n') if l.strip()];f=f'/home/claude/demo/dur/{n}.json'
    return L,(json.load(open(f)) if os.path.exists(f) else [round(.45+sum(1 for c in l if not '\u0bbe'<=c<='\u0bcd')/10.5,2) for l in L])
