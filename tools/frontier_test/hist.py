import re,json
from pathlib import Path
from collections import Counter,defaultdict
E=Path.home()/'.local/share/Steam/steamapps/common/Europa Universalis IV'; M=Path.home()/'.local/share/Paradox Interactive/Europa Universalis IV/mod/divided_colonies'
rd=lambda p:re.sub('#.*','',p.read_text('cp1252','replace'))
reg={}
for m in re.finditer(r'(?m)^(\w+)\s*=\s*\{(.*?)^\}',rd(M/'common/colonial_regions/00_colonial_regions.txt'),re.S):
    p=re.search(r'provinces\s*=\s*\{([^}]*)\}',m[2])
    if p:
        for x in p[1].split(): reg[int(x)]=m[1][9:]
files={}
for base in (E,M):
    for f in (base/'history/provinces').glob('*.txt'):
        n=re.match(r'\d+',f.name)
        if n: files[int(n[0])]=f
NEW=set('SPA CAS POR ENG GBR FRA NED SWE DAN SCO RUS USA MEX COL LAP CHL PRG HAT BRZ VNZ PEU TEX CAN QUE LOU KUR'.split())
def hist(p):
    t=rd(files[p]); head=re.split(r'\d+\.\d+\.\d+\s*=\s*\{',t)[0]
    o=re.search(r'\bowner\s*=\s*(\w+)',head); ev=[(1444,o[1] if o else None)]
    for m in re.finditer(r'(\d+)\.(\d+)\.(\d+)\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}',t):
        o=re.search(r'\bowner\s*=\s*(\w+)',m[4])
        if o: ev.append((int(m[1])+(int(m[2])-1)/12,o[1]))
    return sorted(ev,key=lambda e:e[0])
H={p:hist(p) for p in reg if p in files}
at=lambda p,y:[o for d,o in H[p] if d<=y][-1]
first={p:next((d for d,o in H[p] if o in NEW),None) for p in H}
native0={p:H[p][0][1] for p in H}
