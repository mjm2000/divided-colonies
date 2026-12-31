#!/usr/bin/env python3
"""cmp.py FILE... : how close is the colonial map to history? One line per save (from ext.py), run in frontier_test.
hit: land a crown held by then that a colonizer holds; right: the crown of the same kind holds it (Scots count as British);
early: held more than 15 years too soon; score: right / (history + early). top: the biggest native nation in North America"""
import sys, os; sys.path.insert(0, os.path.expanduser('~/projects/div_col/tools/frontier_test'))
from hist import *
K={t:k for k,ts in {'en':'ENG GBR USA CAN SCO IRE','es':'SPA CAS MEX COL LAP CHL PEU VNZ PRG','pt':'POR BRZ','fr':'FRA HAT LOU QUE','nl':'NED HOL','no':'SWE DAN NOR SCA','ru':'RUS MOS'}.items() for t in ts.split()}
NAm=set('acadia newbrunswick newfoundland uppercanada lowercanada ruperts_land massachusetts maine newhampshire vermont connecticut rhodeisland newyork jersey pennsylvania delaware maryland virginia northcarolina southcarolina georgia florida ohio louisiana texas new_mexico california oregon alaska'.split())
for f in sys.argv[1:]:
    d=json.load(open(f)); P={int(k):v for k,v in d['p'].items()}; O=d['o']; y=int(d['date'].split('.')[0]); r=defaultdict(Counter); nat=Counter()
    def root(t):
        s=set()
        while t in O and t not in s and t not in K: s.add(t); t=O[t]   # a crown in a union under another keeps its own colonies
        return t
    for p in H:
        o=P[p][0]; a='NAm' if reg[p] in NAm else 'rest'; hy=[t for d_,t in H[p] if d_<=y and t in NEW]; r[a]['hist']+=bool(hy)
        if not o: continue
        q=root(o); col=q in K or q=='JAP' or (o[0]=='C' and o[1:].isdigit())
        if not col: nat[o]+=a=='NAm'; continue
        r[a]['game']+=1
        if hy: r[a]['hit']+=1; r[a]['right']+=K.get(q)==K.get(hy[-1])
        elif not any(d_<=y+15 and t in NEW for d_,t in H[p]): r[a]['early']+=1
    r['all']=r['NAm']+r['rest']; s=lambda c:100*c['right']/max(1,c['hist']+c['early'])
    n=r['NAm']; print(f"{f.split('/')[-2] if '/' in f else ''}/{os.path.basename(f):18} {d['date']:10} score {s(r['all']):3.0f}%  NAm {s(n):3.0f}%  NAm game {n['game']:3} / history {n['hist']:3}, hit {n['hit']:3}, right {n['right']:3}, early {n['early']:3} | top native {nat.most_common(2)}")
