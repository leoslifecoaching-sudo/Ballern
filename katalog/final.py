import json,re
from collections import Counter
from merge import *
new=json.load(open('new.json'));by={}
for x in new:by.setdefault(x['a'],[]).append(x)
B=[]
hitn=0
clean=lambda t:re.sub(r'\s*[\(\[](?=[^()\[\]]*(remaster|version|edit|mix|short|pt\.|akustik|a cappella|7"|extended|replay|speci|alternate|sped|theme|stranger|spider|orig|cappella|short))[^()\[\]]*[\)\]]','',t,flags=re.I).strip()
for s in base:
    n=s['a'].split(' & ')[0];m=next((I[k] for k in I if k.lower() in(n.lower(),s['a'].lower())),{});e=m.get(nm(s['t']))
    if e:s=dict(s,p=e['x']['previewUrl'],u=e['x']['trackViewUrl'].split('&uo')[0]);hitn+=1
    B.append(s)
bad=[];have={(nm(s['t']),nm(s['a'])) for s in B};c=0
for l in open('wahl.txt'):
    a,r=l.strip().split(': ',1)
    for z in r.split('; '):
        q,y=z.rsplit(' ',1);f=[x for x in by.get(a,[]) if nm(x['t']).startswith(nm(q)) or x['t'].lower().startswith(q.lower())]
        if not f:bad.append(z+'@'+a);continue
        x=f[0];
        if len(f)>1:x=min(f,key=lambda x:len(x['t']))
        key=(nm(x['t']),nm(a))
        if key in have:bad.append('dup '+z);continue
        have.add(key);c+=1
        if re.search(r'sped up|recall|re-?record',x['t'],re.I):bad.append('version '+x['t'])
        B.append(dict(y=int(y),t=clean(x['t']),a=a,l=x['l'],k=x['k'],p=x['p'],u=x['u']))
B.sort(key=lambda s:s['y'])
open('../hit/songs.json','w').write('[\n'+',\n'.join(json.dumps(s,ensure_ascii=False) for s in B)+']\n')
print(len(B),'neu',c,'preview alt',hitn,bad);print(Counter((s['k'],s['l']) for s in B),Counter(s['y']//10*10 for s in B))
