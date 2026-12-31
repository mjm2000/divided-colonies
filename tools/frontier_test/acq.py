import sys,re,zipfile
from hist import *
from collections import Counter,defaultdict
sys.argv
raw=open(sys.argv[1],'rb').read()
s=(zipfile.ZipFile(sys.argv[1]).read('gamestate') if raw[:2]==b'PK' else raw).decode('cp1252')
i=s.index('\nprovinces={')
own={}
EU=set("ENG GBR SPA CAS POR FRA HOL NED SCO SWE DAN NOR BUR RUS MOS ARA BRI TUS GEN LUB".split())
c=Counter(); ex=defaultdict(list)
for m in re.finditer(r'\n-(\d+)=\{(.*?)(?=\n-\d+=\{|\ncountries=\{)',s[i:],re.S):
    p=int(m[1])
    if p not in H: continue
    b=m[2]; h=b.find('\n\t\thistory={'); hist=b[h:] if h>=0 else b
    seq=[(a[0],a[1]) for a in re.findall(r'\n\t\t\t(\d+\.\d+\.\d+)=\{\s*owner="?(\w+)',hist)]
    f0=re.search(r'\n\t\t\towner="?(\w+)',hist)
    prev=f0[1] if f0 else None
    for d,o in seq:
        if int(d.split(".")[0])>=int(sys.argv[2]) and o!=prev and (o in EU or (o[0]=="C" and o[1:].isdigit())):
            k=(o,'from '+prev if prev else 'settled'); c[k]+=1; ex[k].append((d,p,reg[p]))
        prev=o
for k,n in c.most_common(45): print(n,k,ex[k][:3])
