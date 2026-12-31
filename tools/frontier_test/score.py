import sys
from hist import *
K={t:k for k,ts in {'en':'ENG GBR USA CAN','es':'SPA CAS MEX COL LAP CHL PEU VNZ PRG','pt':'POR BRZ','fr':'FRA HAT LOU QUE','nl':'NED','no':'SWE DAN NOR SCA','ru':'RUS','sc':'SCO'}.items() for t in ts.split()}
NAm='acadia newbrunswick newfoundland uppercanada lowercanada ruperts_land massachusetts maine newhampshire vermont connecticut rhodeisland newyork jersey pennsylvania delaware maryland virginia northcarolina southcarolina georgia florida ohio louisiana texas new_mexico california oregon alaska'.split()
Aus='tasmania victoria new_south_wales queensland northwest_territory western_australia south_australia new_zealand'.split()
Mex='mexico newgalicia newnavarra newbiscay nuevo_leon nuevo_santander nueva_extremadura yucatan guatemala chiapas honduras nicaragua costa_rica san_salvador cuba hispaniola'.split()
ar=lambda p:'NAm' if reg[p] in NAm else 'Aus' if reg[p] in Aus else 'Mex' if reg[p] in Mex else 'SAm'
for f in sys.argv[1:]:
    d=json.load(open(f)); P={int(k):v for k,v in d['p'].items()}; O=d['o']; y=int(d['date'].split('.')[0])
    def root(t):
        s=set()
        while t in O and t not in s: s.add(t); t=O[t]
        return t
    out=defaultdict(Counter); who=defaultdict(Counter); ear=Counter(); col=Counter()
    for p in H:
        o,size=P[p][0],P[p][1]; a=ar(p); hy=[(d_,t) for d_,t in H[p] if d_<=y and t in NEW]
        if hy: out[a]['history']+=1
        if not o: continue
        r=root(o); eu=r in K or (o[0]=='C' and o[1:].isdigit())
        if not eu: out[a]['other']+=1; continue
        out[a]['game']+=1; who[a][r]+=1
        if 0<size<1000: out[a]['growing']+=1
        if hy:
            out[a]['both']+=1; out[a]['same crown']+= K.get(r)==K.get(hy[-1][1])
        elif not any(d_<=y+15 and t in NEW for d_,t in H[p]): out[a]['early']+=1; ear[reg[p]+':'+r]+=1
    print(d['date']); [print('  ',a,dict(out[a]),dict(who[a].most_common(5))) for a in ('NAm','Mex','SAm','Aus')]; print('   early:',dict(ear.most_common(8)))
