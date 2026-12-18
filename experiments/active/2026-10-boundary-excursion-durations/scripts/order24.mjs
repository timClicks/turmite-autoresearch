// Matched order test e7c2e58f. Run from the repository root.
import fs from 'node:fs'
import assert from 'node:assert/strict'
const census=fs.readFileSync('experiments/archive/2026-10-census-sweeps/results/census.csv','utf8')
const eligible=new Set(census.trim().split(/\r?\n/).filter(l=>l.endsWith(',blob')).map(l=>l.split(',')[0]))
const ten=process.argv.includes('--ten')
const suffixes=[...eligible].filter(x=>x.startsWith('RLLRL')&&x.length===(ten?10:9)&&eligible.has('RLLLR'+x.slice(5))).map(x=>x.slice(5)).sort()
assert.equal(suffixes.length,ten?28:13)
const seeds=[2026121801,2026121802,2026121803,2026121804].map(x=>ten?x+10:x)
const specs=suffixes.flatMap(s=>seeds.flatMap(i=>['RLLRL','RLLLR'].map(p=>p+s+'@'+i)))
if (process.argv.includes('--specs')) {
  console.log(specs.join('\n'))
} else {
  const rows=fs.readFileSync(new URL(ten?'../results/ten24.csv':'../results/order24.csv',import.meta.url),'utf8').trim().split(/\r?\n/).slice(1).map(s=>s.split(','))
  assert.deepEqual(rows.map(r=>r[0]),specs)
  const stats=v=>{
    const m=v.reduce((a,b)=>a+b)/v.length
    return [m,Math.sqrt(v.reduce((s,x)=>s+(x-m)**2,0)/(v.length-1))]
  }
  const fmt=v=>v.map(x=>x.toFixed(5)).join(' ')
  const panel=[[],[]]
  console.log('S    quarter SD       eight    SD')
  suffixes.forEach((s,j)=>{
    const report=[[4,7],[8,9]].flatMap(([d,g],k)=>{
      const excess=r=>r[d]/r[3]-r[g]
      const delta=seeds.map((_,i)=>{
        const n=8*j+2*i
        return excess(rows[n+1])-excess(rows[n])
      })
      const result=stats(delta)
      panel[k].push(result[0])
      return result
    })
    console.log(s,fmt(report))
  })
  for (const [j,v] of panel.entries()) console.log(j?'eight':'quarter',fmt(stats(v)),'positive',v.filter(x=>x>0).length)
  if (ten) for (const [j,v] of panel.entries()) {
    for (const count of [null,0,1,2,3,4,5]) {
      const [ll,other]=[true,false].map(flag=>v.filter((_,i)=>{
        const s=suffixes[i]
        return s.startsWith('LL')===flag && (count===null || s.split('R').length-1===count)
      }))
      if (!ll.length || !other.length) continue
      if (count===null) {
        assert.equal(ll.length,7)
        console.log(j?'eight':'quarter','LL',fmt(stats(ll)),'negative',ll.filter(x=>x<0).length,
          'other',fmt(stats(other)),'positive',other.filter(x=>x>0).length)
      }
      console.log('R',count??'all','n',ll.length,other.length,'gap',fmt([stats(other)[0]-stats(ll)[0]]))
    }
  }
  // Exploratory sensitivity only. The registered comparisons above retain every start.
  if (ten) {
    const excess=r=>r[4]/r[3]-r[7]
    const i=suffixes.indexOf('LLLLL')
    assert.equal(rows[8*i+7][0],'RLLLRLLLLL@2026121814')
    const delta=seeds.map((_,k)=>excess(rows[8*i+2*k+1])-excess(rows[8*i+2*k]))
    const other=panel[0].filter((_,j)=>!suffixes[j].startsWith('LL'))
    const rest=panel[0].filter((_,j)=>j!==i && suffixes[j].startsWith('LL'))
    console.log('LLLLL paired deltas',fmt(delta))
    for(const ll of [[...rest,stats(delta.slice(0,3))[0]],rest]) {
      console.log('LL pairs',ll.length,'negative',ll.filter(x=>x<0).length,
        'gap',fmt([stats(other)[0]-stats(ll)[0]]))
    }
  }
}
