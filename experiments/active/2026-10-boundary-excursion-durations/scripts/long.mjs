// Replay the pinned ten24 panel. Checkpoints are keyed by executable and input.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import {execFileSync} from 'node:child_process'
const [mode,exe]=process.argv.slice(2)
const path=f=>new URL('../'+f,import.meta.url)
const read=f=>fs.readFileSync(path('results/'+f),'utf8').replaceAll('\r','')
const old=read('ten24.csv')
const [header,...rows]=old.trim().split('\n')
const specs=rows.map(r=>r.split(',')[0])
const odd='RLLLRLLLLL@2026121814'
assert.equal(specs.length,224)
assert.equal(specs[7],odd)
const sha=createHash('sha256').update(fs.readFileSync(exe)).update(old).digest('hex')
fs.mkdirSync(path('scratch/long'),{recursive:true})
function chunk(key,args,list) {
  const file=path('scratch/long/'+sha+'-'+key+'.done')
  if (!fs.existsSync(file)) {
    const text=execFileSync(exe,args,{input:list.join('\n')+'\n',encoding:'utf8',
      env:{...process.env,RAYON_NUM_THREADS:'4'}}).replaceAll('\r','')
    fs.writeFileSync(new URL(file.href+'.tmp'),text)
    fs.renameSync(new URL(file.href+'.tmp'),file)
  }
  console.log('complete',key)
  return fs.readFileSync(file,'utf8').trim().split('\n')
}
function save(file,lines) {
  const text=lines.join('\n')+'\n'
  if (fs.existsSync(path('results/'+file))) assert.equal(read(file),text)
  else fs.writeFileSync(path('results/'+file),text,{flag:'wx'})
}
if (mode==='area') {
  const out=[]
  for (const [n,list] of [[32768,[odd]],[8192,specs.slice(0,7)]]) {
    let data=chunk('area'+n,['30',String(n)],list)
    if(data.some(r=>r.includes(',true,'))) data=chunk('retry'+n,['30',String(2*n)],list)
    assert(!data.some(r=>r.includes(',true,')))
    if (!out.length) out.push(data[0])
    out.push(...data.slice(1))
  }
  for (const spec of specs.slice(0,8)) {
    const matches=out.filter(r=>r.startsWith(spec+',24,'))
    assert.equal(matches.length,1)
    const v=matches[0].split(',')
    assert.deepEqual([v[3],v[4],String(2**23-v[6])],rows[specs.indexOf(spec)].split(',').slice(1,4))
  }
  assert.equal(out.filter(r=>r.includes(',30,1073741824,')).length,8)
  save('area30.csv',out)
} else if (mode==='depth') {
  assert.equal(chunk('baseline',['--paired'],specs).join('\n')+'\n',old)
  const list=specs.filter(s=>s!==odd),out=[header]
  for(let i=0;i<list.length;i+=16){
    const group=list.slice(i,i+16)
    const [h,...data]=chunk('depth'+i,['--extend'],group)
    assert.equal(h,header)
    assert.deepEqual(data.map(r=>r.split(',')[0]),group)
    out.push(...data)
  }
  save('ten26.csv',out)
} else throw Error('use area or depth')
