"""Zeichnet das Logo der Spielefabrik: eine kleine Fabrik mit Play-Zeichen, daneben der Name in zwei Zeilen."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__))
f=TTFont(H+"/../../morningshow2grow-links/fonts/anton-latin.woff2");gs=f.getGlyphSet();cm=f.getBestCmap();U=f["head"].unitsPerEm
GR,GE,HI="#075c33","#f2c230","#f0ece3"
def text(t,x,y,s):
    o="";k=s/U
    for c in t:
        g=gs[cm[ord(c)]];p=SVGPathPen(gs,lambda v:f"{v:.1f}");g.draw(TransformPen(p,(k,0,0,-k,x,y)));o+=p.getCommands();x+=g.width*k+s*.012
    return o,x
def fabrik(wand,zeichen):
    """100 mal 100: Schornstein, zwei Sägezähne, Play-Zeichen"""
    return f'<path d="M12 90V16H30V46L56 28V46L82 28H88V90Z" fill="{wand}" stroke="{wand}" stroke-width="6" stroke-linejoin="round"/><path d="M42 56V82L64 69Z" fill="{zeichen}" stroke="{zeichen}" stroke-width="5" stroke-linejoin="round"/>'
def svg(b,v):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}" role="img" aria-label="Spielefabrik">{b}</svg>'
a,x1=text("Spiele",218,96,110);b,x2=text("fabrik",218,202,110)
logo=svg(f'<g transform="translate(-14 -6) scale(2.2)">{fabrik(GR,GE)}</g><path d="{a+b}" fill="{GR}"/>',f"0 0 {max(x1,x2)+4:.0f} 212")
icon=svg(f'<rect width="512" height="512" fill="{GE}"/><g transform="translate(106 90) scale(3)">{fabrik(GR,GE)}</g>',"0 0 512 512")
def w(p,t):open(H+"/../"+p,"w").write(t)
w("hustlebro/logo.svg",logo);w("denker/logo.svg",logo);w("hustlebro/app.svg",icon)
w("denker/gesicht.svg",svg(f'<g transform="translate(-37 -40) scale(.74)">{fabrik(GR,GE)}</g>',"-60 -60 120 120"))
