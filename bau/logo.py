"""Zeichnet das HustleBro-Logo: Schriftzug als Pfade, das letzte o ist eine Schallplatte mit Sonnenbrille."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__))
f=TTFont(H+"/../../morningshow2grow-links/fonts/anton-latin.woff2");gs=f.getGlyphSet();cm=f.getBestCmap();U=f["head"].unitsPerEm
def text(t,x,y,s):
    o="";k=s/U
    for c in t:
        g=gs[cm[ord(c)]];p=SVGPathPen(gs,lambda v:f"{v:.1f}");g.draw(TransformPen(p,(k,0,0,-k,x,y)));o+=p.getCommands();x+=g.width*k+s*.012
    return o,x
def gesicht():
    return '''<g transform="rotate(-6)"><path d="M-50-20H50V-9H46C45 12 34 19 23 19 11 19 4 10 3-5H-3C-4 10-11 19-23 19-34 19-45 12-46-9H-50Z" fill="#141816"/><path d="M-37-10l11 0-12 15ZM12-10l11 0-12 15Z" fill="#f0ece3" opacity=".75"/><path d="M-10 36Q8 42 20 29" fill="none" stroke="#141816" stroke-width="6" stroke-linecap="round"/></g>'''
def platte(cx,cy,r,rillen=5):
    """Schallplatte mit Gesicht, r = Radius"""
    q=r/100;L=lambda d:f'transform="translate({cx:.1f} {cy:.1f}) scale({q:.4f})"'
    ri="".join(f'<circle r="{66+i*(30/rillen):.0f}" fill="none" stroke="#3a423d" stroke-width="2"/>' for i in range(rillen))
    return f'''<g {L(0)}><circle r="100" fill="#141816"/>{ri}<circle r="58" fill="#f2c230"/>
{gesicht()}</g>'''
a,x=text("Hustle",14,196,200);b,x=text("Br",x+2,196,200);r=76
W=x+2*r+18
logo=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 230" role="img" aria-label="HustleBro"><g transform="rotate(-2 {W/2:.0f} 115)"><path d="{a}" fill="#075c33"/><path d="{b}" fill="#1c231f"/>{platte(x+r+2,196-r+4,r)}</g></svg>'
icon=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240">%s{platte(120,120,106)}</svg>'
for d in("denker","hustlebro"):
    os.makedirs(H+"/../"+d,exist_ok=True)
open(H+"/../hustlebro/logo.svg","w").write(logo)
open(H+"/../hustlebro/app.svg","w").write(icon%'<path d="M0 0h240v240H0z" fill="#e8e4da"/>')
open(H+"/../denker/logo.svg","w").write(logo)
open(H+"/../denker/gesicht.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -60 120 120">{gesicht()}</svg>')
