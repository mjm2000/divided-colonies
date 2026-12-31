import sys,re,json
# province id -> [owner, colonysize, native_size, flags of our modifiers], and overlords
out={};pid=None;inp=False;hd=''
own=re.compile(r'^\t\towner="?(\w+)');res={}
over={};cur=None;inc=False
with open(sys.argv[1],encoding='cp1252',errors='replace') as f:
    for l in f:
        if l.startswith('date=') and 'date' not in out: out['date']=l.strip()[5:]
        if l.startswith('provinces={'): inp=True; continue
        if l.startswith('countries={'): inc=True; inp=False; continue
        if inp:
            if l.startswith('}'): inp=False; continue
            m=re.match(r'^-(\d+)=\{',l)
            if m: pid=int(m[1]); res[pid]=[None,0,0,'']; continue
            if pid is None: continue
            if l.startswith('\t\towner='): res[pid][0]=l.split('"')[1]
            elif l.startswith('\t\tcolonysize='): res[pid][1]=float(l.split('=')[1])
            elif l.startswith('\t\tnative_size='): res[pid][2]=float(l.split('=')[1])
            elif 'dc_inland_' in l and 'modifier=' in l: res[pid][3]=l.split('"')[1][10:]
        elif inc:
            if l.startswith('}'): inc=False; continue
            m=re.match(r'^\t([A-Z0-9]{3})=\{',l)
            if m: cur=m[1]
            elif l.startswith('\t\toverlord="'): over[cur]=l.split('"')[1]
out['p']=res; out['o']=over; json.dump(out,open(sys.argv[2],'w'))
