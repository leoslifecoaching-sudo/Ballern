"""Traegt das Herkunftsland (Feld c) in hit/songs.json ein. Nicht genannt: deutsch = Deutschland, sonst USA."""
import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
m={a:l.split(': ',1)[0] for l in open('bau/laender.txt') if l.strip() for a in l.strip().split(': ',1)[1].split('; ')}
S=json.load(open('hit/songs.json'));A={s['a'] for s in S}
print('unbekannt:',[a for a in m if a not in A])
print('USA:',sorted({s['a'] for s in S if s['a'] not in m and s['l']=='i'}))
for s in S:s['c']=m.get(s['a']) or ('Deutschland' if s['l']=='d' else 'USA')
open('hit/songs.json','w').write('[\n'+',\n'.join(json.dumps(s,ensure_ascii=False) for s in S)+']\n')
