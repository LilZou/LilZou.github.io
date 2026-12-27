import sys,pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
F=TTFont('/usr/share/fonts/aajohan-comfortaa-fonts/Comfortaa-Bold.otf'); GS=F.getGlyphSet(); CM=F.getBestCmap(); U=F['head'].unitsPerEm
def text(parts,cx,y,size):
    k=size/U; x=0; o=''
    for t,c in parts:
        for ch in t:
            g=GS[CM[ord(ch)]]; p=SVGPathPen(GS); g.draw(p); o+=f'<path transform="translate({x} 0)" fill="{c}" d="{p.getCommands()}"/>'; x+=g.width
    return f'<g transform="translate({cx-x*k/2:.1f} {y}) scale({k:.5f} {-k:.5f})">{o}</g>'
out=pathlib.Path(sys.argv[1])
O='#22304a'; G='#8fa9c4'; GD='#7391b0'; P='#f3b6b0'
ele=f'''
<g stroke="{O}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round">
 <path d="M300 230 C200 110 50 150 50 310 C50 450 150 540 270 470 Z" fill="{G}"/>
 <path d="M500 230 C600 110 750 150 750 310 C750 450 650 540 530 470 Z" fill="{G}"/>
 <path d="M275 262 C205 190 105 215 105 315 C105 410 175 465 250 425 Z" fill="{P}" stroke="none"/>
 <path d="M525 262 C595 190 695 215 695 315 C695 410 625 465 550 425 Z" fill="{P}" stroke="none"/>
 <path d="M400 130 C520 130 580 220 575 330 C668 375 650 545 400 570 C150 545 132 375 225 330 C220 220 280 130 400 130 Z" fill="{G}"/>
 <path d="M370 135 C365 105 350 95 335 90 M400 130 C400 100 402 90 410 75 M428 135 C435 110 450 100 465 98" fill="none" stroke-width="11"/>
</g>
<ellipse cx="232" cy="428" rx="38" ry="26" fill="{P}"/><ellipse cx="568" cy="428" rx="38" ry="26" fill="{P}"/>
<g fill="{O}"><ellipse cx="312" cy="318" rx="23" ry="30"/><ellipse cx="488" cy="318" rx="23" ry="30"/></g>
<circle cx="320" cy="306" r="9" fill="#fff"/><circle cx="496" cy="306" r="9" fill="#fff"/>
<path d="M282 262 Q308 240 336 256 M464 256 Q492 240 518 262" fill="none" stroke="{O}" stroke-width="11" stroke-linecap="round"/>
<path d="M262 490 Q280 512 298 494 Q316 516 340 498" fill="none" stroke="{O}" stroke-width="12" stroke-linecap="round"/>
<g fill="#c98a4b" stroke="{O}" stroke-width="5"><circle cx="228" cy="560" r="10"/><circle cx="262" cy="606" r="9"/><circle cx="314" cy="612" r="12"/></g>
'''
muffin=f'''<g transform="translate(640 510) rotate(8)" stroke="{O}" stroke-width="13" stroke-linejoin="round">
 <path d="M-78 0 L-56 105 H56 L78 0 Z" fill="#f6d36b"/>
 <path d="M-36 12 L-26 98 M0 12 V98 M36 12 L26 98" stroke-width="8" stroke="#c99a2e"/>
 <path d="M-92 8 C-122 -30 -90 -72 -62 -76 C-60 -50 -34 -50 -30 -72 C-14 -58 6 -72 2 -98 C60 -104 88 -70 88 -48 C116 -30 108 8 88 10 Z" fill="#c98a4b"/>
 <g fill="#5b3a22" stroke="none"><circle cx="-56" cy="-24" r="10"/><circle cx="-10" cy="-26" r="10"/><circle cx="38" cy="-60" r="10"/><circle cx="58" cy="-18" r="10"/></g></g>'''
tp="M400 385 C396 500 385 690 510 700 C590 705 640 680 650 625"
trunk=f'''<g fill="none" stroke-linecap="round"><path d="{tp}" stroke="{O}" stroke-width="104"/><path d="{tp}" stroke="{G}" stroke-width="76"/>
<path d="M366 440 Q398 456 432 442 M366 500 Q398 516 430 502 M374 562 Q404 572 434 554 M398 628 Q424 626 446 602" stroke="{GD}" stroke-width="9"/></g>
<ellipse cx="400" cy="368" rx="60" ry="44" fill="{G}"/>'''
fig=f'<g transform="translate(800 0) scale(-1 1)">{ele}{muffin}{trunk}</g>'
def svg(w,h,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{b}</svg>'
(out/'maphinf-elefant.svg').write_text(svg(800,800,fig))
(out/'maphinf-icon.svg').write_text(svg(800,800,f'<circle cx="400" cy="400" r="400" fill="#ffe9b8"/><g transform="translate(88 84) scale(.78)">{fig}</g>'))
word=f'''<path d="M900 190 H1790 Q1840 190 1840 240 V490 Q1840 540 1790 540 H960 L690 575 L850 455 V240 Q850 190 900 190 Z" fill="#fff" stroke="{O}" stroke-width="14" stroke-linejoin="round"/>
{text([('Ma','#3c8d5a'),('Ph','#e8792b'),('Inf','#2f7fb8')],1345,425,190)}{text([('Mathe · Physik · Informatik',O)],1345,640,56)}'''
(out/'maphinf-logo.svg').write_text(svg(1880,800,fig+word))

# Quadratisch fuer YouTube (wird dort rund zugeschnitten)
(out/'maphinf-profilbild.svg').write_text(svg(800,800,f'<rect width="800" height="800" fill="#ffe9b8"/><g transform="translate(88 84) scale(.78)">{fig}</g>'))
# Stark vereinfacht fuer den Browser-Tab
(out/'maphinf-favicon.svg').write_text(svg(64,64,f'''<g stroke="{O}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round">
<ellipse cx="13" cy="26" rx="11" ry="15" fill="{P}"/><ellipse cx="51" cy="26" rx="11" ry="15" fill="{P}"/>
<path d="M32 5 C46 5 49 17 48 27 C50 40 42 45 32 45 C22 45 14 40 16 27 C15 17 18 5 32 5 Z" fill="{G}"/></g>
<g fill="none" stroke-linecap="round"><path d="M32 32 V46 Q32 55 22 55 H18" stroke="{O}" stroke-width="15"/><path d="M32 32 V46 Q32 55 22 55 H18" stroke="{G}" stroke-width="8.5"/></g>
<circle cx="24" cy="23" r="3.6" fill="{O}"/><circle cx="40" cy="23" r="3.6" fill="{O}"/>'''))
