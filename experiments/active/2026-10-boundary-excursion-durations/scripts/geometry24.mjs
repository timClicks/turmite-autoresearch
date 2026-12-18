// Q36 geometry registration 2c266c68. Optionally verify with a one-thread replay.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
const read = name => fs.readFileSync(new URL('../results/'+name,import.meta.url),'utf8').replaceAll('\r','')
const csv=read('geometry24.csv')
if (process.argv[2]) {
  const replay=execFileSync(process.argv[2],['--geometry'],{input:read('rev4_ants.csv'),
    encoding:'utf8',env:{...process.env,RAYON_NUM_THREADS:'1'}})
  assert.equal(replay.replaceAll('\r',''),csv)
}
const rows=csv.trim().split('\n').map(r=>r.split(','))
assert.deepEqual(rows.map(r=>r.slice(0,7).join(',')),read('depth24.csv').trim().split('\n'))
rows.shift()
assert.deepEqual(rows.map(r=>r[0]).sort(),read('rev4_specs.txt').trim().split('\n').sort())
const mean=v=>v.reduce((a,b)=>a+b)/v.length
const range=v=>Math.max(...v)-Math.min(...v)
const fmt=x=>x.toFixed(5)
for (const [label,d,g] of [['quarter',4,7],['eight',8,9]]) {
  const groups=new Map()
  for (const row of rows) {
    const rule=row[0].split('@')[0],o=row[d]/row[3],a=Number(row[g])
    assert(o>=0 && o<=1 && a>=0 && a<=1)
    if (!groups.has(rule)) groups.set(rule,[])
    groups.get(rule).push([o,a,o-a])
  }
  const means=[]
  console.log(label,'   O       SD      G       SD      E       SD')
  for (const [rule,group] of groups) {
    assert.equal(group.length,8)
    const stats=[0,1,2].flatMap(i=>{
      const v=group.map(row=>row[i]),m=mean(v)
      return [m,Math.sqrt(v.reduce((s,x)=>s+(x-m)**2,0)/7)]
    })
    means.push(stats)
    console.log(rule.padEnd(8),...stats.map(fmt))
  }
  const o=range(means.map(m=>m[0])),e=range(means.map(m=>m[4]))
  console.log('O range',fmt(o),'E range',fmt(e),'ratio',fmt(e/o),'all positive',means.every(m=>m[4]>0))
}
