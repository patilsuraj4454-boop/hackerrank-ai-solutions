# To be or what to be? That is the Question
# https://www.hackerrank.com/challenges/to-be-what/problem
# Score: 50.0/50.0
import sys,re
lines=sys.stdin.read().splitlines(); n=int(lines[0]); text=' '.join(lines[1:])
parts=text.split('----')
past=bool(re.search(r'\b(was|were|began|won|introduced|founded|had|did|went|came|made|took|gave|became|19\d\d|18\d\d)\b',text.lower()))
for i in range(n):
    before=parts[i].lower() if i<len(parts) else ''
    after=parts[i+1].lower() if i+1<len(parts) else ''
    bw=re.findall(r"[a-z']+",before); aw=re.findall(r"[a-z']+",after); prev=bw[-1] if bw else ''; prev2=bw[-2] if len(bw)>1 else ''; nxt=aw[0] if aw else ''
    if prev in ('has','have','had'): ans='been'
    elif prev in ('will','would','can','could','shall','should','may','might','must','to','let'): ans='be'
    elif prev=='i': ans='am' if not past else 'was'
    elif prev in ('you','we','they') or (prev.endswith('s') and prev not in ('this','is','was','his','its','yes','news','series')) or prev in ('men','women','people','children','organizers','initiators','games','olympics','results','events','students','players','teams','members','countries','records','times','years','days'): ans='were' if past else 'are'
    elif nxt.endswith('ing') and prev in ('is','are','was','were'): ans='being'
    else: ans='was' if past else 'is'
    print(ans)
