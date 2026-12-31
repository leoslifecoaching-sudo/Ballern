import json,re,os,unicodedata
A=json.load(open('A.json'));base=json.load(open('base.json'))
def nm(s):
    s=s.lower().replace('ß','ss');s2=re.sub(r'\(.*?\)|\[.*?\]','',s);s=s2 if s2.strip() else s
    s=re.sub(r'\s+-\s+.*$','',s);return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s))
junk=re.compile(r'karaoke|tribute|instrumental|cover|remix|\blive\b|made famous|originally|medley|sped|slowed|acoustic|akustik|demo|version|christmas|weihnacht|xmas|santa|holiday|intro|interlude|skit',re.I)
def rows(i,strict=True):
    f=f'it/{i}.json'
    if not os.path.exists(f):return []
    try:return json.load(open(f))['results']
    except Exception:return []
def idx(i,name):
    m={}
    for x in rows(i):
        if not x.get('previewUrl') or not x.get('releaseDate'):continue
        if nm(name) not in nm(x['artistName']) :continue
        if re.search(r'karaoke|tribute|\blive\b|remix|instrumental',x['trackName']+' '+x.get('collectionName',''),re.I):
            continue
        k=nm(x['trackName']);y=int(x['releaseDate'][:4])
        e=m.setdefault(k,dict(y=y,x=x));
        if y<e['y']:e['y']=y;e['x']=x
    return m
I={n:idx(i,n) for i,(n,_,_) in enumerate(A)}
if __name__=='__main__':
    d=[];miss=0
    for s in base:
        n=s['a'].split(' & ')[0];m=next((I[k] for k in I if k.lower()==n.lower() or k.lower()==s['a'].lower()),{})
        e=m.get(nm(s['t']))
        if not e:miss+=1;continue
        if e['y']!=s['y']:d.append((s['y'],e['y'],s['t'],s['a'],e['x']['collectionName'][:40]))
    print('leer',sum(not v for v in I.values()),'miss',miss,'diff',len(d))
    for x in d:print(*x,sep='|')
