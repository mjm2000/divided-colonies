#!/usr/bin/env python3
"""verify.py MOD_DIR: syntax, 1444-identity and reference checks of the built mod against vanilla."""
import sys, os, re, glob
sys.argv.append(''); MOD=sys.argv[1]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read().split("C = {")[0].replace("OUT = sys.argv[1]","OUT = MOD")
exec(src)
TOK=re.compile(r'"[^"\n]*"|[{}]|=|[^\s{}="]+'); bad=0
def seq(t,date):
    c=blank_comments(t); bl=blocks(t); last=0; head=[]
    for d,a,b in bl: head.append(c[last:a]); last=b
    head.append(c[last:]); return TOK.findall(' '.join(head)), [(d,TOK.findall(c[a:b])) for d,a,b in sorted(bl,key=lambda x:x[0]) if d<=date]
refs=set(); 
for f in glob.glob(G+'/common/government_reforms/*.txt')+glob.glob(G+'/common/religions/*.txt'): refs|=set(re.findall(r'(?m)^\t?([a-z_]+)[ \t]*=[ \t]*\{',rd(f)))
n=0; after=0
for r,_,fs in os.walk(MOD):
    for x in fs:
        p=os.path.join(r,x); rel=os.path.relpath(p,MOD); t=rd(p)
        c=blank_comments(re.sub(r'"[^"\n]*"','""',t))
        if x.endswith('.txt') and c.count('{')!=c.count('}'):
            v=blank_comments(re.sub(r'"[^"\n]*"','""',rd(G+'/'+rel))) if os.path.exists(G+'/'+rel) else ''
            if v.count('{')-v.count('}')!=c.count('{')-c.count('}'): bad+=1; print('BRACES',rel)
        if rel.startswith('history'):
            n+=1; v=rd(os.path.join(G,rel))
            if seq(v,(1444,11,11))!=seq(t,(1444,11,11)): bad+=1; print('1444 CHANGED',rel)
            if len(blocks(t))<len(blocks(v)): bad+=1; print('LOST BLOCK',rel)
            for k in re.findall(r'(?:add_government_reform|religion)[ \t]*=[ \t]*(\w+)',blank_comments(t)):
                if k not in refs: bad+=1; print('UNKNOWN',k,rel)
            if 'set_legacy_government' in blank_comments(t): bad+=1; print('LEGACY SHIM LEFT',rel)
used=set(); setf=set()
for r,_,fs in os.walk(MOD):
    for x in fs:
        t=blank_comments(rd(os.path.join(r,x))); used|=set(re.findall(r'has_global_flag = (lsd_start_\d+)',t)); setf|=set(re.findall(r'set_global_flag = (lsd_start_\d+)',t))
        if x.startswith('lsd') and 'start_date' in t: bad+=1; print('start_date USED',x)
if used!=setf: bad+=1; print('FLAG MISMATCH',used^setf)
print(len(used),'start flags used and set')   # flags used
print(f'{n} history files checked, {bad} problems')
sys.exit(bool(bad))
