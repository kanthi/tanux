// Run with Node 20+ from any directory. Keep aliases and adaptive controls
// aligned with the extended Tanux catalog and draw large illustrations here.
const fs = require('node:fs')
const path = require('node:path')
const {defs, apps, files} = require('./art.cjs')
const root = path.resolve(__dirname, '../../assets/icons')
const source = path.join(root, 'cx-b2f-dark')
const dest = path.join(root, 'cx-flow')
const colors = [
  [/discord|kdenlive|krita|gimp|inkscape|obsidian|slack|figma|emacs|ghostty|teams|twitch/, 'purple', '#392288'],
  [/blender|postman|vlc|gitlab|audacious|fire|pdf|youtube|reddit|video|mail|paint|bug|gitlab|power|shutdown/, 'red', '#a31946'],
  [/vim|chatgpt|spotify|calc|sheet|chat|phone|whatsapp|network|battery|android|leaf|ssl/, 'mint', '#03615e'],
  [/art|ink|krita|music|purple|obsidian|teams|code|development|font|game|draw/, 'purple', '#462698'],
  [/folder|archive|package|lock|key|password|audio|vlc|brave/, 'gold', '#a95406'],
  [/monitor|system|preferences|input|computer|drive|media|camera|device/, 'iron', '#254666']
]
function art(group, name) {
  if (group === 'apps' && apps[name]) return apps[name]
  if (group === 'places' && name === 'folder') return files
  let file = path.join(source, 'scalable', group, name+'-symbolic.svg')
  if (!fs.existsSync(file)) file = path.join(source,'22x22',group,name+'.svg')
  const xml = fs.readFileSync(file,'utf8')
  const size = Number(xml.match(/viewBox="0 0 (\d+)/)[1])
  const [,tone,ink] = colors.find(([pattern])=>pattern.test(name)) || [null,'ocean','#1758aa']
  let glyph = xml.slice(xml.indexOf('<g '),xml.lastIndexOf('</svg>'))
  const badge = glyph.match(/<g transform="translate\(4.8 6.3\) scale\(.60\)">(.*)<\/g><\/g>\s*$/s)
  if (group === 'places' && name.startsWith('folder-') && badge) {
    return files+'<g transform="translate(13 19.5) scale(.91)" color="#985009">'+badge[1]+'</g>'
  }
  // Give the background contours a light-to-dark face and ink the line work.
  // Stroke-only artwork needs a brighter color on dark panels.
  const line = glyph.includes('fill="currentColor"') ? ink : '#55caff'
  // Preserve the hierarchy of two-tone symbols even when both paths are fills.
  let first = true
  const layered = /opacity="0?\.\d+"/.test(glyph)
  glyph = glyph.replace(/color="#[\da-f]+"/gi,'color="'+line+'"')
    .replaceAll('fill="currentColor"', () => {
      const result = first || !layered ? 'fill="url(#'+tone+')"' : 'fill="#f3fbff"'
      first = false
      return result
    })
    .replaceAll('stroke="currentColor"','stroke="'+line+'"')
    .replace(/opacity="0?\.\d+"/g,'opacity=".88"')
  return '<g transform="scale('+(48/size)+')" fill="none">'+glyph+'</g>'
}
function write(dir) {
  fs.mkdirSync(path.join(dest,dir),{recursive:true})
  for (const item of fs.readdirSync(path.join(source,dir),{withFileTypes:true})) {
    const rel = path.join(dir,item.name)
    if (item.isDirectory()) {write(rel); continue}
    if (rel!=='index.theme' && !rel.endsWith('.svg')) continue
    const file=path.join(source,rel), out=path.join(dest,rel)
    if (fs.lstatSync(out,{throwIfNoEntry:false})?.isSymbolicLink()) fs.unlinkSync(out)
    if (item.isSymbolicLink()) {fs.symlinkSync(fs.readlinkSync(file),out); continue}
    const [size,group]=dir.split('/')
    const name=item.name.slice(0,-4)
    let data
    if (rel==='index.theme') {
      data=fs.readFileSync(file,'utf8').replace('CX-B2F Dark','CX Flow')
        .replace(/^Comment=.*$/m,'Comment=Open silhouettes, sky blue accents and adaptive Plasma controls')
    } else if(size==='scalable' && ['apps','devices','categories','places','mimetypes'].includes(group) && !name.endsWith('-symbolic')) {
      const shape=art(group,name)
      const paints=defs.match(/<linearGradient.*?<\/linearGradient>/g).filter(s=>shape.includes('url(#'+s.split('"')[1]+')')).join('')
      data='<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48" stroke-linecap="round" stroke-linejoin="round">\n<title>'+name+'</title><defs>'+paints+'</defs>\n'+shape+'</svg>\n'
    } else data=fs.readFileSync(file,'utf8')
    fs.writeFileSync(out,data)
  }
}
write('')
