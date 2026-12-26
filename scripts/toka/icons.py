"""Generate standalone CX Toka SVGs using the repository's CX Simple glyph dictionary."""
from pathlib import Path
import os
import re
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2] / 'assets/icons'
ET.register_namespace('', 'http://www.w3.org/2000/svg')


def path(d, fill='currentColor', extra=''):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def line(d, width=1.5, color='currentColor'):
    return path(d, 'none', f'stroke="{color}" stroke-width="{width}"')


def circle(x, y, r, color='currentColor'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def group(body, transform='', extra=''):
    return f'<g transform="{transform}" {extra}>{body}</g>' if transform else f'<g {extra}>{body}</g>'


def gradient(key, top, bottom, diagonal=False):
    return (f'<linearGradient id="{key}" x2="{int(diagonal)}" y2="1">'
            f'<stop stop-color="#{top}"/><stop offset="1" stop-color="#{bottom}"/></linearGradient>')


def glyph(src, width, color='currentColor', accent='currentColor', solid=False):
    # Keep outlines legible even in nested folder emblems.
    tree = ET.parse(src).getroot()
    obj = tree.find('{*}g')
    def paint(el, scale=1):
        match = re.search(r'scale\(([.\d]+)', el.get('transform',''))
        if match:
            scale *= float(match[1])
        if el.get('stroke') == 'currentColor':
            el.set('stroke-width', f'{width/scale:.3f}')
        if float(el.get('opacity',1)) < .5 and el.get('fill') == 'currentColor':
            el.set('fill-opacity', '.28' if solid else '.1')
            el.set('opacity','1')
            el.set('stroke','currentColor')
            el.set('stroke-width',f'{width/scale:.3f}')
        for child in el:
            paint(child, scale)
    paint(obj)
    if accent != color and len(obj)>1:
        obj[-1].set('color',accent)
    return ''.join(ET.tostring(child,encoding='unicode') for child in obj).replace(' xmlns="http://www.w3.org/2000/svg"','').replace('currentColor',color)


def symbol(src, name, size, dark):
    fg, accent = ('#f4efff','#bba0ff') if dark else ('#202939','#175fc0')
    style = ('<style id="current-color-scheme" type="text/css">'
             f'.ColorScheme-Text {{color:{fg};}} .ColorScheme-Highlight {{color:{accent};}}</style>')
    side = {16:12,22:16,24:18}[size]
    scale = side / 22
    stroke = 1 / scale
    body = glyph(src,stroke)
    if name.startswith('network-wireless-signal-'):
        level = {'none':0,'weak':1,'ok':2,'good':3,'excellent':4}.get(name.split('-')[-1],4)
        body = ''.join(group(item, extra=f'opacity="{1 if i<level else .4}"') for i,item in enumerate([
            circle(12,20,1.9),line('M8 15Q12 12 16 15',stroke),
            line('M5 11Q12 6 19 11',stroke),line('M1 7Q12-1 23 7',stroke)]))
    elif name.startswith('audio-volume-'):
        level = {'muted':0,'low':1,'medium':2}.get(name.split('-')[-1],3)
        body = line('M1 9H5L11 4V20L5 15H1Z',stroke)
        if level:
            for i,d in enumerate(['M14 9Q17 12 14 15','M17 6Q23 12 17 18','M20 3Q28 12 20 21']):
                body += group(line(d,stroke),extra=f'opacity="{1 if i<level else .4}"')
        else:
            body += line('M15 9L22 16M22 9L15 16',stroke)
    elif name.startswith('battery-'):
        key = name.removeprefix('battery-').removesuffix('-charging').removeprefix('level-')
        percent = int(key) if key.isdigit() else {'empty':0,'caution':10,'low':20,'good':60}.get(key,100)
        body = line('M4 4H17V22H4ZM8 1H13',stroke)
        h = 14*percent/100
        if h:
            body += path(f'M6 {20-h}h9v{h}H6Z','#e25255' if percent<=10 else 'currentColor')
        if name.endswith('charging'):
            body += path('M21 7L14 15H18L16 22L24 12H20Z',accent)
    elif name in ('document-new','folder-new','edit-copy','edit-paste','edit-redo','edit-undo'):
        body = glyph(src,stroke,accent=accent)
    elif name in ('edit-delete','edit-clear','user-trash-full'):
        body = body.replace('currentColor','#ff8989' if dark else '#b12438')
    return style + group(body,f'translate({size/2:g} {size/2:g}) scale({scale:.6f}) translate(-12 -12)',
                         f'class="ColorScheme-Text" color="{fg}"')


marks = {
 'documents':'M21 21H36L44 29V51H21Z M36 23V30H42Z M25 32H39V34H25Z M25 38H39V40H25Z M25 44H35V46H25Z',
 'downloads':'M25 19H39V31H48L32 46L16 31H25Z M16 41L21 46H43L48 41L51 51H13Z',
 'music':'M24 44V25L44 22V41H41V30L27 32V44Z',
 'templates':'M11 51L52 23V51Z M30 45L46 34V45Z',
 'videos':'M12 23H52V51H12Z M20 27H44V47H20Z'+''.join(f'M{x} {y}h4v3h-4Z' for x in (14,46) for y in (26,32,38,44)),
 'projects':'M24 26L27 29L19 37L27 44L24 47L13 37Z M40 26L51 37L40 47L37 44L45 37L37 29Z M33 22H37L30 51H26Z',
 'pictures':'M15 22H49V50H15Z M18 25V44L26 36L31 41L40 31L46 37V25Z',
 'publicshare':'M30 40C31 32 49 32 50 41V44H38Q36 40 30 40 M13 48C13 37 36 37 36 48V51H13Z',
 'home':'M12 35L32 19L52 35H46V51H36V39H28V51H18V35Z',
 'desktop':'M14 22H50V45H14Z M17 25H47V41H17Z M29 45H35V49H42V51H22V49H29Z',
}


def place(name, src, dark):
    if name == 'user-desktop':
        return path('M2 8H62V56H2Z','#453f83')+path('M2 8H52L2 33Z','#cd4367')+path('M2 34L62 17V56H2Z','#008d8d')+path('M2 54L62 29V56H2Z','#1b3741')+path('M2 34L62 21V31Z','#49ada5')
    if name.startswith('user-trash'):
        fg='#eeeafa' if dark else '#323b48'
        return gradient('metal','909c9c','b0b8b8')+path('M14 18H50L46 56H18Z','url(#metal)')+path('M10 13H25V8H39V13H54V17H10Z',fg)+line('M24 24L26 49M32 24V49M40 24L38 49',3,fg)+ (path('M17 26H47L45 51H19Z',fg,'opacity=".55"') if name.endswith('full') else '')
    top,bottom,back=('9d84f8','7151cf','#43317c') if dark else ('4591de','2e70c5','#1c4376')
    face='M4 23Q4 20 7 20H21C26 20 25 17 31 17H57Q60 17 60 20V53Q60 56 57 56H7Q4 56 4 53Z'
    art=gradient('face',top,bottom)+'<radialGradient id="light" cy="0" r=".9"><stop stop-color="white" stop-opacity=".2"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>'
    art+=path('M7 27V11Q7 8 10 8H23C28 8 26 11 32 11H54Q57 11 57 14V27Z',back)
    art+=path(face,'url(#face)')+path(face,'url(#light)')
    art+=group(line('M5 21H21C26 21 25 17.5 31 17.5H58',1,'white')+line('M6 55.5H58',1,'black'),extra='opacity=".1"')
    key=name.split('-',1)[-1]
    if name=='folder':
        return art
    if key in marks:
        mark=path(marks[key],extra='fill-rule="evenodd"')
        for args in {'music':[(22,44,5),(39,41,5)],'pictures':[(24,31,3)],'publicshare':[(25,34,5),(39,28,5)]}.get(key,[]):
            mark+=circle(*args)
    else:
        obj=ET.parse(src).getroot().find('{*}g')
        if len(obj) and obj[-1].tag.endswith('}g'):
            mark=group(''.join(ET.tostring(e,encoding='unicode') for e in obj[-1]),'translate(15 19) scale(1.42)')
        else:
            mark=group(glyph(src,2,solid=True),'translate(16 20) scale(1.33)')
    return art+group(mark,extra='color="#31363b" opacity=".6"')


def application(name, src, dark):
    if name == 'system-file-manager':
        return group(place('folder',src,dark)+path('M10 18H54V28H10Z','#fff')+path('M4 27H60V54H4Z','#6946ce' if dark else '#2672b9')+path('M4 55Q23 22 59 28Q36 42 36 55Z','#bdaaff' if dark else '#82baf4')+circle(32,37,1.8,'#335292'),'translate(1 1) scale(.72)')
    if name=='system-software-install':
        return gradient('bag','2ecbfa','0069d8')+line('M15 16V13a9 9 0 1 1 18 0V16',1.6,'#269ade')+path('M7 10H41V18H7Z','#285e9a')+path('M5 13H43V44H5Z','url(#bag)')+line('M24 22L30 28L24 34',2.4,'white')+circle(18,21,1.4,'white')+circle(16,28,1.8,'white')+circle(21,35,2,'white')
    if name in ('start-here-kde-plasma','cx-toka','cx-simple','cx-skeu'):
        return group(path('M24 12L29 7L42 20L29 33L24 28L32 20Z')+circle(14,10,2.6)+circle(9,24,3.5)+circle(18,37,5),extra='color="'+('#f4efff' if dark else '#1b2631')+'"')
    if 'chrome' in name.lower() or 'chromium' in name.lower():
        a,b,c=('#4091db','#265fba','#72b4ed') if 'chromium' in name.lower() else ('#e94234','#f9bc06','#169958')
        return circle(24,24,20,c)+path('M7 14A20 20 0 0 1 42 16H24L16 28Z',a)+path('M24 16H42A20 20 0 0 1 24 44L32 26Z',b)+circle(24,24,9,'white')+circle(24,24,7,'#2675e6')
    if 'firefox' in name:
        return gradient('fire','ffcd35','ef312e')+gradient('sky','4397fe','5b15b5')+circle(24,26,18,'url(#sky)')+path('M6 13L12 16Q14 7 24 5Q18 12 25 16L19 20L14 20Q12 31 23 34Q36 35 36 23Q36 17 30 12L29 4Q47 14 43 30Q37 49 17 43Q1 38 6 13Z','url(#fire)')
    if name=='vlc':
        return path('M6 39L13 34L21 5H27L35 34L42 39L24 44Z','#ef7217')+path('M18 15H30L31 20H17ZM15 26H33L34 31H14Z','white')
    if name=='spotify':
        return circle(24,24,20,'#1ed66b')+line('M10 18Q24 12 38 19M13 25Q24 20 35 26M15 31Q24 28 32 32',3.2,'#16332b')
    if name in ('clock','office-calendar'):
        if name=='clock':
            return circle(24,24,20,'#2b628b')+circle(24,24,17,'#fafafa')+line('M15 17L24 24L36 15',2.8,'#263246')+circle(24,24,2,'#ea5641')
        return path('M5 7H43V43H5Z','#dce6ef')+path('M5 6H43V16H5Z','#e64343')+line('M14 22H21V28H14V35H21M28 22H33V35M28 35H37',2.8,'#273242')
    palettes=[('37bada','1159ab'),('ac77f0','613bb0'),('36c796','117974'),('ffad53','d74628'),('ef698a','aa2257'),('5996fc','3847ab')]
    key=sum((i+1)*ord(c) for i,c in enumerate(name))
    top,bottom=palettes[key%len(palettes)]
    shape='M5 4H43Q44 4 44 5V43Q44 44 43 44H5Q4 44 4 43V5Q4 4 5 4Z'
    symbol=group(glyph(src,1.65,'#ffffff',solid=True),'translate(9 9) scale(1.25)')
    if name.startswith('utilities-terminal') or name=='systemsettings':
        top,bottom='536064','25282b'
        symbol=line('M16 12L28 24L16 36',3,'white')
        if name=='systemsettings':
            symbol=line('M11 19H37M11 30H37',3,'#778087')+line('M11 19H32M11 30H18',3,'#388de8')+circle(32,19,4,'white')+circle(18,30,4,'white')
    elif name.startswith('libreoffice') or name in ('accessories-text-editor','okular','knotes'):
        shape='M8 4H30L40 14V44H8Z'
        symbol=path('M30 4V14H40Z','#fff','opacity=".65"')+group(glyph(src,1.8,'white',solid=True),'translate(12 15)')
        top,bottom={'calc':('42bd84','087551'),'writer':('37bada','1457be'),'impress':('ffae47','cd4a21')}.get(name.split('-')[-1],(top,bottom))
    elif name in ('internet-mail','internet-chat','signal-desktop','org.telegram.desktop','discord'):
        shape='M4 9H44V39H4Z' if name=='internet-mail' else 'M24 4C-1 4-1 34 11 37L8 44L21 40C50 42 52 4 24 4Z'
        if name=='internet-mail':
            symbol=line('M6 12L24 27L42 12',2.5,'white')
    elif key%3==0:
        shape='M24 4A20 20 0 1 1 24 44A20 20 0 1 1 24 4Z'
    elif key%3==1:
        shape='M24 4L42 14V34L24 44L6 34V14Z'
    defs=gradient('base',top,bottom,True)+f'<clipPath id="inside">{path(shape)}</clipPath>'
    shadow=''
    for i in range(1,12):
        shadow+=group(symbol.replace('#ffffff','black').replace('white','black'),f'translate({i} {i})',f'opacity="{.09*(1-i/12):.3f}"')
    return defs+path(shape,'url(#base)')+group(group(path(shape,'none','stroke="white" stroke-width="2"'),'translate(0 1)','opacity=".22"')+group(path(shape,'none','stroke="black" stroke-width="2"'),'translate(0 -1)','opacity=".18"')+shadow,extra='clip-path="url(#inside)"')+symbol


def generate(dark):
    suffix='-dark' if dark else ''
    src=ROOT/('cx-simple'+suffix)
    dest=ROOT/('cx-toka'+suffix)
    dest.mkdir(exist_ok=True)
    index=(src/'index.theme').read_text().replace('CX Simple Dark','CX Toka Dark').replace('CX Simple','CX Toka Light').replace('cx-simple','cx-toka')
    if dark:
        index=re.sub('Inherits=.*','Inherits=breeze-dark,breeze,hicolor',index)
    (dest/'index.theme').write_text(re.sub('Comment=.*','Comment=Tinted folders and fine symbolic controls for Plasma',index))
    paths={p.relative_to(src) for p in src.rglob('*.svg')}
    paths.update(Path('scalable/apps')/(n+'.svg') for n in ['cx-toka','plasmadiscover'])
    for rel in sorted(paths):
        original=src/rel
        output=dest/rel
        output.parent.mkdir(parents=True,exist_ok=True)
        kind,cat,_=rel.parts
        name=rel.stem.removesuffix('-symbolic')
        if output.is_symlink():
            output.unlink()
        if original.is_symlink() and str(rel)!='scalable/places/user-desktop.svg':
            if output.exists():
                raise ValueError(output)
            output.symlink_to(os.readlink(original))
            continue
        if kind=='scalable':
            base=src/'22x22'/cat
            if name=='network-wired':
                base=src/'22x22/status'
            n={'audio-player':'amarok','plasmadiscover':'system-software-install'}.get(name,name)
            source=base/(n+'-symbolic.svg')
            if not source.exists():
                source=base/(n+'.svg')
        else:
            source=original
        if kind=='scalable' and cat=='apps':
            size,body=48,application('system-software-install' if name=='plasmadiscover' else name,source,dark)
        elif kind=='scalable' and cat=='places':
            size,body=64,place(name,source,dark)
        else:
            size=int(kind.split('x')[0]) if kind!='scalable' else 24
            body=symbol(source,name,size,dark)
        output.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}" stroke-linecap="round" stroke-linejoin="round">\n<title>{name}</title>\n{body}\n</svg>\n')
    print(dest,len(paths))


if __name__=='__main__':
    for dark in (False,True):
        generate(dark)
