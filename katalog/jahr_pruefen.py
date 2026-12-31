import duckdb,json,re,unicodedata,sys
from collections import Counter
S=json.load(open('/home/user/ballern/hit/songs.json'))
have={(s['t'],s['a']) for s in S}
sys.argv=['x','zahl'];
for l in open('/home/user/ballern/katalog/mehr.txt'):
    if not l.strip():continue
    h,x=l.strip().split(': ',1);k,g,c=h.split(' ',2)
    for z in x.split('; '):
        a,r=z.split(' - ',1);t,y=r.rsplit(' ',1)
        if (t,a) not in have:S.append(dict(t=t,a=a,y=int(y)))
def nm(s):
    s=(s or '').lower().replace('ß','ss').replace('ı','i').replace('&','and').replace('’',"'");s2=re.sub(r'\(.*?\)|\[.*?\]','',s);s=s2 if s2.strip() else s
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s))
def an(a):
    a=re.split(r' & (?!the|his|garf|fire|gang)|, (?!wind|the)| feat',a,flags=re.I)[0];n=nm(a);return n[3:] if n.startswith('the') else n
d=duckdb.connect();d.sql("set memory_limit='6GB'")
d.sql(r"create macro nz(s) as regexp_replace(strip_accents(lower(replace(replace(replace(case when trim(regexp_replace(s,'\(.*?\)|\[.*?\]','','g'))='' then s else regexp_replace(s,'\(.*?\)|\[.*?\]','','g') end,'ß','ss'),'&','and'),'ı','i'))),'[^a-z0-9]','','g')")
d.sql("create table q(i int,t varchar,a varchar)")
d.executemany("insert into q values(?,?,?)",[(i,nm(s['t']),an(s['a'])) for i,s in enumerate(S)])
al=d.sql("""with x as (select nz(title) t,regexp_replace(nz(artist),'^the','') a,released_year y,album,status from read_parquet(['s0.parquet','s1.parquet','s2.parquet']) where released_year>1940)
 select q.i,x.y,x.album,x.status from x join q on x.t=q.t and starts_with(x.a,q.a)""").fetchall()
sg=d.sql("""with r as (select id,name,artist_credit from 'release_group.parquet' where type in (2,3)),
 x as (select nz(r.name) t,regexp_replace(nz(c.name),'^the','') a,m.first_release_date_year y from r join 'release_group_meta.parquet' m on m.id=r.id join 'artist_credit.parquet' c on c.id=r.artist_credit where m.first_release_date_year is not null)
 select q.i,min(x.y) from x join q on (x.t=q.t or starts_with(x.t,q.t) and length(q.t)>7) and starts_with(x.a,q.a) group by 1""").fetchall()
hot={}
for w in json.load(open('hot100.json')):
    for e in w['data']:
        k=(nm(e['song']),e['artist']);y=int(w['date'][:4])
        if k not in hot or y<hot[k]:hot[k]=y
H={}
for (t,a),y in hot.items():H.setdefault(t,[]).append((nm(a),y))
A={}
for i,y,alb,st in al:
  if y!=1970:A.setdefault(i,Counter())[y]+=1
G=dict(sg);out=[]
for i,s in enumerate(S):
    c=A.get(i,Counter());m=min(c) if c else None;m2=min((y for y in c if c[y]>1),default=None)
    h=min((y for a,y in H.get(nm(s['t']),[]) if an(s['a']) in a),default=None)
    out.append(dict(t=s['t'],a=s['a'],y=s['y'],single=G.get(i),alle=m,alle2=m2,n=sum(c.values()),us=h))
json.dump(out,open('jahr.json','w'),ensure_ascii=False)

lo,hi,ok,no=[],[],0,[]
for o in out:
    v=[x for x in (o['single'],o['alle2'],o['us']) if x]
    if not v:no.append(o);continue
    b=min(v);o['best']=b
    if b==o['y']:ok+=1
    else:(lo if b<o['y'] else hi).append(o)
json.dump(out,open('jahr.json','w'),ensure_ascii=False)
print('gleich',ok,'von',len(out),'ohne',[(o['a'],o['t'],o['y'],o['alle']) for o in no])
f=lambda o:f"{o['y']} {o['a'][:18]}-{o['t'][:26]} S{o['single'] or '-'} A{o['alle'] or '-'}/{o['alle2'] or '-'} U{o['us'] or '-'}"
print('FRUEHER',len(lo));print('\n'.join(map(f,lo)));print('SPAETER',len(hi));print('\n'.join(map(f,hi)))
