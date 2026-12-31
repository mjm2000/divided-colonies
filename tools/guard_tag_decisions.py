# put "dc_rev_settled = yes" first in the potential of every hand-written decision that changes the tag, and
# "swap_non_generic_missions = yes" after the change, so that the new nation gets its own missions (safe to run again)
import glob,os,re,sys
G=os.path.join(os.environ.get("DC_MOD") or os.path.expanduser("~/.local/share/Paradox Interactive/Europa Universalis IV/mod/divided_colonies"),"decisions/*.txt")
def end(t,i):
    d=0
    while True:
        c=t[i]
        if c=='#':
            i=t.find('\n',i)
        elif c=='{': d+=1
        elif c=='}':
            d-=1
            if d==0: return i
        i+=1
n=s=0
for f in sorted(glob.glob(G)):
    if re.match(r'00_\w+_formables|dc_',os.path.basename(f)): continue
    t=open(f,encoding='latin-1',newline='').read()
    if 'change_tag' not in t: continue
    # every potential block followed by its own decision's change_tag
    out=t; shift=0; hits=0
    for m in re.finditer(r'^[ \t]*potential\s*=\s*\{',t,re.M):
        e=end(t,m.end()-1); nxt=re.compile(r'^[ \t]*potential\s*=\s*\{',re.M).search(t,e)
        body=t[e:nxt.start() if nxt else len(t)]
        if 'change_tag' not in re.sub(r'#.*','',body) or 'dc_rev_settled' in t[m.start():e]: continue
        nl='\r\n' if '\r\n' in t else '\n'
        ins=nl+'\t\t\tdc_rev_settled = yes'
        out=out[:m.end()+shift]+ins+out[m.end()+shift:]; shift+=len(ins); hits+=1
    if hits: open(f,'w',encoding='latin-1',newline='').write(out); n+=hits
    new=re.sub(r'^([ \t]*)(change_tag\s*=\s*\w+)([^\S\r\n]*(?:#[^\r\n]*)?)(\r?\n)(?!\s*swap_non_generic_missions)',r'\1\2\3\4\1swap_non_generic_missions = yes\4',out,flags=re.M)
    if new!=out: open(f,'w',encoding='latin-1',newline='').write(new); s+=1
    if 'dc_rev_settled' not in out: print('NOT GUARDED',os.path.basename(f))
print(n,'decisions guarded,',s,'files given new missions')
