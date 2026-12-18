// Area over the last eight doublings. The two highlighted starts were selected post hoc.
import fs from 'node:fs'
const url=name=>new URL('../results/'+name,import.meta.url)
const series=new Map()
for(const row of fs.readFileSync(url('area30.csv'),'utf8').trim().split(/\r?\n/).slice(1)){
  const [s,k,,a]=row.split(',')
  if(+k<22)continue
  if(!series.has(s))series.set(s,[])
  series.get(s).push([+k,+a])
}
const x=k=>85+69*(k-22),y=a=>362-65*(Math.log10(a)-4)
const colors=['#006960','#b94017','#687997']
const items=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 442" role="img" aria-label="Two of eight starts show much faster growth, one after the old stopping point."><rect width="910" height="442" fill="white"/><g font-family="Arial,sans-serif" fill="#172f44">']
const label=(x,y,t,size=14,anchor='start',c='#172f44')=>items.push(`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" fill="${c}">${t}</text>`)
label(22,31,'Visited sites across eight starts',22)
for (const [i,t] of ['10k','100k','1m','10m','100m','1bn'].entries()){
 const yy=y(10**(4+i))
 items.push(`<path d="M85 ${yy}H637" stroke="#dce3ea"/>`)
 label(73,yy+5,t,14,'end')
}
for(let k=22;k<=30;k++)label(x(k),387,k,14,'middle')
label(361,421,'Moves (powers of two)',16,'middle')
items.push(`<path d="M223 72V362" stroke="#596069" stroke-dasharray="5 4"/>`)
label(223,64,'Earlier stop',13,'middle')
for(const [s,v] of [...series].reverse()){
 const idx=s==='RLLLRLLLLL@2026121814'?0:s==='RLLRLLLLLL@2026121811'?1:2
 const c=colors[idx],pos=v.map(([k,a])=>[x(k),y(a)])
 items.push(`<polyline points="${pos.join(' ')}" stroke="${c}" stroke-width="${idx===2?1.8:3.4}" fill="none"><title>${s}</title></polyline>`)
 for(const [xx,yy] of pos)items.push(`<circle cx="${xx}" cy="${yy}" r="${idx===2?2:4}" fill="${c}"/>`)
 if(idx<2)label(651,pos.at(-1)[1]+5,s,15,'start',c)
}
label(651,218,'Six other starts',15,'start',colors[2])
items.push('</g></svg>')
fs.writeFileSync(url('figures/area30.svg'),items.join('\n')+'\n')
