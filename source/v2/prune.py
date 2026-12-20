import json,re
d=json.load(open('data.json'))
KEEP=["pk","in","af","ir","sa","bd","lk","np","tr","ae","qa","kw","iq","jo","id","eg","ng","ke","za","ma","dz","et","gh","gb","de","fr","it","es","ru","nl","pl"]
CAP={"in":450}
PRIO={"News":0,"Drama & Entertainment":1,"Movies":2,"Sports":3,"Kids":4,"Music":5,"General":6,"Religious":7}
out={};stats={}
for cc in KEEP:
    seen=set();rows=[]
    for i,x in enumerate(d[cc]):
        if x.get('g'): continue
        if not (x.get('l') or x.get('l2')): continue
        s=[u for u in x['s'] if u.startswith('https:')]
        if not s and not x.get('y'): continue
        k=x['n'].strip().lower()
        if k in seen: continue
        seen.add(k)
        y=dict(x); y['s']=s
        rows.append((i,y))
    n0=len(rows)
    cap=CAP.get(cc)
    if cap and len(rows)>cap:
        def qh(y):
            m=re.match(r'(\d+)p',y.get('q',''));return int(m.group(1)) if m else (480 if y.get('y') else 0)
        pick=sorted(rows,key=lambda r:(PRIO.get(r[1]['c'],6),-min(qh(r[1]),1080),r[0]))[:cap]
        rows=sorted(pick,key=lambda r:r[0])
    out[cc]=[r[1] for r in rows]
    stats[cc]=(len(d[cc]),n0,len(out[cc]))
for k,v in stats.items(): print(k,v)
print(sum(v[2] for v in stats.values()),'channels',len(out),'countries')
json.dump(out,open('data.min.json','w'),separators=(',',':'),ensure_ascii=False)
