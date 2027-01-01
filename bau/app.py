"""Baut die Spielefabrik-App in die Website: python3 bau/app.py ../morningshow2grow-links
/hustlebro/ = Menü, /hustlebro/<spiel>/ = Spiele. /denker/ bleibt für alte Links und leitet Browser weiter, /hit/ bleibt als eigene Adresse."""
import hashlib,os,re,shutil,subprocess,sys
from datetime import datetime
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));Z=sys.argv[1]
def ordner(a,b):
    os.makedirs(b,exist_ok=True)
    for f in os.listdir(a):
        if os.path.isfile(a+"/"+f):shutil.copy(a+"/"+f,b+"/"+f)
def tausch(p,R):
    t=open(p).read()
    for a,b in R:
        assert a in t,(p,a);t=t.replace(a,b)
    open(p,"w").write(t)
ordner(H+"/hustlebro",Z+"/hustlebro")
for s in("denker","hit"):
    d=Z+"/hustlebro/"+s;ordner(H+"/"+s,d);os.remove(d+"/app.webmanifest")
    tausch(d+"/index.html",[('rel="manifest" href="app.webmanifest"','rel="manifest" href="../app.webmanifest"'),('rel="apple-touch-icon" href="app-180.png"','rel="apple-touch-icon" href="../app-180.png"')])
tausch(Z+"/hustlebro/hit/index.html",[('app-title" content="Ohrwurm"','app-title" content="Spielefabrik"'),("Das Löwen-Symbol auf dem Home-Bildschirm öffnen und auf","Auf dem Home-Bildschirm Spielefabrik öffnen, „Ohrwurm“ wählen und auf"),("Öffne jetzt das Löwen-Symbol auf dem Home-Bildschirm und tippe dort auf","Öffne jetzt die Spielefabrik auf dem Home-Bildschirm, wähle „Ohrwurm“ und tippe dort auf")])
ordner(H+"/hit",Z+"/hit");ordner(H+"/denker",Z+"/denker")
tausch(Z+"/denker/index.html",[('<meta name="robots"','<script>if(!navigator.standalone&&!matchMedia("(display-mode:standalone),(display-mode:fullscreen)").matches)location.replace("/hustlebro/denker/"+location.hash)</script><meta name="robots"')])
# Fernseher haben oft alte Browser: das Musikspiel in ältere Schreibweise übersetzen (npm install, oder ESBUILD=Pfad)
EB=os.environ.get("ESBUILD",H+"/node_modules/.bin/esbuild")
def uebersetze(code,art):return subprocess.run([EB,"--loader="+art,"--target=chrome63","--charset=utf8"]+(["--minify-whitespace"] if art=="js" else []),input=code,capture_output=True,text=True,check=True).stdout
for d in("hustlebro/hit","hit"):
    p=Z+"/"+d+"/index.html";t=open(p).read()
    t=re.sub(r"<style>(.*?)</style>",lambda m:"<style>"+uebersetze(m[1],"css")+"</style>",t,flags=re.S);t=re.sub(r"<script>\n(.*?)</script>",lambda m:"<script>\n"+uebersetze(m[1],"js").replace("</script","<\\/script")+"</script>",t,flags=re.S)
    open(p,"w").write(t);q=Z+"/"+d+"/peerjs.min.js";c=uebersetze(open(q).read(),"js");open(q,"w").write(c)
os.makedirs(Z+"/tv",exist_ok=True)
open(Z+"/tv/index.html","w").write('<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Ohrwurm, großer Bildschirm</title><meta http-equiv="refresh" content="0;url=/hustlebro/hit/#TV"><script>location.replace("/hustlebro/hit/#TV")</script></head><body><a href="/hustlebro/hit/#TV">Weiter zum großen Bildschirm</a></body></html>')
for d in("hustlebro","hustlebro/hit","hit"):shutil.copy(H+"/denker/neu.js",Z+"/"+d+"/neu.js")
for d in("hustlebro/hit","hit"):open(Z+"/"+d+"/neu.js","w").write(uebersetze(open(H+"/denker/neu.js").read(),"js"))
# Versionsstand: Prüfsumme aller Quelldateien, damit die App merkt, wenn es etwas Neues gibt
h=hashlib.md5()
for d in("hustlebro","denker","hit"):
    for f in sorted(os.listdir(H+"/"+d)):h.update(open(H+"/"+d+"/"+f,"rb").read())
h=h.hexdigest()[:10];p=Z+"/hustlebro/stand.txt";alt=open(p).read() if os.path.exists(p) else ""
st=alt if alt.startswith(h) else h+"|"+datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y, %H:%M Uhr")
open(p,"w").write(st)
for d in("hustlebro","hustlebro/hit","hustlebro/denker","hit","denker"):tausch(Z+"/"+d+"/index.html",[('<meta charset="utf-8">','<meta charset="utf-8"><meta name="stand" content="'+st+'">')])
