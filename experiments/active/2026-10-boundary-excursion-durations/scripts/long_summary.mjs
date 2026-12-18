// Recompute from committed tables only. All effects are fractions.
import assert from 'node:assert/strict'
import fs from 'node:fs'
const read=name=>fs.readFileSync(new URL('../results/'+name+'.csv',import.meta.url),'utf8')
  .trim().split(/\r?\n/).slice(1).map(s=>s.split(','))
const odd='RLLLRLLLLL@2026121814'
const specs=read('ten24').map(r=>r[0])
const mean=v=>v.reduce((a,b)=>a+b)/v.length
const stats=v=>[mean(v),Math.sqrt(v.reduce((s,x)=>s+(x-mean(v))**2,0)/(v.length-1))]
const fmt=v=>v.map(x=>x.toFixed(6)).join(' ')
if (process.argv[2]==='area'){
  const data=read('area30')
  const final=data.filter(r=>r[1]==='30')
  assert.deepEqual(final.map(r=>r[0]).sort(),specs.slice(0,8).sort())
  console.log('k area new/move width height fill')
  for (const [spec,k,t,a,,,,,esc,,, ,w,h] of data){
    assert.equal(esc,'false')
    if(spec===odd && +k>=24){
      const last=data.find(r=>r[0]===spec && +r[1]===k-1)
      const growth=(a-last[3])/(t/2)
      console.log(k,a,growth.toFixed(8),w,h,(a/(w*h)).toFixed(8))
    }
  }
  console.log('spec area area/moves')
  for(const [s,,t,a] of final) console.log(s,a,(a/t).toFixed(8))
  for(const rule of ['RLLLRLLLLL','RLLRLLLLLL']){
    const group=final.filter(r=>r[0].startsWith(rule)).map(r=>+r[3])
    console.log(rule,'area mean SD',fmt(stats(group)))
  }
} else {
  const late=read('ten26')
  assert.deepEqual(late.map(r=>r[0]),specs.filter(s=>s!==odd))
  const map=new Map(late.map(r=>[r[0],r]))
  const excess=(s,x)=>{
    if(s===odd)return x
    const r=map.get(s)
    return r[4]/r[3]-r[7]
  }
  const gaps=[]
  for(const x of [-1,1]){
    const ll=[],other=[]
    console.log('E bound',x,'suffix mean SD')
    for(let i=0;i<specs.length;i+=8){
      const suffix=specs[i].split('@')[0].slice(5)
      const deltas=[0,2,4,6].map(j=>{
        assert.equal(specs[i+j].replace('RLLRL','RLLLR'),specs[i+j+1])
        return excess(specs[i+j+1],x)-excess(specs[i+j],x)
      })
      const [m,sd]=stats(deltas)
      if(x===-1 || i===0)console.log(suffix,fmt([m,sd]))
      ;(suffix.startsWith('LL')?ll:other).push(m)
    }
    assert.equal(ll.length,7)
    assert.equal(other.length,21)
    const gap=mean(other)-mean(ll)
    gaps.push(gap)
    console.log('LL mean SD',fmt(stats(ll)),'negative',ll.filter(x=>x<0).length)
    console.log('other mean SD',fmt(stats(other)),'positive',other.filter(x=>x>0).length)
    console.log('gap',fmt([gap]),'excluding LLLLL',fmt([mean(other)-mean(ll.slice(1))]))
  }
  assert(Math.abs(gaps[0]-gaps[1]-2/28)<1e-10)
}
