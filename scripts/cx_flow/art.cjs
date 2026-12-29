const repeat=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const grad=(id,colors,x=0)=>'<linearGradient id="'+id+'" x2="'+x+'" y2="1">'+colors.split(' ').map((c,i,a)=>'<stop offset="'+i/(a.length-1)+'" stop-color="#'+c+'"/>').join('')+'</linearGradient>'
let defs=Object.entries({ocean:'76f1ff 1cacfa 3252d4',aqua:'cafffb 5be7ef 2694ed',gold:'fff39c ffb72f',red:'ff8371 ee384d',snow:'ffffff d1e4f7',iron:'eef6ff 98b2ce 7386a8',note:'ffc45c ff6938 f13e56',black:'384967 11192a',leaf:'b4e871 399854 035748 042d32',blade:'ebffa1 7ac75b 147551 003e39',rim:'efffff 709c91 9dd0bd'}).map(([id,v])=>grad(id,v,['leaf','blade'].includes(id)?.65:0)).join('')
const f=k=>k[0]==='#'?k:'url(#'+k+')'
const p=(d,k)=>'<path d="'+d+'" fill="'+f(k)+'"/>',l=(d,k,w)=>'<path d="'+d+'" fill="none" stroke="'+k+'" stroke-linecap="round" stroke-linejoin="round" stroke-width="'+w+'"/>',c=(x,y,r,k)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f(k)+'"/>',r=(x,y,w,h,a,k)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+a+'" fill="'+f(k)+'"/>'
const g=(s,t='',o=1)=>'<g transform="'+t+'" opacity="'+o+'">'+s+'</g>'
const icons=[
p('M24 1L44 12.5V35.5L24 47L4 35.5V12.5ZM24 12L14 18V30L24 36L34 30V18Z','aqua')+p('M4 12.5L14 18V30L4 35.5Z','#59d7ed')+p('M34 18L44 12.5V35.5L34 30Z','#2c9be9'),
c(24,24,21,'ocean')+g(l('M4 24H44M9 12Q24 19 39 12M9 36Q24 29 39 36M24 3C11 9 11 39 24 45C37 39 37 9 24 3Z','#e8ffff',2.2),'rotate(21 24 24)'),
p('M2 37V11Q2 6 7 6H17L23 12H41Q46 12 46 17V37Z','#f5a31f')+r(6,15,36,20,3,'snow')+p('M2 23Q2 19 7 19H41Q46 19 46 23V37Q46 42 41 42H7Q2 42 2 37Z','gold'),
r(4,8,40,36,5,'snow')+p('M4 19V12Q4 7 9 7H39Q44 7 44 12V19Z','red')+repeat(2,i=>r(12+i*21,3,3,10,1.5,'#495775'))+repeat(8,i=>r(10+i%4*8,23+Math.floor(i/4)*8,5,5,1.4,i===5?'#f34c46':'#849ab6')),
r(2,7,44,34,4,'iron')+r(3,8,42,32,3,'black')+l('M11 17L19 24L11 31','#fff',3.6)+l('M24 31H35','#56dcff',3.6),
p('M15 12Q15 9 18 8L40 3Q43 2 43 5V34C43 43 27 45 27 36Q27 30 37 30V14L21 18V38C21 47 5 49 5 40Q5 34 15 34Z','note'),
g(r(7,6,34,36,2,'#a3bfdf'),'rotate(13 24 24)')+g(r(5,7,38,36,2,'snow')+r(8,10,32,27,1,'aqua')+c(31,17,4,'gold')+p('M8 31L18 19L28 31L34 25L40 32V37H8Z','#2872d8')+p('M8 31L18 19L14 31L21 37H8Z','#164aa1'),'rotate(-7 24 24)'),
p('M4 14L24 2L44 14V37Q44 41 40 41H8Q4 41 4 37Z','#4984e8')+r(9,10,30,25,2,'snow')+p('M4 15L24 28L44 15V38Q44 41 40 41H8Q4 41 4 38Z','aqua')+p('M4 39L24 25L44 39Q43 41 40 41H8Q5 41 4 39Z','#6eb8ff'),
repeat(8,i=>g(r(20,1,8,12,2,'iron'),'rotate('+i*45+' 24 24)'))+c(24,24,18,'iron')+c(24,24,11,'#526984')+c(24,24,8.5,'ocean')]

const [tanux,web,files,calendar,terminal,music,photos,mail,settings]=icons
const notes=r(7,5,34,39,4,'snow')+r(7,6,34,10,2,'ocean')+
 repeat(4,i=>r(12+7*i,2,3,9,1.5,'#1d5892'))+
 repeat(3,i=>r(13,22+i*7,i===2?14:22,2.8,1,'#819cbd'))
const video=r(3,13,42,29,4,'black')+g(r(3,8,42,8,2,'iron')+
 repeat(4,i=>p('M'+(5+10*i)+' 16l5 -8h5l-5 8Z','#344764')),'rotate(-9 3 16)')+
 p('M19 20L33 28L19 36Z','note')
const chat=p('M5 8Q9 4 24 4Q46 4 46 21Q46 38 24 38H18L7 45L9 34Q-3 26 5 8Z','mint')+
 repeat(3,i=>c(14+10*i,21,2.8,'#fff'))
const calc=r(7,2,34,44,5,'black')+r(11,6,26,10,2,'aqua')+
 repeat(12,i=>r(11+i%4*7,20+7*Math.floor(i/4),5,5,1.6,i%4===3?'note':'snow'))
const weather=c(32,16,12,'gold')+p('M12 41C-1 41 -1 23 10 22C12 6 35 9 35 23C49 21 50 41 37 41Z','aqua')
const store=l('M15 17V12A9 9 0 0 1 33 12V17','#d1f4ff',4)+p('M6 14H42L45 41Q45 45 41 45H7Q3 45 3 41Z','ocean')+l('M24 21V36M17 29L24 36L31 29','#fff',3.6)
const apps={
 'start-here-kde-plasma':tanux,'system-file-manager':files,firefox:web,
 'internet-web-browser':web,'office-calendar':calendar,'utilities-terminal':terminal,
 elisa:music,'multimedia-player':music,'preferences-desktop-wallpaper':photos,
 thunderbird:mail,'internet-mail':mail,systemsettings:settings,knotes:notes,
 'internet-chat':chat,haruna:video,'multimedia-video-player':video,
 'accessories-calculator':calc,'org.kde.kweather':weather,'system-software-install':store,
 'accessories-text-editor':g(notes,'rotate(-8 24 24)')+g(r(32,9,7,29,1,'gold')+p('M32 38H39L35.5 45Z','#876649'),'rotate(24 35 28)'),
 clock:c(24,24,21,'snow')+l('M24 10V24L34 30','#244365',3.6)+c(24,24,3,'red'),
 'camera-photo':r(14,5,20,10,3,'iron')+r(2,11,44,31,5,'black')+c(24,26,12,'iron')+c(24,26,9,'ocean')+c(21,23,3,'#edffff')+c(39,16,2,'gold')
}
defs+=grad('mint','76f3ce 0cbd96 018475')+grad('purple','d7adff 8856ed 5632c2')
module.exports={defs,apps,files}
