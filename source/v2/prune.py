import json,re,glob,os
base=json.load(open('data.json'))
names=json.load(open('zx_names.json'))
ZD='/home/claude/haroon07-sys/zepix/data/'
KEEP=["pk","in","af","ir","sa","bd","lk","np","tr","ae","qa","kw","iq","jo","id","eg","ng","ke","za","ma","dz","et","gh","gb","de","fr","it","es","ru","nl","pl"]
NEW=[c for c in sorted(names) if c not in KEEP and os.path.exists(ZD+c+'.json')]
CAP={}; NEWCAP=None; MAXS=4
PRIO={"News":0,"Drama & Entertainment":1,"Movies":2,"Sports":3,"Kids":4,"Music":5,"General":6,"Religious":7}
def qh(y):
    m=re.match(r'(\d+)p',y.get('q',''));return int(m.group(1)) if m else 0
def nk(n): return re.sub(r'[^a-z0-9]','',re.sub(r'\b(hd|sd|fhd|tv|channel)\b','',n.lower()))
def build(cc,src,cap):
    groups={};order=[]
    for i,x in enumerate(src):
        if x.get('g'): continue
        if not (x.get('l') or x.get('l2')): continue
        s=[u for u in x['s'] if u.startswith('https:')]
        yt=x.get('y') or []
        if not s and not yt: continue
        k=nk(x['n']) or x['n'].lower()
        if k in groups:
            g=groups[k]
            for u in s:
                if u not in g['s']: g['s'].append(u)
            for v in yt:
                if v not in g.setdefault('y',[]): g['y'].append(v)
            if not g.get('q') and x.get('q'): g['q']=x['q']
            continue
        y=dict(x); y['s']=list(dict.fromkeys(s))
        if yt: y['y']=list(yt)
        groups[k]=y; order.append(k)
    rows=[groups[k] for k in order]
    for r in rows: r['s']=r['s'][:MAXS]
    MUST=("Kids","Drama & Entertainment")
    must=[r for r in rows if r.get('c') in MUST]; rest=[r for r in rows if r.get('c') not in MUST]
    keep=[r for r in rows if r.get('c') in ('Kids','Drama & Entertainment')]
    if cap and len(rows)>cap:
        keep=max(0,cap-len(must)); idx0={id(r):i for i,r in enumerate(rows)}
        rest=sorted(rest,key=lambda r:(-min(len(r['s'])+len(r.get('y',[])),3),PRIO.get(r.get('c'),6),-min(qh(r),1080),idx0[id(r)]))[:keep]
        rows=sorted(must+rest,key=lambda r:idx0[id(r)])
    return rows
    keep=[r for r in rows if r.get('c') in ('Kids','Drama & Entertainment')]
    if cap and len(rows)>cap:
        # more fallback streams first, then category usefulness, then quality, keep original order for ties
        idx={id(r):i for i,r in enumerate(rows)}
        rest=[r for r in rows if r not in keep]
        rest=sorted(rest,key=lambda r:(-min(len(r['s'])+len(r.get('y',[])),3),PRIO.get(r.get('c'),6),-min(qh(r),1080),idx[id(r)]))[:max(0,cap-len(keep))]
        rows=keep+rest
        rows.sort(key=lambda r:idx[id(r)])
    return rows
out={};st={}
for cc in KEEP:
    out[cc]=build(cc,base[cc],CAP.get(cc)); st[cc]=len(out[cc])
for cc in NEW:
    rows=build(cc,json.load(open(ZD+cc+'.json')),NEWCAP)
    if rows: out[cc]=rows; st[cc]=len(rows)
tot=sum(st.values()); multi=sum(1 for v in out.values() for r in v if len(r['s'])+len(r.get('y',[]))>=2)
print(len(out),'countries',tot,'channels','with 2+ sources:',multi)
import re as _re
ex=json.load(open('in_extra.json'))
have={nk(c['n']) for c in out['in']}
for e in ex:
    if nk(e['n']) not in have: out['in'].append(e); st['in']+=1
BADQ=_re.compile(r'[?&](token|ticket|hdnts|hmac|auth)=',_re.I)
json.dump(out,open('data.min.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump({c:[names[c][0],names[c][1]] for c in NEW if c in out},open('newmeta.json','w'),ensure_ascii=False)
print(st['pk'],st['in'],[ (c,st[c]) for c in NEW[:12]])
