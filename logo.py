KW,KWW,CW,CY='KBAR',600,'CLIPPING',660
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import math
f=TTFont('node_modules/@fontsource/sedgwick-ave-display/files/sedgwick-ave-display-latin-400-normal.woff2')
gs=f.getGlyphSet();cm=f.getBestCmap()
def word(t,cx,cy,w,rot,sk=0):
  def draw(pen,T):
    x=0
    for c in t:
      g=gs[cm[ord(c)]];g.draw(TransformPen(pen,(T[0],T[1],T[2],T[3],T[0]*x+T[4],T[1]*x+T[5])));x+=g.width
  b=BoundsPen(gs);draw(b,(1,0,0,1,0,0));x0,y0,x1,y1=b.bounds
  s=w/(x1-x0);r=math.radians(rot);co,si=math.cos(r)*s,math.sin(r)*s
  a,bb,c,d=co,si,si+sk*s,-co
  mx,my=(x0+x1)/2,(y0+y1)/2
  T=(a,bb,c,d,cx-a*mx-c*my,cy-bb*mx-d*my)
  p=SVGPathPen(gs,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.'));draw(p,T);return p.getCommands()
k=word(KW,505,345,KWW,-7);c=word(CW,515,CY,740,-7)
G='#0b7a43';GD='#075a31';L='#39c56f';O='#ff6a13'
bg=f'''<circle cx="512" cy="512" r="500" fill="#fff"/><g clip-path="url(#c)"><rect width="1024" height="1024" fill="#fff"/>
<path d="M0 0H1024V250L0 380z" fill="{G}"/><path d="M0 380L1024 250V292L0 422z" fill="{L}"/>
<path d="M0 860L1024 730V1024H0z" fill="{G}"/><path d="M0 818L1024 688V730L0 860z" fill="{L}"/>
<path d="M610 0H760L690 300 545 318z M830 0H880L800 283 752 289z" fill="{GD}"/><path d="M190 1024L250 828 390 810 330 1024z M430 1024L486 798 530 793 474 1024z" fill="{GD}"/></g>
<circle cx="512" cy="512" r="478" fill="none" stroke="{G}" stroke-width="22"/>'''
def w(p,sw):return f'<path d="{p}" transform="translate(9 12)" fill="{GD}" stroke="{GD}" stroke-width="{sw}" stroke-linejoin="round"/><path d="{p}" fill="#fff" stroke="#fff" stroke-width="{sw}" stroke-linejoin="round"/>'
words=w(k,44)+w(c,40)+f'<g fill="{O}" stroke="{O}" stroke-linejoin="round"><path stroke-width="2" d="{k}"/><path stroke-width="2" d="{c}"/></g>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" role="img" aria-label="Logo Kbar Clipping"><defs><clipPath id="c"><circle cx="512" cy="512" r="478"/></clipPath></defs>{bg}{words}</svg>'
open('logo.svg','w').write(svg)
