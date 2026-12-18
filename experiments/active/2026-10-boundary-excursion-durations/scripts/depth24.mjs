// Run from repo root. Optional binary argument verifies an independent replay.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
const results = new URL('../results/', import.meta.url)
const read = name => fs.readFileSync(new URL(name,results),'utf8').replaceAll('\r','')
const csv = read('depth24.csv')
if (process.argv[2]) {
  const replay = execFileSync(process.argv[2], {encoding:'utf8', input:read('rev4_ants.csv'),
    env:{...process.env,RAYON_NUM_THREADS:'1'}})
  assert.equal(replay.replaceAll('\r',''),csv)
}
const specs = read('rev4_specs.txt').trim().split('\n')
const rows = csv.trim().split('\n').slice(1).map(row=>row.split(','))
assert.deepEqual(rows.map(r=>r[0]).sort(),specs.sort())
const groups = new Map()
for (const [spec,...counts] of rows) {
  const [,,t,d,r,u] = counts.map(Number)
  assert(0 < d && d <= r && r+u <= t)
  const rule=spec.split('@')[0]
  if (!groups.has(rule)) groups.set(rule,[])
  groups.get(rule).push([d/(r+u),d/r,d/t])
}
for (const [rule,group] of groups) {
  assert.equal(group.length,8)
  const stats = [0,1,2].flatMap(i=>{
    const v=group.map(row=>row[i])
    const mean=v.reduce((a,b)=>a+b)/8
    return [mean,Math.sqrt(v.reduce((s,x)=>s+(x-mean)**2,0)/7)]
  })
  console.log(rule,...stats.map(x=>x.toFixed(4)))
}
