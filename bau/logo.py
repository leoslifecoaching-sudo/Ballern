"""Zeichnet das HustleBro-Logo: weiße Schrift, in ein grünes Schild geschnitzt. Das letzte o ist ein gelbes Gesicht mit Sonnenbrille."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__))
f=TTFont(H+"/../../morningshow2grow-links/fonts/anton-latin.woff2");gs=f.getGlyphSet();cm=f.getBestCmap();U=f["head"].unitsPerEm
GR,DU,HE="#075c33","#04391f","#1f8a55"
def text(t,x,y,s):
    o="";k=s/U
    for c in t:
        g=gs[cm[ord(c)]];p=SVGPathPen(gs,lambda v:f"{v:.1f}");g.draw(TransformPen(p,(k,0,0,-k,x,y)));o+=p.getCommands();x+=g.width*k+s*.014
    return o,x
def brille(c):
    return f'<g transform="rotate(-6)"><path d="M-50-20H50V-9H46C45 12 34 19 23 19 11 19 4 10 3-5H-3C-4 10-11 19-23 19-34 19-45 12-46-9H-50Z" fill="{c}"/><path d="M-37-10l11 0-12 15ZM12-10l11 0-12 15Z" fill="#fff" opacity=".7"/><path d="M-10 36Q8 42 20 29" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/></g>'
def kreis(x,y,r):return f"M{x-r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z"
def schnitz(i,d,fa,t):
    """Vertiefung: helle Kante unten rechts, Schatten oben links innen"""
    return f'<path d="{d}" fill="{HE}" transform="translate({t*.55:.1f} {t*.6:.1f})"/><clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})"><path d="{d}" fill="{DU}"/><path d="{d}" fill="{fa}" transform="translate({t*.8:.1f} {t:.1f})"/></g>'
def o(i,x,y,r,t):return schnitz(i,kreis(x,y,r),"#f2c230",t)+f'<g transform="translate({x+t*.4:.1f} {y+t*.5:.1f}) scale({r/62:.3f})">{brille(GR)}</g>'
def svg(w,h,b):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="HustleBro">{b}</svg>'
# Schriftzug als Schild
d,x=text("HustleBr",34,206,200);r=64;W=x+2*r+38
logo=svg(W,244,f'<rect width="{W:.0f}" height="244" rx="44" fill="{GR}"/><rect x="7" y="7" width="{W-14:.0f}" height="230" rx="38" fill="none" stroke="{HE}" stroke-width="3"/>'+schnitz("a",d,"#fff",7)+o("b",x+r+2,206-r,r,7))
# App-Symbol, zwei Zeilen, alles Wichtige im mittleren Kreis
a,xa=text("Hustle",0,0,150);b,xb=text("Br",0,0,150);rr=48
a,_=text("Hustle",(512-xa)/2,246,150);bx=(512-(xb+2*rr+4))/2;b,e=text("Br",bx,402,150)
icon=svg(512,512,f'<rect width="512" height="512" fill="{GR}"/>'+schnitz("a",a+b,"#fff",6)+o("b",e+rr+3,402-rr,rr,6))
def w(p,t):open(H+"/../"+p,"w").write(t)
w("hustlebro/logo.svg",logo);w("denker/logo.svg",logo);w("hustlebro/app.svg",icon)
w("denker/gesicht.svg",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 120 120">{brille(GR)}</svg>')
