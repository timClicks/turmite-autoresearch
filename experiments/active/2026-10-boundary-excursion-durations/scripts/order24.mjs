// Matched order test e7c2e58f. Run from the repository root.
import fs from 'node:fs'
import assert from 'node:assert/strict'
const census=fs.readFileSync('experiments/archive/2026-10-census-sweeps/results/census.csv','utf8')
const eligible=new Set(census.trim().split(/\r?\n/).filter(l=>l.endsWith(',blob')).map(l=>l.split(',')[0]))
const suffixes=[...eligible].filter(x=>/^RLLRL[LR]{4}$/.test(x)&&eligible.has('RLLLR'+x.slice(5))).map(x=>x.slice(5)).sort()
assert.equal(suffixes.length,13)
const seeds=[2026121801,2026121802,2026121803,2026121804]
const specs=suffixes.flatMap(s=>seeds.flatMap(i=>['RLLRL','RLLLR'].map(p=>p+s+'@'+i)))
if (process.argv[2]==='--specs') {
  console.log(specs.join('\n'))
} else {
  const rows=fs.readFileSync(new URL('../results/order24.csv',import.meta.url),'utf8').trim().split(/\r?\n/).slice(1).map(s=>s.split(','))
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
}
