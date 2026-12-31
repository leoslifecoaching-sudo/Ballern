import json,re
from collections import Counter
from merge import *
have={(nm(s['t'])) for s in base};out=[];tot=set()
for i,(n,k,g) in enumerate(A):
    try:D=json.load(open(f'dz/{i}.json'))['data']
    except Exception:continue
    m=I[n];seen=set();c=0
    ys={}
    for x in rows(i):
        if x.get('releaseDate') and nm(n) in nm(x['artistName']):ys.setdefault(nm(x['trackName']),[]).append(int(x['releaseDate'][:4]))
    for j,d in enumerate(sorted(D,key=lambda d:-d['rank'])):
        t=d['title_short'];q=nm(t)
        if q in seen or q in have or junk.search(d['title']) or d['artist']['name'].lower()!=n.lower() and nm(d['artist']['name'])!=nm(n):continue
        e=m.get(q)
        if not e or len(q)<2:continue
        if d['rank']<(300000 if g=='d' else 550000) and c>=2:continue
        seen.add(q);v=ys[q]
        if (q,nm(n)) in tot:continue
        tot.add((q,nm(n)));cm=Counter(v).most_common(1)[0][0]
        x=e['x'];out.append(dict(y=e['y'],m=cm,t=re.sub(r'\s*[\(\[](feat|with|from|remaster|radio|single|album|\d{4}).*$','',x['trackName'],flags=re.I).strip(),a=n,l=g,k=k,p=x['previewUrl'],u=x['trackViewUrl'].split('&uo')[0]))
        c+=1
        if c>=(4 if g=='i' else 5):break
json.dump(out,open('new.json','w'),ensure_ascii=False)
print(len(out),Counter((o['k'],o['l']) for o in out))
