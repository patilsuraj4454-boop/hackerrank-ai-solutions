# Guess the Flipkart Query
# https://www.hackerrank.com/challenges/guess-the-flipkart-query/problem
# Score: 24.48/30.0
import sys,re
lines=[l.strip() for l in sys.stdin if l.strip()]; n=int(lines[0]) if lines else 0
items=lines[1:1+n]
rules=[
 ('calvin klein',['calvin klein','ck ']),
 ('axe deo',['axe']),
 ('nike-deodrant',['nike']),
 ('timex watch',['timex']),
 ('titan watch',['titan','fastrack']),
 ('tommy watch',['tommy','hilfiger']),
 ('sony cybershot',['cybershot','sony']),
 ('dslr canon',['dslr','canon','eos']),
 ('camcorder',['camcorder','handycam','video camera']),
 ('chromebook',['chromebook']),
 ('dell laptops',['dell','inspiron','vostro','xps','laptop','notebook']),
 ('data structures algorithms',['data structure','algorithm','cormen']),
 ('c programming',['c programming','programming in c','let us c','ansi c']),
 ('spoken english',['speak english','conversation']),
 ('written english',['written english','grammar','wren','writing']),
 ('chemistry',['chemistry','chemical','organic','inorganic']),
 ('physics',['physics','mechanics','thermodynamics','optics']),
 ('mathematics',['mathematics','maths','math ','algebra','calculus','geometry','trigonometry']),
 ('best-seller books',['best-seller','bestseller','best seller','novel','fiction','book']),
 ('camera',['camera','nikon','photography','megapixel','zoom']),
]
for it in items:
    s=' '+it.lower()+' '; ans='best-seller books'
    for q,ks in rules:
        if any(k in s for k in ks): ans=q; break
    print(ans)
