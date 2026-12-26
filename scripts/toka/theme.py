"""Generate Plasma 6 packages, including release-independent layout files."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PLASMA = HERE.parents[1]/'assets/plasma'


def write(file, text):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def frame(prefix, color, radius, opacity, y, indicator=False):
    # FrameSvg stretches the four edges and center independently.
    r = radius
    start = 2
    end = start + r + 24
    a = start + r
    parts = {
        'center':f'M{a} {a}h24v24h-24Z',
        'top':f'M{a} 2h24v{r}h-24Z',
        'bottom':f'M{a} {end}h24v{r}h-24Z',
        'left':f'M2 {a}h{r}v24H2Z',
        'right':f'M{end} {a}h{r}v24h-{r}Z',
        'topleft':f'M2 {a}a{r} {r} 0 0 1 {r} -{r}v{r}Z',
        'topright':f'M{end} 2a{r} {r} 0 0 1 {r} {r}h-{r}Z',
        'bottomleft':f'M2 {end}a{r} {r} 0 0 0 {r} {r}v-{r}Z',
        'bottomright':f'M{end} {end+r}a{r} {r} 0 0 0 {r} -{r}h-{r}Z',
    }
    svg = f'<g transform="translate(0 {y})" fill="{color}">\n'
    for name,d in parts.items():
        svg+=f'<g id="{prefix}{name}"><path d="{d}" opacity="{opacity}"/>'
        if indicator and name=='bottom':
            svg+=f'<rect x="{a+6}" y="{end+r-3}" width="12" height="2" rx="1"/>'
        svg+='</g>\n'
    return svg+'</g>\n'


def surface(parts, margin):
    h=64*len(parts)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="{h}" viewBox="0 0 64 {h}">\n'
    for i,(prefix,col,r,alpha,dash) in enumerate(parts):
        svg+=frame(prefix,col,r,alpha,i*64,dash)
        for side in ['top','bottom','left','right']:
            w,t=(2,margin) if side in ['top','bottom'] else (margin,2)
            svg+=f'<rect id="{prefix}hint-{side}-margin" x="57" y="{i*64+1}" width="{w}" height="{t}" opacity="0"/>\n'
    return svg+'</svg>\n'


def rgb(hexcode):
    return ','.join(str(n) for n in bytes.fromhex(hexcode))


def generate(dark):
    mode='Dark' if dark else 'Light'
    theme='cx-toka-'+mode.lower()
    scheme='CXToka'+mode
    icon='cx-toka'+('-dark' if dark else '')
    style=PLASMA/'desktoptheme'/theme
    package='org.tanux.'+theme
    laf=PLASMA/'look-and-feel'/package
    plugin=dict(Name='CX Toka '+mode, License='MIT', Version='1.0.0',
                Description='Compact floating dock, tinted folders and fine symbolic controls')
    for directory,identifier,info in [(style,theme,{'X-Plasma-API':'5.0'}),(laf,package,{'KPackageStructure':'Plasma/LookAndFeel'})]:
        info['KPlugin']=dict(plugin,Id=identifier)
        write(directory/'metadata.json',json.dumps(info,indent=2)+'\n')
    base,view,button,header,fg,muted,accent,link,hover = (
        '211d29 1b1822 2d2932 282137 f4efff bdb6ce 7041d5 bda7ff 473669' if dark else
        'edf2f9 f5f8fc e9eff6 d9dfef 202939 536379 206bc1 165ba8 d7e8fa').split()
    colors=f'[General]\nName=CX Toka {mode}\nColorScheme={scheme}\nShadeSortColumn=true\n\n[KDE]\ncontrast=5\n'
    for role,bg in dict(Window=base,View=view,Button=button,Header=header,Selection=accent,
                        Tooltip=header,Complementary='251e32').items():
        inverse=role in ('Selection','Complementary')
        light=dark or inverse
        entries=dict(BackgroundNormal=bg,BackgroundAlternate=bg if inverse else button if bg!=button else base,
                     ForegroundNormal='ffffff' if inverse else fg,ForegroundInactive='e2dcf4' if inverse else muted,
                     ForegroundActive='ffffff' if inverse else link,ForegroundLink='ffffff' if inverse else link,
                     ForegroundVisited='e9dbff' if inverse else 'bd94ed' if dark else '773b99',
                     ForegroundNegative='ff9d9d' if light else 'aa2533',ForegroundPositive='72e3b6' if light else '086749',
                     ForegroundNeutral='ffcb80' if light else '875000',DecorationFocus=link,DecorationHover=link)
        colors+=f'\n[Colors:{role}]\n'+''.join(f'{k}={rgb(v)}\n' for k,v in entries.items())
    colors+=f'\n[WM]\nactiveBackground={rgb(header)}\nactiveForeground={rgb(fg)}\ninactiveBackground={rgb(base)}\ninactiveForeground={rgb(muted)}\n'
    write(style/'colors',colors)
    fallback='breeze-dark' if dark else 'default'
    write(style/'plasmarc',f'[Settings]\nfallbackTheme={fallback}\n\n[ContrastEffect]\nenabled=true\ncontrast=0.25\nintensity=1.0\nsaturation=1.3\n\n[AdaptiveTransparency]\nenabled=false\n')
    tint='#291f36' if dark else '#e5eefb'
    focus='#784ae1' if dark else '#3988df'
    for folder,alpha in [('',.91),('opaque',1),('translucent',.9)]:
        widgets=style/folder/'widgets'
        write(widgets/'panel-background.svg',surface([(s,tint,14,alpha,False) for s in ('','floating-')],4))
        write(widgets/'background.svg',surface([('',tint,9,alpha,False)],6))
        write(style/folder/'dialogs/background.svg',surface([('',tint,10,alpha,False)],6))
    tasks=[]
    for prefix in ('','south-'):
        for state,col,alpha in [('normal',focus,.001),('focus',focus,.94),('hover','#'+hover,.9),
                                ('minimized',focus,.07),('attention','#e58036',.8),('progress',focus,.35)]:
            tasks.append((prefix+state+'-',col,9,alpha,state in ('normal','minimized')))
    write(style/'widgets/tasks.svg',surface(tasks,4))
    write(laf/'contents/defaults',f'''[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme={scheme}

[kdeglobals][Icons]
Theme={icon}

[plasmarc][Theme]
name={theme}

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[ksplashrc][KSplash]
Engine=KSplashQML
Theme={package}
''')
    write(laf/'contents/layouts/org.kde.plasma.desktop-layout.js',(HERE/'dock.js').read_text())


if __name__=='__main__':
    for dark in (False, True):
        generate(dark)
