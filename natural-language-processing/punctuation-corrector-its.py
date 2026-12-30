# The Punctuation Corrector - Its vs. It's
# https://www.hackerrank.com/challenges/punctuation-corrector-its/problem
# Score: 97.2/100.0
import sys,re
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0]); sents=lines[1:1+n]
trig=set('a an the not very so too been being going time important possible clear true false now here there my your his her our their all just only also still already always never often better best good great nice hard easy difficult sure certain likely unlikely ready done over up down out in on off about like unlike'.split())
for s in sents:
    def repl(m):
        rest=s[m.end():].strip(); nxt=re.match(r'[A-Za-z]+',rest); nw=nxt.group(0).lower() if nxt else ''
        prev=s[:m.start()].strip().lower()
        if nw in trig or nw.endswith('ing') or nw.endswith('ed') or not prev or prev.endswith((',',';','no')): return "it's"
        return 'its'
    print(re.sub(r'\?\?\?\?',repl,s))
