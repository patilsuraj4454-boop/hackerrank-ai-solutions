# Disambiguation: Mouse vs. Mouse
# https://www.hackerrank.com/challenges/disambiguation-mouse-vs-mouse/problem
# Score: 31.72/40.0
import sys,re
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0]) if lines else 0
comp='click cursor wireless optical usb computer laptop scroll dpi gaming pad device input keyboard screen pointer logitech wired plug bluetooth sensor trackball ergonomic button desktop pc software hardware'.split()
anim='tail genome gene cheese cat rat laboratory experiment species rodent pet cage brain cell dna protein wild field trap ear fur whisker animal mice biology research neuron tissue blood infection virus disease'.split()
for s in lines[1:1+n]:
    w=set(re.findall(r'[a-z]+',s.lower())); c=sum(x in w for x in comp); a=sum(x in w for x in anim)
    print('computer-mouse' if c>=a else 'animal')
