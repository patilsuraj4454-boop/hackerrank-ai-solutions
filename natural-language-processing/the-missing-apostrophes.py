# The Missing Apostrophes
# https://www.hackerrank.com/challenges/the-missing-apostrophes/problem
# Score: 18.23/50.0
import sys,re
from collections import Counter
text=sys.stdin.read(); freq=Counter()
try:
    import nltk
    for name in ('brown','gutenberg'):
        try: freq.update(w.lower() for w in getattr(nltk.corpus,name).words() if w.isalpha())
        except Exception: pass
    try:
        for w in nltk.corpus.words.words(): freq[w.lower()]+=1
    except Exception: pass
except Exception: pass
contractions={'dont':"don't",'cant':"can't",'wont':"won't",'isnt':"isn't",'im':"I'm",'ive':"I've",'ill':"I'll",'id':"I'd",'didnt':"didn't",'doesnt':"doesn't",'havent':"haven't",'hasnt':"hasn't",'hadnt':"hadn't",'couldnt':"couldn't",'wouldnt':"wouldn't",'shouldnt':"shouldn't",'wasnt':"wasn't",'werent':"weren't",'arent':"aren't",'aint':"ain't",'youre':"you're",'youve':"you've",'youll':"you'll",'youd':"you'd",'theyre':"they're",'theyve':"they've",'theyll':"they'll",'were':"we're",'weve':"we've",'thats':"that's",'whats':"what's",'heres':"here's",'theres':"there's",'lets':"let's",'oclock':"o'clock",'hes':"he's",'shes':"she's",'itll':"it'll",'thatll':"that'll",'whos':"who's",'hows':"how's",'wheres':"where's",'whens':"when's",'whys':"why's"}
# were/lets/ill/id are ambiguous; handle below by context, remove from direct map
for k in ('were','lets','ill','id','hes','shes'): contractions.pop(k,None)
stop=set('the a an and or but if then else when while of at by for with about into through after over between out against during without before under around among is are was were be been being have has had do does did will would shall should can could may might must to from in on as it its this that these those i you he she we they me him her us them my your his their our who whom which what where when why how not no yes very so too also just than then there here'.split())
verbs=set('is are was were be been being have has had do does did go goes went come came say says said see sees saw know knows knew take takes took get gets got make makes made give gives gave find finds found tell tells told become becomes became leave leaves left feel feels felt put puts bring brings brought begin begins began keep keeps kept hold holds held write writes wrote stand stands stood hear hears heard let lets mean means meant set sets meet meets met run runs ran pay pays paid sit sits sat speak speaks spoke lie lies lay lead leads led read reads grow grows grew lose loses lost fall falls fell send sends sent build builds built understand understands understood draw draws drew break breaks broke spend spends spent cut cuts rise rises rose drive drives drove buy buys bought wear wears wore choose chooses chose'.split())
tokens=list(re.finditer(r'[A-Za-z]+',text)); out=[]; last=0
for idx,m in enumerate(tokens):
    word=m.group(0); low=word.lower(); prev=tokens[idx-1].group(0).lower() if idx else ''; nxt=tokens[idx+1].group(0).lower() if idx+1<len(tokens) else ''; repl=None
    if low in contractions: repl=contractions[low]
    elif low=='lets' and nxt and nxt not in stop: repl="let's"
    elif low=='ill' and nxt in verbs: repl="I'll"
    elif low=='id' and nxt in verbs: repl="I'd"
    elif low=='were' and prev in ('we','you','they'): repl="we're" if prev=='we' else "you're" if prev=='you' else "they're"
    elif low in ('hes','shes') and (nxt in stop or nxt.endswith('ing') or nxt.endswith('ed')): repl=word[:-1]+"'"+word[-1]
    elif low=='its' and (nxt in stop or nxt.endswith('ing') or nxt.endswith('ed') or nxt.endswith('ly')): repl="it's"
    elif low.endswith('s') and len(low)>3 and nxt and nxt not in verbs and not nxt.endswith('ing') and not nxt.endswith('ed'):
        stem=low[:-1]  # possessive if stem is a known singular / proper noun and full form is not a common plural
        if (stem in freq and freq.get(low,0)>max(20,freq.get(stem,0)*0.8) and (word[0].isupper() and prev not in ('the','a','an'))) or prev not in ('many','few','several','both','all','these','those','two','three','four','five','six','seven','eight','nine','ten'):
            repl=word[:-1]+"'"+word[-1]
    if repl and word[0].isupper() and repl[0].islower(): repl=repl[0].upper()+repl[1:]
    out.append(text[last:m.start()]); out.append(repl if repl else word); last=m.end()
out.append(text[last:])
sys.stdout.write(''.join(out))
