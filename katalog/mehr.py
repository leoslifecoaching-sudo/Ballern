"""Sucht die Lieder aus mehr.txt einzeln bei Apple (mehr.py hol NR ANZAHL) und haengt sie an hit/songs.json an (mehr.py bau)."""
import json,os,re,sys,time
from subprocess import run
from unicodedata import normalize
L=[]
for l in open('mehr.txt'):
    if not l.strip():continue
    h,x=l.strip().split(': ',1);k,g,c=h.split(' ',2)
    for z in x.split('; '):
        a,r=z.split(' - ',1);t,y=r.rsplit(' ',1);L.append(dict(k=k,l=g,c=c,a=a,t=t,y=int(y)))
def nm(s):
    s=s.lower().replace('ß','ss').replace('ı','i');s2=re.sub(r'\(.*?\)|\[.*?\]','',s);s=s2 if s2.strip() else s
    return re.sub('[^a-z0-9]','',normalize('NFKD',s))
junk=re.compile(r'karaoke|tribute|instrumental|cover|remix|\blive\b|made famous|originally|medley|sped|slowed|acoustic|akustik|workout|mixed|re-?record|in the style',re.I)
fn=lambda s:'m/'+nm(s['a'])[:30]+'_'+nm(s['t'])[:40]+'.json'
if sys.argv[1]=='hol':
    os.makedirs('m',exist_ok=True);W,M=int(sys.argv[2]),int(sys.argv[3])
    for i,s in enumerate(L):
        if i%M!=W or os.path.exists(fn(s)):continue
        for t in range(40):
            o=run(['curl','-s','-m','20','-G','https://itunes.apple.com/search','-w','\n%{http_code}','--data-urlencode','term='+s['a']+' '+s['t'],'-d','media=music&entity=song&country=DE&limit=25'],capture_output=True,text=True).stdout
            b,_,c=o.rpartition('\n')
            if c=='200':open(fn(s),'w').write(b);break
            time.sleep(.8)
        else:print('fail',s['a'],s['t'],flush=True)
        time.sleep(.6)
else:
    S=json.load(open('../hit/songs.json'));K={(nm(s['t']),nm(s['a'])[:8]) for s in S};n=0
    for s in L:
        if (nm(s['t']),nm(s['a'])[:8]) in K:print('schon da:',s['a'],s['t']);continue
        try:R=json.load(open(fn(s)))['results']
        except Exception:print('nicht geholt:',s['a'],s['t']);continue
        a=nm(s['a'].split(' & ')[0]);t=nm(s['t']);T=s['t']+s['a']
        ok=[x for x in R if x.get('previewUrl') and a in nm(x['artistName']) and (nm(x['trackName'])==t or nm(x['trackName']).startswith(t)) and not(junk.search(x['trackName']+' '+x.get('collectionName','')) and not junk.search(T))]
        if not ok:print('kein Treffer:',s['a'],s['t'],[x['artistName']+' - '+x['trackName'] for x in R[:2]]);continue
        x=min(ok,key=lambda x:(nm(x['trackName'])!=t,len(x['trackName'])));y=min(int(x['releaseDate'][:4]) for x in ok)
        if y<s['y']:print('JAHR',s['a'],s['t'],s['y'],'Apple',y)
        K.add((t,nm(s['a'])[:8]));n+=1;S.append(dict(y=s['y'],t=s['t'],a=s['a'],l=s['l'],k=s['k'],p=x['previewUrl'],u=x['trackViewUrl'].split('&uo')[0],c=s['c']))
    B={'Usher','Stevie Wonder','Aretha Franklin','Alicia Keys','Amy Winehouse','Ben E. King','Beyoncé','Fugees'};LA={'Bob Marley & The Wailers','Luis Fonsi','Michel Teló','Las Ketchup','Los del Rio'}
    for s in S:s['k']='b' if s['a'] in B else 'l' if s['a'] in LA else s['k']
    S.sort(key=lambda s:s['y']);print('neu',n,'gesamt',len(S))
    if sys.argv[-1]=='ja':open('../hit/songs.json','w').write('[\n'+',\n'.join(json.dumps(s,ensure_ascii=False) for s in S)+']\n')
