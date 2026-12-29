const fs=require("node:fs"),path=require("node:path")
const seq=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const ink=k=>k==='-'?'none':k.startsWith('#')?k:'url(#'+k+')'
const tag=(kind,a,f,s='-',w=1)=>`<${kind} ${a} fill="${ink(f)}" stroke="${ink(s)}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`
const R=(x,y,w,h,r,...a)=>tag('rect',`x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}"`,...a)
const C=(x,y,r,...a)=>tag('circle',`cx="${x}" cy="${y}" r="${r}"`,...a)
const P=(d,...a)=>tag('path','d="'+d+'"',...a)
const G=(tr,v,o=1)=>`<g opacity="${o}" transform="${tr}">${v}</g>`
const turn=(a,v)=>G('rotate('+a+' 100 100)',v)
const stops=a=>a.split(' ').map((k,i,b)=>'<stop offset="'+i/(b.length-1)+'" stop-color="#'+k+'"/>').join('')
const L=(id,a,x=0,y=1)=>`<linearGradient id="${id}" x2="${x}" y2="${y}">${stops(a)}</linearGradient>`
const D=(id,a)=>`<radialGradient id="${id}" cx=".38" cy=".22" r=".8">${stops(a)}</radialGradient>`
const up=v=>'<g filter="url(#shadow)" transform="translate(0 4)">'+v+'</g>'+v
const defs=L('body','303032 212122 1a1a1b 141415',.25)+L('rim','59595b 313133 1d1d1f 39393b')+L('face','656568 424245 313133 272729',.22)+L('lip','99999c 535356 27272a 101012')+L('chrome','bababc 717174 47474a 303033 555557',.35)+L('deep','040405 202023 49494b')+L('night','2c2c2e 101011 09090a')+L('key','39393b 222224 151516')+L('shine','dedede 939396 646466')+D('ball','c4c4c6 79797b 29292b 111112')+D('glass','525256 232326 09090a')+D('well','070708 161617 242426')+
'<filter id="shadow" x="-50%" y="-50%" width="200%" height="220%"><feGaussianBlur in="SourceAlpha" stdDeviation="2.2"/></filter>'
let seed=42;const ran=()=>((seed=seed*16807%2147483647)/2147483647)
const grain='<pattern id="hide" width="43" height="43" patternUnits="userSpaceOnUse">'+seq(3,i=>P(seq(260,()=>`M${(ran()*43).toFixed(1)} ${(ran()*43).toFixed(1)}l.9 -.5`),'-',['#050505','#111112','#545456'][i],1))+'</pattern>'
const ribs='<pattern id="reeds" width="5" height="5" patternUnits="userSpaceOnUse">'+R(0,0,2,5,0,'#030304')+R(2,0,1,5,0,'#545456')+'</pattern>'
const jewel=(x,y,r)=>C(x,y,r,'well','deep',2)+C(x,y,r*.74,'ball','#060607')+C(x-r*.2,y-r*.33,r*.11,'#d1d1d2')
const icons={}
const hex=(y,r)=>seq(6,i=>(i?'L':'M')+(100+r*Math.sin(i*Math.PI/3))+' '+(y-r*Math.cos(i*Math.PI/3)))+'Z'
icons.Tanux=up(P(hex(100,72),'night','lip',1.6)+P(hex(100,67),'well','deep')+seq(6,i=>turn(i*60,P('M100 33L158 66.5L132 81.5L100 63Z',['chrome','key','face','chrome','key','face'][i],'#242426',.8)+P('M101 34L156 66.5','-',['#bcbcbf','#676769','#444446','#848487','#565658','#a5a5a8'][i],1.2)))+P(hex(100,36),'night','lip',2)+P(hex(100,28),'well','deep',1.5))
icons.Files=up(P('M24 144V60Q24 46 38 46H73Q79 46 84 52L95 63H161Q176 63 176 77V144Z','face','lip',2)+R(33,70,134,57,7,'chrome','lip')+R(30,77,140,57,7,'face','lip')+P('M20 98Q19 84 33 84H167Q181 84 180 98L174 143Q173 157 159 157H41Q27 157 26 143Z','key','lip',2)+R(70,99,60,23,5,'well','deep',2)+up(R(75,103,50,10,4,'chrome','lip'))+seq(3,i=>R(43,136+i*4,114,1,0,'#363638')))
icons.Web=up(C(100,100,62,'glass','chrome',4)+P('M38 100H162M49 66Q100 83 151 66M49 134Q100 117 151 134M100 38C63 61 63 139 100 162C137 139 137 61 100 38Z','-','chrome',3.5)+turn(-32,P('M39 68C-19 100 45 126 101 126S220 100 161 68','-','#090909',8)+P('M39 68C-19 100 45 126 101 126S220 100 161 68','-','shine',4)+jewel(57,123,10)))
icons.Mail=up(R(22,46,156,110,16,'key','lip',1.6)+P('M27 151L98 88L173 151Q170 155 160 155H40Q31 155 27 151Z','body','rim')+up(P('M23 60Q24 46 40 46H160Q176 46 177 60L111 115Q100 124 89 115Z','face','lip'))+C(100,108,18,'night','deep')+C(100,108,15,'face','lip')+P('M92 106L100 112L108 106','-','#aaa',2.5))
icons.Music=up(P('M83 113V53Q83 47 89 46L146 32Q154 30 154 38V116C154 138 116 144 114 124Q111 105 140 104V61L97 72V128C97 153 54 156 55 135Q55 117 83 113Z','chrome','lip',2))+R(32,158,136,14,3,'night','deep')+seq(31,i=>R(40+i*4,161,1,i%5?4:8,0,i===20?'#eee':'#767678'))
icons.Photos=up(R(25,37,150,126,9,'night','lip')+seq(18,i=>R(33+i%9*15,43+Math.floor(i/9)*105,9,8,2,'#080809','deep'))+R(31,57,138,85,5,'glass','deep',2)+C(133,79,12,'chrome')+P('M34 139L78 84L127 139Z','face','lip')+P('M82 139L126 105L165 139Z','chrome','lip'))
icons.Chat=up(P('M58 144C-4 113 20 39 100 39C199 39 205 149 92 150L46 171Z','night','chrome',6)+seq(3,i=>jewel(65+i*35,95,11)))
const two='M46 91C46 61 88 60 88 88C88 106 46 124 46 142H89'
icons.Calendar=R(22,48,156,121,14,'night','deep',3)+P(two+'M111 91C111 61 153 60 153 88C153 106 111 124 111 142H154','-','shine',9)+P('M22 106H178','-','#060607',4)+seq(2,i=>R(18+i*155,96,9,19,2,'chrome','lip'))+seq(7,i=>R(41+i*18,29,11,8,3,i===2?'shine':'face'))
icons.Notes=up(R(35,35,118,133,6,'key','rim')+seq(7,i=>R(46,68+i*13,95,1,0,'#101011')+R(45+15*i,25,7,21,3,'chrome','lip'))+P('M49 80Q63 65 71 76T97 73','-','#99999b',2))+up(G('rotate(36 121 102)',R(112,34,18,115,5,'night','lip')+R(112,35,18,13,3,'chrome')+R(112,127,18,6,1,'chrome')+P('M112 146L121 168L130 146Z','chrome','lip')+R(115,54,2,63,1,'#565658')))
icons.Terminal=up(R(23,39,154,123,15,'face','lip',2)+R(30,46,140,97,10,'glass','deep',2)+seq(20,i=>R(36,54+i*4.25,128,.7,0,'#2a2a2d'))+P('M54 72L83 94L54 116M99 116H134','-','shine',9)+seq(9,i=>R(40+5*i,148,2,9,1,'#090909'))+R(139,149,19,6,3,'shine','deep'))
icons.Videos=up(C(100,100,70,'key','lip',2)+C(100,100,65,'face','lip')+seq(5,i=>turn(i*72,C(100,57,17,'night','deep',2)))+C(100,100,22,'well','deep',2)+P('M94 88L112 100L94 112Z','shine','lip'))
const xy=(a,r)=>[100+r*Math.cos(a),100+r*Math.sin(a)].map(v=>v.toFixed(2)).join(' ')
icons.Settings=up(P('M'+seq(18,i=>[55,69,69,55].map((r,j)=>xy((i+[0,.13,.52,.65][j])*Math.PI/9,r)).join(' ')+' ')+'Z','face','lip',1.5)+C(100,100,45,'night','deep',2)+seq(6,i=>turn(i*60,P('M94 57H106L104 80H96Z','chrome')))+C(100,100,23,'face','lip')+C(100,100,16,'well','deep')+P(hex(100,13),'chrome','lip')+P(hex(100,7),'night'))

// Physical controls, optics and desktop objects.
const ring=(n,r)=>seq(n,i=>turn(i*360/n,R(99,100-r,2,i%5?4:10,1,i%5?'#555557':'shine')))
const clock=up(C(100,100,78,'glass','rim',2)+ring(60,71)+P('M61 75L100 100L144 66','-','shine',6)+turn(-15,R(99,84,2,76,1,'chrome'))+jewel(100,100,9))
const camera=up(R(19,45,162,118,18,'night','lip',2)+R(20,48,160,36,13,'face')+R(20,81,160,8,0,'#151516')+R(39,35,28,11,4,'chrome')+R(137,57,30,15,3,'glass','rim')+jewel(41,64,10)+G('translate(0 12)',C(100,100,59,'night','lip',2)+ring(70,55)+C(100,100,41,'face','deep',4)+C(100,100,36,'glass','rim',2)+C(100,100,19,'well','#141415',3)+C(100,100,13,'#070708')+C(87,85,6,'shine')+C(105,95,2,'#fff')))
const calc=R(26,22,148,156,13,'key','lip')+R(36,32,128,35,5,'well','deep',2)+P('M135 41H150V57H135V41M113 41H127V49H113V57H127','-','#aaa',2)+seq(12,i=>G('translate('+(37+i%4*32)+' '+(77+Math.floor(i/4)*31)+')',up(R(0,0,28,25,6,i%4===3?'face':'key','lip'))+(i%4===3?P(['M8 12H20','M9 7L19 17M19 7L9 17','M8 12H20M14 6V18'][i>>2],'-','#ccc',2):C(14,12,3,'ball'))))
const weather=up(C(130,65,36,'chrome','lip')+up(P('M53 138C12 138 12 86 49 84C55 37 125 35 130 91C174 80 184 138 146 138Z','face','lip',2))+seq(4,i=>R(48+i*31,148+i%2*4,5,17,2,'chrome')))
const bag=up(P('M68 77V58A32 32 0 0 1 132 58V77','-','chrome',9)+P('M37 65H163L173 154Q173 167 160 167H40Q27 167 27 154Z','face','lip',2)+jewel(68,78,6)+jewel(132,78,6)+P('M100 93V136M82 118L100 136L118 118','-','shine',8))
const monitor=R(21,37,158,111,13,'chrome','lip')+R(27,43,146,98,9,'glass','deep',3)+P('M34 102H61L76 73L92 120L110 61L123 102H165','-','shine',5)+R(85,148,30,17,1,'face')+R(62,162,76,7,3,'chrome')
const map=turn(-9,seq(4,i=>P('M'+(40+i*40)+' 35v130M35 '+(40+i*40)+'h130','-','#49494c',3)))+up(P('M100 160C92 149 51 105 51 77A49 49 0 0 1 149 77C149 105 108 149 100 160Z','chrome','lip')+C(100,77,21,'well','deep',3))
const cabinet=seq(2,i=>G('translate(0 '+64*i+')',up(R(23,36,154,61,8,'face','rim')+R(67,43,66,20,3,'well','deep')+R(76,50,48,5,1,'chrome')+R(70,71,60,10,5,'chrome','lip')+(i?jewel(155,80,8):''))))
const originals={
 'start-here-kde-plasma':icons.Tanux,'system-file-manager':icons.Files,
 firefox:icons.Web,'internet-web-browser':icons.Web,thunderbird:icons.Mail,'internet-mail':icons.Mail,
 elisa:icons.Music,'multimedia-player':icons.Music,'preferences-desktop-wallpaper':icons.Photos,
 'internet-chat':icons.Chat,'office-calendar':icons.Calendar,knotes:icons.Notes,
 'accessories-text-editor':up(R(31,26,138,148,10,'face','lip')+R(42,38,116,124,4,'night','deep')+seq(6,i=>R(55,59+i*16,[82,54,72,61,42,30][i],4,2,'chrome'))+turn(30,R(133,52,17,96,4,'chrome','lip')+P('M133 148H150L141 168Z','shine'))),'utilities-terminal':icons.Terminal,haruna:icons.Videos,
 'multimedia-video-player':icons.Videos,systemsettings:icons.Settings,
 clock,'camera-photo':camera,'accessories-calculator':calc,'org.kde.kweather':weather,
 'system-software-install':bag,'utilities-system-monitor':monitor,'org.kde.marble.desktop':map,
 ark:cabinet,'utilities-search':up(P('M118 118L157 157','-','chrome',19)+C(83,83,51,'glass','chrome',9)+P('M50 73Q56 53 76 49','-','shine',4))
}
const base=path.resolve(__dirname,'../../assets/icons')
const reference=path.join(base,'cx-b2f-dark')
const read=file=>fs.readFileSync(path.join(reference,file),'utf8')
const light=L('body','ffffff e8e8eb d8d8dc c5c5ca',.35)+L('rim','ffffff bbbbc0 a3a3a8 898990')
const tile=R(6,6,188,188,45,'body','rim',1.2)
const family=['apps','devices','categories','places','mimetypes']
function illustration(group,name){
 if(group==='apps' && originals[name])return originals[name]
 let file='scalable/'+group+'/'+name+'-symbolic.svg'
 if(!fs.existsSync(path.join(reference,file)))file='22x22/'+group+'/'+name+'.svg'
 const src=read(file)
 const size=Number(src.match(/viewBox="0 0 (\d+)/)[1])
 // Reuse the catalog's application-specific contours, with separate polished
 // relief and recessed layers. User space avoids zero-height line gradients.
 let glyph=src.slice(src.indexOf('<g '),src.lastIndexOf('</svg>'))
  .replace(/fill="currentColor"/g,'fill="url(#relief)"')
  .replace(/stroke="currentColor"/g,'stroke="url(#polish)"')
  .replace(/opacity="0?\.\d+"/g,'opacity=".74"')
  .replace(/color="#\w+"/g,'color="#999999"')
  .replace(/(fill|stroke)="#[0-9a-f]{6}"/gi,'$1="url(#relief)"')
 if(group==='places' && name.startsWith('folder-') && glyph.includes('translate(4.8 6.3)')){
   const badge=glyph.slice(glyph.indexOf('<g fill=',glyph.indexOf('translate(4.8 6.3)'))).split('</g></g></g>')[0]+'</g>'
   return up(P('M22 148V50Q22 38 34 38H76L92 54H166Q178 54 178 66V148Z','face','lip',2)+R(31,63,138,43,6,'shine')+R(19,74,162,91,12,'key','lip',2)+G('translate(58 77) scale(3.5)',badge.replaceAll('#relief','#polish')))
 }
 return up(G('translate(100 100) scale('+(156/size)+') translate('+(-size/2)+' '+(-size/2)+')',glyph))
}

const finishes=['Dark','Light','Transparent']
function svg(name,body,finish){
 const clear=finish==='Transparent',white=finish==='Light'
 const leather=/file-manager|wallpaper|internet-chat|knotes|text-editor|haruna|video-player|camera|ark|wallet|address|contact|mail-client|games/.test(name)
 const ribbed=/elisa|multimedia-player|terminal|audio|music|sound|speaker|radio/.test(name)
 const material=clear?'':leather?grain:ribbed?ribs:''
 const background=clear?'':tile+(material?G('',R(7,7,186,186,44,leather?'hide':'reeds'),white?.09:leather?.23:.42):'')
 const metal=white?defs.replace(/^.*?(?=<linearGradient id="face")/,light).replace('stdDeviation="2.2"','stdDeviation="2.8"'):defs
 const relief=(L('relief','969699 5b5b5e 353538 515154',.3)+L('polish','e5e5e6 b4b4b6 929295')).replaceAll('<linearGradient ','<linearGradient gradientUnits="userSpaceOnUse" gradientTransform="scale(24)" ')
 return '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200" stroke-linecap="round" stroke-linejoin="round"><title>'+name+'</title>\n<defs>'+metal+relief+material+'</defs>\n'+background+(clear?G('translate(-6 -6) scale(1.06)',body):body)+'</svg>\n'
}
function build(finish){
 const root=path.join(base,'cx-'+finish.toLowerCase())
 function walk(dir){
   fs.mkdirSync(path.join(root,dir),{recursive:true})
   for(const f of fs.readdirSync(path.join(reference,dir),{withFileTypes:true})){
     const rel=path.join(dir,f.name),out=path.join(root,rel)
     if(f.isDirectory()){walk(rel);continue}
     if(!rel.endsWith('.svg') && rel!=='index.theme')continue
     if(fs.lstatSync(out,{throwIfNoEntry:false})?.isSymbolicLink())fs.unlinkSync(out)
     if(f.isSymbolicLink()){fs.symlinkSync(fs.readlinkSync(path.join(reference,rel)),out);continue}
     const [size,group]=dir.split('/'),name=f.name.slice(0,-4)
     let content
     if(rel==='index.theme'){
       content=read(rel).replace('CX-B2F Dark','CX '+finish).replace(/^Comment=.*$/m,'Comment=Tanux Graphite · '+finish+' sculpted icons with adaptive Plasma controls')
     }else if(size==='scalable' && family.includes(group) && !name.endsWith('-symbolic')){
       content=svg(name,illustration(group,name),finish)
     }else content=read(rel)
     if(finish==='Light')content=content.replaceAll('#eef1fa','#313134').replace('Inherits=breeze-dark,breeze','Inherits=breeze,breeze-dark')
     fs.writeFileSync(out,content)
   }
 }
 walk('')
 console.log(root)
}
finishes.forEach(build)
