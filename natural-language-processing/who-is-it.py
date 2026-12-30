# Who is it?
# https://www.hackerrank.com/challenges/who-is-it/problem
# Score: 44.45/50.0
import sys,re
lines=sys.stdin.read().splitlines(); n=int(lines[0]); text=' '.join(lines[1:1+n]); names=[x.strip() for x in lines[1+n].split(';') if x.strip()]
female=set('alice mary ann anne elizabeth jane sarah emma lucy clara rosa maria anna julia helen grace rose lily'.split())
for m in re.finditer(r'\*\*([A-Za-z]+)\*\*',text):
    pron=m.group(1).lower(); best=names[0]; bestpos=-1
    for name in names:
        if pron in ('she','her','hers') and name.split()[0].lower() not in female and name[0].isupper(): continue
        if pron in ('he','him','his') and name.split()[0].lower() in female: continue
        for mm in re.finditer(re.escape(name),text[:m.start()]):
            if mm.start()>bestpos: bestpos=mm.start(); best=name
    print(best)
