"""Baut die HustleBro-App in die Website: python3 bau/app.py ../morningshow2grow-links
/hustlebro/ = Menü, /hustlebro/<spiel>/ = Spiele. /denker/ bleibt für alte Links und leitet Browser weiter, /hit/ bleibt als eigene Adresse."""
import os,shutil,sys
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
tausch(Z+"/hustlebro/hit/index.html",[('app-title" content="Hit-Jahrgang"','app-title" content="HustleBro"'),("Das Löwen-Symbol auf dem Home-Bildschirm öffnen und auf","Auf dem Home-Bildschirm HustleBro öffnen, „Hit-Jahrgang“ wählen und auf"),("Öffne jetzt das Löwen-Symbol auf dem Home-Bildschirm und tippe dort auf","Öffne jetzt HustleBro auf dem Home-Bildschirm, wähle „Hit-Jahrgang“ und tippe dort auf")])
ordner(H+"/hit",Z+"/hit");ordner(H+"/denker",Z+"/denker")
tausch(Z+"/denker/index.html",[('<meta name="robots"','<script>if(!navigator.standalone&&!matchMedia("(display-mode:standalone),(display-mode:fullscreen)").matches)location.replace("/hustlebro/denker/"+location.hash)</script><meta name="robots"')])
