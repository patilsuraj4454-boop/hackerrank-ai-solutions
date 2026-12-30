# The Missing Characters
# https://www.hackerrank.com/challenges/the-missing-characters/problem
# Score: 51.53/100.0
import sys,re,os,math
from collections import Counter,defaultdict
text=sys.stdin.read().strip('\n')
freq=Counter()
common="the of and a to in is was he for it with as his on be at by i this had not are but from or have an they which one you were her all she there would their we him been has when who will no more if out so said what up its about into than them can only other time new some could these two may then do first any my now such like our over man me even most made after also did many before must through back years where much your way well down should because each just those people mr how too little state good very make world still own see men work long get here between both life being under never day same another know while last might us great old year for came since against go came right used take three states house small however again place american party found thought high every near given point government form off though young general school public north possible head considered hand american book system better often early morning around order second area open table present town south person during learn country city university family member law car night point war history result change morning reason research girl boy moment air teacher force education love human nature white black red blue green water food paper money music story fact month lot right study book eye job word business issue side kind four head far black long both little house yes after since long provide service around friend important father sit away until power hour game often yet line political end among ever stand bad lose however member pay law meet car nearly include continue set later community much name five once white least president learn real change team minute best several idea kid body information nothing ago right lead social understand whether back watch together follow around parent only stop face anything create public already speak others read level allow add office spend door health person art sure such war history party result change morning reason research girl moment air teacher born died known famous writer actor poet artist king queen prince city town village river mountain island country state province district region north south east west central capital population located situated founded established built during century period war battle victory army general president minister parliament university college school hospital church temple museum library park road street bridge station airport".split()
for i,w in enumerate(common): freq[w]+=10000/(i+10)
# try installed corpora / dictionaries
try:
    import nltk
    for name in ('brown','gutenberg'):
        try:
            corp=getattr(nltk.corpus,name); words=corp.words(); freq.update(w.lower() for w in words if w.isalpha())
        except Exception: pass
    try:
        for w in nltk.corpus.words.words():
            if w.isalpha(): freq[w.lower()]+=1
    except Exception: pass
except Exception: pass
for path in ('/usr/share/dict/words','/usr/share/dict/american-english','words.txt','corpus.txt','training.txt'):
    try:
        with open(path,encoding='utf-8',errors='ignore') as f:
            for w in re.findall(r'[A-Za-z]+',f.read()): freq[w.lower()]+=1
    except Exception: pass
bylen=defaultdict(list)
for w,c in freq.items(): bylen[len(w)].append((w,c))
# character context counts from dictionary
ctx=Counter(); pair=Counter()
for w,c in freq.items():
    s='^'+w+'$'; weight=1+math.log1p(c)
    for i in range(1,len(s)-1): ctx[(s[i-1],s[i+1],s[i])]+=weight; pair[(s[i-1],s[i])]+=weight; pair[(s[i],s[i+1])]+=weight
out=[]
for m in re.finditer(r'[A-Za-z#]+',text):
    token=m.group(0)
    if '#' not in token: continue
    low=token.lower(); cands=[]
    for w,c in bylen.get(len(low),[]):
        if all(a=='#' or a==b for a,b in zip(low,w)): cands.append((math.log1p(c),w))
    if cands: best=max(cands)[1]
    else:
        chars=list(low)
        for i,ch in enumerate(chars):
            if ch=='#':
                prev=chars[i-1] if i else '^'; nxt=chars[i+1] if i+1<len(chars) else '$'
                best=max('abcdefghijklmnopqrstuvwxyz',key=lambda L:ctx.get((prev,nxt,L),0)+0.1*pair.get((prev,L),0)+0.1*pair.get((L,nxt),0)); chars[i]=best
        best=''.join(chars)
    out.append(best)
print('\n'.join(out))
