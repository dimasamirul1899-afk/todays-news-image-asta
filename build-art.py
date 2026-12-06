"""Author the complete newspaper as vector primitives, without external assets."""
from pathlib import Path
from html import escape
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">', '''<style>
text {fill:#182722} .serif {font-family:Georgia,'Noto Serif',serif} .sans {font-family:Arial,'Noto Sans',sans-serif}
.head {font-weight:700} .meta {font-family:Arial,sans-serif;font-size:13px;letter-spacing:.2px} .section {font-family:Arial,sans-serif;font-size:14px;font-weight:700;letter-spacing:2px;fill:#a33e2d}
</style><rect width="1024" height="1024" fill="#f3efdf"/><rect x="22" y="22" width="980" height="980" fill="none" stroke="#182722"/>''']
def text(x,y,s,size=20,cls='sans',fill=None):
    extra=f' style="fill:{fill}"' if fill else ''
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}"{extra}>{escape(s)}</text>')
def line(x,y,x2,y2,width=1):
    parts.append(f'<path d="M{x} {y}H{x2}" stroke="#182722" stroke-width="{width}"/>' if y==y2 else f'<path d="M{x} {y}L{x2} {y2}" stroke="#182722" stroke-width="{width}"/>')
def lines(x,y,items,size,leading,cls):
    for i,s in enumerate(items):text(x,y+i*leading,s,size,cls)
text(44,53,'THE WORLD / IN ONE IMAGE',13,'section')
text(770,53,'SUNDAY EDITION • UTC',13,'sans head')
text(42,123,'The Daily Frame',76,'serif head')
line(44,143,980,143,4)
text(44,175,'SUNDAY 6 DECEMBER 2026',24,'sans head')
text(787,174,'FIVE STORIES • 01',15,'sans head')
line(44,191,980,191)
text(44,222,'01 / UNITED STATES',14,'section')
lines(42,281,['Hasan executed','at Fort Hood'],57,62,'serif head')
lines(44,382,['Nidal Hasan was killed by firing squad Saturday;',
                  'first US military execution in decades. He killed',
                  '13 people at Fort Hood in 2009.'],21,28,'sans')
text(44,479,'SOURCE: SUPPLIED NEWS BRIEF • 6 DECEMBER 2026',13,'meta')
# A symbolic, deliberately non-documentary view of the installation.
parts.append('''<g transform="translate(702 213)"><rect width="278" height="240" fill="#d8ddcc"/>
<circle cx="214" cy="51" r="25" fill="#bc7155"/>
<path d="M0 169L64 152 115 162 178 146 278 163V240H0Z" fill="#a8b4a0"/>
<path d="M19 165H260V211H19Z M42 146H236V167H42Z" fill="#334a40"/>
<path d="M34 145L139 111 244 145Z" fill="#182722"/>
<path d="M129 167H149V211H129Z" fill="#d8ddcc"/>
<path d="M53 175V188M82 175V188M196 175V188M225 175V188" stroke="#d8ddcc" stroke-width="9"/>
<path d="M139 110V28" stroke="#182722" stroke-width="3"/>
<path d="M141 29H186V53H141Z" fill="#a33e2d"/>
<path d="M0 223H278" stroke="#182722"/>
</g>''')
text(702,475,'FORT HOOD, TEXAS / ILLUSTRATION',12,'meta')
line(44,496,980,496,3)
# Four equally sized briefs, with generous whitespace and ruled columns.
line(512,518,512,932)
line(44,716,980,716)
def card(x,y,section,headline,summary,icon):
    text(x,y,section,14,'section')
    lines(x,y+43,headline,32,36,'serif head')
    lines(x,y+126,summary,18,24,'sans')
    text(x,y+181,'SOURCE: SUPPLIED NEWS BRIEF • 6 DECEMBER 2026',12,'meta')
    parts.append(icon)
card(44,526,'02 / CHINA',['Tunnel fire kills 26','in Fujian'],['A truck fire trapped people inside','an expressway tunnel in the province.'],'''<g transform="translate(416 528)" fill="none" stroke="#a33e2d" stroke-width="3"><path d="M0 32V16A22 22 0 0 1 44 16V32M9 32V17A13 13 0 0 1 35 17V32"/><path d="M20 34V24M20 18V12"/></g>''')
card(540,526,'03 / PAKISTAN',['Eight hostages die','in mine attack'],['Militants attacked Reko Diq in Balochistan;','all seven gunmen were killed.'],'''<g transform="translate(914 528)" fill="none" stroke="#a33e2d" stroke-width="3"><path d="M0 32L13 8 29 23 40 3 49 32ZM0 38H49"/></g>''')
card(44,749,'04 / UKRAINE',['Russian attacks','kill at least 12'],['Strikes hit Kyiv, the Kaniv hydroelectric','dam and Zaporizhzhia.'],'''<g transform="translate(416 750)" fill="none" stroke="#a33e2d" stroke-width="3"><path d="M0 12H45M7 12V32M20 12V32M33 12V32M0 38Q7 32 15 38T30 38T45 38"/></g>''')
card(540,749,'05 / MARKETS',['Bitcoin falls','below $41,000'],['Its value halved in a month amid fears','over encryption and quantum computing.'],'''<g transform="translate(914 750)" fill="none" stroke="#a33e2d" stroke-width="3"><path d="M0 2L14 12 24 8 43 31M30 31H43V18"/></g>''')
line(44,952,980,952,3)
text(44,979,'TODAY’S NEWS, AT A GLANCE',13,'sans head')
text(594,979,'Reported 6 December • Events may precede publication',13,'sans')
parts.append('</svg>')
Path('newspaper.svg').write_text('\n'.join(parts)+'\n')
