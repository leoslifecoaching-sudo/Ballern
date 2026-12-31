"""Setzt die nach dem Abgleich (jahr_pruefen.py) korrigierten Jahre in hit/songs.json."""
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));S=json.load(open('../hit/songs.json'))
for l in open('jahre.txt'):
    y,a,t=[x.strip() for x in l.split('|')];n=0
    for s in S:
        if s['a']==a and s['t'].startswith(t):
            n+=1
            if s['y']!=int(y):print(a,t,s['y'],'->',y);s['y']=int(y)
    if not n:print('fehlt:',a,t)
S.sort(key=lambda s:s['y']);open('../hit/songs.json','w').write('[\n'+',\n'.join(json.dumps(s,ensure_ascii=False) for s in S)+']\n')
