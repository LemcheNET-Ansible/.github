"""Draw mark.svg, lockup.svg and lockup-dark.svg.

Letters become outlines, so no font is needed to show them.
Usage: python3 build.py <output directory> <Roboto Slab Bold> <Noto Sans Mono Regular>
Needs fontTools, and brotli for .woff2 fonts.
"""
import pathlib,sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
out=pathlib.Path(sys.argv[1]); slab,mono=sys.argv[2:4]
BLUE,PANEL,TEAL,AMBER='#2244c2','#31302e','#5ab5b8','#ffbf39'
MARK=f'''<rect width="60" height="60" rx="10" fill="{BLUE}"/>
<rect x="6" y="6" width="48" height="48" rx="4" fill="{PANEL}"/>
<circle cx="13" cy="13" r="3" fill="#fff"/>
<path d="M20 20 30 30 20 40" fill="none" stroke="{TEAL}" stroke-width="5"/>
<rect x="35" y="35" width="7" height="7" fill="{AMBER}"/>'''
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>Lemche.NET Ansible</title>\n{body}\n</svg>\n'
def text(s,f,size,cx,base,gap=0):
    f=TTFont(f);c,g,h=f.getBestCmap(),f.getGlyphSet(),f['hmtx'];k=size/f['head'].unitsPerEm
    n=[c[ord(ch)] for ch in s];w=sum(h[i][0]*k+gap for i in n)-gap;x=cx-w/2;d=[]
    for i in n:
        p=SVGPathPen(g,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));g[i].draw(TransformPen(p,(k,0,0,-k,x,base)));d.append(p.getCommands());x+=h[i][0]*k+gap
    return ''.join(d),w
def lockup(ink):
    a,_=text('Lemche.NET',slab,14.3,45,79);b,w=text('ANSIBLE',mono,9.6,45,90,.5)
    x=45-w/2
    return svg(90,98,f'<g transform="translate(15 1)">{MARK}</g>\n<path fill="{ink}" d="{a}"/>\n<path fill="{ink}" d="{b}"/>\n<path fill="{BLUE}" d="M{x:.2f} 93.6H45v1.3H{x:.2f}z"/><path fill="{TEAL}" d="M45 93.6H{45+w/2:.2f}v1.3H45z"/>')
(out/'mark.svg').write_text(svg(60,60,MARK))
(out/'lockup.svg').write_text(lockup(PANEL)); (out/'lockup-dark.svg').write_text(lockup('#ececec'))
