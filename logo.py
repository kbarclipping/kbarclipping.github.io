from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import math
f=TTFont('node_modules/@fontsource/sedgwick-ave-display/files/sedgwick-ave-display-latin-400-normal.woff2')
gs=f.getGlyphSet();cm=f.getBestCmap()
def word(t,cx,cy,w,rot):
  def draw(pen,T):
    x=0
    for c in t:
      g=gs[cm[ord(c)]];g.draw(TransformPen(pen,(T[0],T[1],T[2],T[3],T[0]*x+T[4],T[1]*x+T[5])));x+=g.width
  b=BoundsPen(gs);draw(b,(1,0,0,1,0,0));x0,y0,x1,y1=b.bounds
  s=w/(x1-x0);r=math.radians(rot);a,bb=math.cos(r)*s,math.sin(r)*s;c,d=bb,-a
  mx,my=(x0+x1)/2,(y0+y1)/2
  p=SVGPathPen(gs,ntos=lambda v:str(round(v)));draw(p,(a,bb,c,d,cx-a*mx-c*my,cy-bb*mx-d*my));return p.getCommands()
G,D='#0b7a43','#054a28'
u=lambda c,sw,m='':f'<g fill="{c}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"{m}><use href="#k"/><use href="#b"/></g>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" role="img" aria-label="Logo Kbar Basket"><defs><clipPath id="c"><circle cx="512" cy="512" r="462"/></clipPath><radialGradient id="g" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="#ff9a4d"/><stop offset=".5" stop-color="#ff6a13"/><stop offset="1" stop-color="#d9480a"/></radialGradient><pattern id="p" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><g fill="#b93a05" opacity=".28"><circle cx="6" cy="6" r="3.2"/><circle cx="17" cy="17" r="3.2"/></g></pattern><path id="k" d="{word('KBAR',508,362,690,-7)}"/><path id="b" d="{word('BASKET',516,650,716,-7)}"/></defs>
<circle cx="512" cy="512" r="500" fill="#fff"/><circle cx="512" cy="512" r="486" fill="{G}"/><g clip-path="url(#c)"><path fill="url(#g)" d="M0 0h1024v1024H0z"/><path fill="url(#p)" d="M0 0h1024v1024H0z"/><path transform="rotate(-16 512 512)" fill="none" stroke="{D}" stroke-width="20" d="M512 10V1014M10 512H1014M190 90C360 250 420 380 420 512S360 774 190 934M834 90C664 250 604 380 604 512S664 774 834 934"/></g>
{u(D,60,' transform="translate(12 16)"')}{u(G,60)}{u('#fff',3)}</svg>'''
open('logo.svg','w').write(svg)
