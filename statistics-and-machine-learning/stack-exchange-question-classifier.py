# Stack Exchange Question Classifier
# https://www.hackerrank.com/challenges/stack-exchange-question-classifier/problem
# Score: 92.7/100.0
import sys,json,os,html
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
train=[]
for fn in os.listdir('.'):
    if 'training' in fn.lower():
        with open(fn,encoding='utf-8',errors='ignore') as f:
            for l in f:
                l=l.strip()
                if l.startswith('{'):
                    try:
                        o=json.loads(l)
                        if o.get('topic'): train.append(o)
                    except: pass
lines=[l.strip() for l in sys.stdin if l.strip()]; n=int(lines[0]); tests=[]
for l in lines[1:1+n]:
    try: tests.append(json.loads(l))
    except: tests.append({'question':l,'excerpt':''})
def text(o): return html.unescape(str(o.get('question',''))+' '+str(o.get('question',''))+' '+str(o.get('excerpt',''))).lower()
vec=TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True,max_features=80000)
Xtr=vec.fit_transform([text(o) for o in train]); y=[o['topic'] for o in train]
clf=LinearSVC(C=1.0,max_iter=3000,dual='auto'); clf.fit(Xtr,y)
for p in clf.predict(vec.transform([text(o) for o in tests])): print(p)
