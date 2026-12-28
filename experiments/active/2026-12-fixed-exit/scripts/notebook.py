"""Build and execute the research notebook against committed evidence."""
import asyncio
import sys
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
p=Path(__file__).resolve().parents[1]
md=nb.v4.new_markdown_cell
code=nb.v4.new_code_cell
book=nb.v4.new_notebook(metadata={"kernelspec":dict(name="python3",language="python",display_name="Python 3")})
book.cells=[
md("""# What takes longer on a bigger board?
Take one ant on a growing visited set. Count distance to the visited boundary including holes. At depth 48 start two clocks. Stop one after moving Manhattan distance 16, the other on hitting 32 or 64. Re-arm only on returning to 48 after exit. A third interval runs from 64 back to 48. No selection on eventual excursion duration or peak.

The initial area bands are [16384,32768) and [65536,131072). The six familiar rules have two development and sixteen new confirmatory radius-two patches each. See README.md for all seed lists, gates and recipes. Averages and sample SD use starts. Repeat visits within a start supply its estimate, never independent error bars."""),
code("""import random, hashlib
from pathlib import Path
import polars as pl
random.seed(20261224)
root=next(x for x in [Path.cwd(),*Path.cwd().parents] if (x/'Cargo.toml').is_file())
r=root/'experiments/active/2026-12-fixed-exit/results'
print('Evidence f82b430ea7e1199c2104c379bf67075c571118fe')
for f in sorted(r.glob('*.csv')):
    print(f.name, hashlib.sha256(f.read_bytes().replace(bytes([13,10]),bytes([10]))).hexdigest())
read=lambda name: pl.read_csv(r/(name+'.csv'),infer_schema_length=None)
for name in ['pilot','confirm','follow','hold']:
    print(name,read(name).group_by('m').agg(pl.len(),pl.col('ok').sum(),(pl.col('status')!='done').sum().alias('incomplete')).sort('m').rows())"""),
code("""a=read('rules')
print(a.group_by('m').agg(pl.col('P1').count().alias('supported'),pl.col('P1').sum().alias('pass')).sort('m'))
s=a.filter(pl.col('m')==48)
print(s.select('rule','n','strip','diamond','deep','ratio','share'))
print(s.select('rule','std_diamond','std_deep','s0_deep','s1_deep','s2_deep'))
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(9,3.4),sharey=True)
for i,row in enumerate(s.iter_rows(named=True)):
    for k,dy,color in [('strip',-.12,'#296496'),('diamond',.12,'#ba5318')]:
        axes[0].errorbar(row[k],i+dy,xerr=row[k+'_sd'],fmt='o',color=color,label=k if not i else None)
    for k,dy,color,label in [('deep',-.12,'#296496','ant'),('rdeep',.12,'#ba5318','walk')]:
        axes[1].errorbar(row[k],i+dy,xerr=row[k+'_sd'],fmt='o',color=color,label=label if not i else None)
axes[0].set_yticks(range(6),s['rule'].to_list())
for ax,x,title in zip(axes,[1,0],['Time ratio','Change in inward probability']):
    ax.axvline(x,color='gray',ls=':')
    ax.set_xlabel(title)
    ax.legend(fontsize=8)
fig.tight_layout()
plt.show()"""),
md("""Bars show between-start SD. Only one rule passes the joint stability prediction at 48. The displacement time hardly changes, but inward exits become more common. The share column attributes 73–94% of the extra time after first arrival to intervals from 64 back to 48. At 72 only one rule has enough support. All excluded starts there lack sufficient shared arrival mass, including empty samples."""),
code("""g=read('geometry')
print(g.select('rule','ng','dp','dt','G1','G2'))
print(g.select('rule','observed_med','scaled_med','double_med','persist_med'))
print(read('disk').select('rule','disk_med','paired','other','wins'))"""),
md("""## Can a colour-blind walk predict the change?
Tripling both area bands makes depth 72 accessible on five rules. On fresh starts a random walk from each actual site on the frozen map predicts both the inward shift and the change in mean 88→72 wait. dp and dt are signed probability and strip ratio residuals. The walk gets target sites. Its median relative error beats doubling on all five. A disk using just the planned area windows also does well post hoc. The paired walk beats disk and mismatched starts in mean error in only three rules.

## A prediction without the target sites
For constant diffusivity in a disk, mean exit time is proportional to the squared radius minus squared starting radius. On a contour at depth m, starting 16 further in, the difference is 32(R−m−8). Approximate R by the equal-area radius at the geometric midpoint. Change the radius ratio to 1.5 on another 16 starts per rule. Require the same pairs at both depths."""),
code("""from math import sqrt,pi
R=sqrt(49152*sqrt(2)/pi)
for m in (24,72):
    print(m,(1.5*R-m-8)/(R-m-8))
h=read('forecast')
print(h.select('rule','n','observed24','sd24','observed72','sd72','higher','H'))
print(h.select('rule','err24','base24','err72','base72'))
print(read('nested').select('rule','k0','k1','share','diamond24','diamond72'))"""),
md("""The joint prediction fails with three wins among five supported rules. RLRLRLLL narrowly loses to radius scaling at 24. RLLLRRLRRRLR goes the other way on average. Post hoc its mean number of 88→72 waits per 40→24 wait nearly doubles, yet this count change accounts for only 36.5% of added time.

These are conditional comparisons. Geometry, arrival history and tape evolve together. A stable local clock can coexist with remote trapping. A linear deep wait would help explain cube-root growth only if access and boundary productivity also cooperate. Next predict how often an ant reaches each contour from the rim.""")]
book.cells.extend([
md("""## A correction and a test of access

The first nesting argument assumed an excursion could never skip a contour. Filling a hole can do just that. A scaled rotor oracle caught it. For RLRLRLLL 73 waits were outside any observed 40→24 passage. The corrected count share is 27.79%. The other rules agree. In the new panel require an observed 24 before arming at 40.

On 16 fresh starts per rule, K counts complete 88→72 waits per passage. K = probability of getting to 88 times mean number of waits among passages that do. Split the growth in this product using midpoint weights. Separately forecast time per site by multiplying the predicted crossing rate and the predicted return clock. A contour of effective radius b inside radius R gives a proposed b²/R time contribution."""),
code("""print(read('nested_corrected').select('rule','unmatched','elapsed','share'))
a=read('traffic').filter(pl.col('n')>=12)
print(a.select('rule','p0','p1','M0','M1','access','repeat'))
print(a.select('rule','firstaccess','firstrepeat','K','rwK','B','G'))
print(a.select('rule','errtime72_med','fixed72_med','errgrowth_med','plain_med'))"""),
md("""On RLLLRRLRRRLR repeat visits account for just over half the increase. Keeping only the first passage per boundary excursion reverses the ranking. B and G both miss the panel gate with three wins. A single growth forecast can conceal opposing errors in how often the ant gets in and how long it stays.

## Where does the ant turn back?

On another 16 starts per rule compare the focal rule with RLRLLLLLLRLR. From each return to 72 after hitting 88, getting to 24 before 88 requires three successive successes. Log probability differences add. Each random walk begins at the ant's actual site for that stage."""),
code("""print(read('stages').select('rule','p0','p1','p2','change','excess','excess_sd','gap'))
print(read('interventions').select('rule','original','reverse','shuffle','turn','full'))
print(read('profile').select('rule','original','shuffle','pooled','uniform','walk','contrast'))"""),
md("""The largest change for the focal rule comes after crossing 40 on the way out. The full excess drop misses its .04 threshold. On new sites, shuffling within depth makes the drop bigger. Another fresh set then tests pooling across depths. Compare each start with itself. Positive values below indicate that preserving each depth's counts makes the large-territory escape penalty larger."""),
code("""a=read('pool')
fig,ax=plt.subplots(figsize=(8,3.4))
for i,name in enumerate(a['rule'].unique().sort()):
    sample=a.filter(pl.col('rule')==name)
    diff=100*(sample['shuffle']-sample['pooled'])
    assert len(diff)==16
    print(name, 'mean, SD, positive', round(diff.mean(),2), round(diff.std(),2), (diff>0).sum())
    ax.scatter(diff,[i+((j%5)-2)*.045 for j in range(16)],color=['#a74625','#225785'][i],alpha=.75)
    ax.plot(diff.mean(),i,marker='D',color='black')
ax.set_yticks([0,1],a['rule'].unique().sort().to_list())
ax.set_ylim(-.45,1.45)
ax.axvline(0,color='gray',ls=':')
ax.set_xlabel('Depth shuffle minus pooled shuffle, change in escape (percentage points)')
ax.set_title('One point per start, diamonds show means')
fig.tight_layout()
plt.show()"""),
md("""On 13 of 16 focal starts the difference is positive. The mean is 13.7 percentage points with SD 14.8, versus 1.0 with SD 2.5 on the comparator. Global colour counts are identical across the paired shuffles. Changing the allocation by depth matters in these edited states. This does not prove that the natural trajectories require the same mechanism, or that it sets the growth exponent. A next test should predict escape from the field before launching an ant. See the README for all registrations, unsupported starts and exact commands.""")
])
book.cells.extend([
md("""## Can we predict the next escape?
At the late 40 landmark, success means hitting 24 before returning to 88. Each panel uses 16 new starts per rule. Positive declines mean less escape in the larger area window. The first panel compares independent draws of initial phases at exact depth (D), in eight-cell bins (C) and across the annulus (P). Each site then evolves normally. The product of errors in two independent halves estimates squared error without the extra simulation variance. Only raw loss scores the actual four draws."""),
code("""for row in read('prediction').to_dicts():
    print(row['rule'], {k:round(row[k],6) for k in
        ('D','C','P','gain_loss','gain_loss_sd','gain_loss_pos','gain_within','first_gain_loss','D_ae','D_raw','prior_loss')})
for row in read('components').to_dicts():
    print(row['rule'], {k:round(row[k],6) for k in
        ('coarse','hidden','hidden_sd','hidden_win_pos','outer','interaction','blend_loss','blend_raw','prior_loss')})"""),
md("""The exact profile missed the positive-start, centred gain and decline error criteria. In a second panel, split phase into immediate turn and phase conditional on turn. The latter contributed just 15% of the focal difference under symmetric averaging of both orders. The separate spatial split assigned 91% to depths 25–40. Those shares can overlap. Shrinking toward the historical probability helped after simulation correction, but the noisy four-draw blend lost to that prior.

## Testing the overlap on untouched starts
Four edited arms retain the depth dependence of the immediate turn everywhere (T), only at 25–40 (S), only deeper (J) or nowhere (P). Separately, predict natural exits with two frozen fits from panel two. Both see log area. One also sees the two shallow right-turn fractions. These observations require seeing the larger field when the ant arrives."""),
code("""data=read('joint')
print(read('weights').select('rule','model','intercept','beta0','beta1','beta2'))
assert data.height==32 and data['ok'].sum()==32
print('launches', (data['n0']+data['n1']).sum(), 'caps', data['caps'].sum())
fig,axes=plt.subplots(1,2,figsize=(9,3.6))
for name in sorted(data['rule'].unique()):
    a=data.filter(pl.col('rule')==name)
    print(name, 'S vs J wins', (a['S']>a['J']).sum())
    for k in ['natural','TP','SP','area_ae','turn_ae','gain_loss','gain_within','first_gain_loss']:
        print(k, 'mean, SD, positive',round(a[k].mean(),6),round(a[k].std(),6),(a[k]>0).sum())
    axes[0].scatter(100*a['TP'],100*a['SP'],label=name,alpha=.7)
    axes[1].scatter(100*a['area_ae'],100*a['turn_ae'],alpha=.7)
for ax,x,y in zip(axes,['All depths','Area only'],['Shallow only','Area and shallow turns']):
    lo,hi=ax.get_xlim()
    ax.plot([lo,hi],[lo,hi],ls=':',color='gray')
    ax.set(xlabel=x,ylabel=y)
axes[0].set_title('Edited decline above pooling (pp)')
axes[1].set_title('Natural decline error (pp)')
axes[0].legend(fontsize=8)
fig.tight_layout()
plt.show()"""),
md("""One dot per patch. On the left, the shallow intervention recovered 86% of the mean focal effect. The paired gap between the full and shallow effects is 0.96 points, SD 2.44, positive on 10/16 starts, and a start-level bootstrap puts the ratio between about 70% and 103%. On the right, below the diagonal favours the two extra counts. They cut mean absolute error by 1.93 percentage points on the focal rule, SD 3.78, with 11/16 starts improved. That gain is about two between-start standard errors on 16 starts, so it is suggestive; after allowing for sampling noise, about 3 points of RMS error remain with the counts, versus about 6 with area alone. Brier gain cleared the win count but missed .002. The comparator barely changed, but its own natural decline was only about 2.4 points, so its bound was close to automatic. These scores measure different things. A field summary can track variation across starts while giving little resolution within a window. An open question is why that summary changes with growth, and whether earlier fields predict it.""")
])

book.cells.extend([
md("""## When did these cells acquire their turns?
For each late approach to depth 40, take the cells currently at depths 25–32. Follow those same cells backwards. Depth only increases, so entry at 9 means the first time depth reached or crossed 9. Keep the membership fixed when comparing these past turns with the launch. Compare small and large windows within each of 16 patches per rule (202612250101–116). The cells in the two windows can differ. A positive difference means R was more frequent in the smaller window."""),
code("""from statistics import covariance, variance, mean, stdev
history=read('history')
assert history.height == 32*2*2*3 and history['ok'].min()==1 and history['gaps'].max()==0
focal='RLLLRRLRRRLR'
def paired(rule, sample='launch', depth=25):
    a=history.filter((pl.col('rule')==rule)&(pl.col('sample')==sample)&(pl.col('depth')==depth)).sort('seed','window')
    assert a.height==32 and a['window'].to_list()==[0,1]*16
    assert a['seed'].to_list()==[s for s in range(202612250101,202612250117) for _ in range(2)]
    assert (a['now']-a['e'+str(depth)]-a['lr']+a['rl']).abs().max()<1e-12
    return {k:[x-y for x,y in zip(a[k][::2],a[k][1::2])] for k in
            ('e1','e9','e17','e25','now','net','touched','lr','rl')+ (('e33',) if depth==33 else ())}
def stats(x):
    return round(mean(x),6), round(stdev(x),6), sum(v>0 for v in x)
for rule in sorted(history['rule'].unique()):
    for sample in ['launch','first','area']:
        d=paired(rule,sample)
        print(rule,sample,'entry and current, paired mean / SD / positive',stats(d['e25']),stats(d['now']))
d=paired(focal)
x,y=d['now'],d['e25']
def share(x,y):
    return covariance(x,y)/variance(x)
loo=[share(x[:i]+x[i+1:],y[:i]+y[i+1:]) for i in range(len(x))]
print('Entry / current means',mean(y)/mean(x),'covariance share',share(x,y),'leave one out',min(loo),max(loo))
print('Depth 33 entry and current',stats(paired(focal,depth=33)['e33']),stats(paired(focal,depth=33)['now']))"""),
md("""Entry at 25 already carries the gap. Rewriting adds right turns in both windows, slightly more in the larger one. This damps the contrast and lets the entry share exceed one. The covariance share measures alignment between paired differences. It is not a fraction of variance explained.

## Does reaching three writes matter?
A fresh area sample (202612250201–216) groups those cells by whether they had at least three departures at depths 1–24. Write the entry proportion as h u + (1−h) v, where h is the fraction reaching three and u and v are conditional right-turn fractions. Compare the two windows by averaging both orders of changing h and changing the conditional proportions. In the right plot each dot is one patch."""),
code("""panel=read('revisit')
a=panel.filter(pl.col('rule')==focal).sort('seed')
b=panel.filter(pl.col('rule')!=focal)
assert a.height==b.height==16 and a['ok'].sum()==16 and b['ok'].sum()==0
assert (a['right']-a['mix']-a['high']-a['low']).abs().max()<1e-12
for k in ['one0','one1','h0','h1','u0','u1','v0','v1','right','mix','high','low']:
    print(k,stats(a[k].to_list()))
print('Ratio of means',a['mix'].mean()/a['right'].mean())
print('Comparator empty groups',b['empty'].sum(),'descriptive only',stats(b['right'].to_list()))
fig,axes=plt.subplots(1,2,figsize=(9,3.9),layout='constrained')
keys=['e1','e9','e17','e25','now']
for i in range(16):
    axes[0].plot([100*d[k][i] for k in keys],color='#25658c',alpha=.2)
axes[0].plot([100*mean(d[k]) for k in keys],color='#163f5c',marker='o',lw=2.5)
axes[0].set(xticks=range(5),xticklabels=['1','9','17','25','Launch'],xlabel='Depth on entry, then current turn',ylabel='Small minus large R fraction (pp)',title='Same cells at different depths')
axes[0].axhline(0,color='gray',ls=':')
axes[1].plot([0,30],[0,30],color='gray',ls=':')
axes[1].scatter(100*a['right'],100*a['mix'],color='#a74625',alpha=.8)
axes[1].set(xlabel='Full R difference at depth 25 (pp)',ylabel='Contribution from group sizes (pp)',title='Three or more writes versus fewer')
plt.show()"""),
md("""On the left, each light line is a patch and the dark line is their mean. On the right, group sizes account for 95.7% of the mean difference. The phase prediction failed. Only about 49% of cells began depth 1 at phase 1. Among cells with at least three interior writes about 58% instructed R at depth 25 in both windows. This is close to the fraction of R letters in the rule, but one binary statistic cannot establish uniform phases. The comparator had an empty group on 2,480 of 2,496 snapshots, so its conditional prediction remains untested. These histories condition on which cells are still in the strip. What controls the fraction reaching three writes before the boundary moves away?""")
])

book.cells.extend([
md("""## Was there less time to write?
In a new panel (202612251101–116), start each cell's clock on entry at depth 1. Stop on reaching or crossing 25. The sample is still the cells seen at 25–32 at the area checkpoints. Compare an independently chosen small and large observation from the same patch. Truncate both at the shorter record, retaining all cells with no visits. This requires no estimate of when a third write would have happened after the boundary passed.

The second clock credits each step with the reciprocal of current visited area. It measures expected visits under hypothetical uniform site choice. The real ant has no obligation to sample uniformly. All differences below use patches as replicates."""),
code("""time=read("exposure")
assert time.height==time["ok"].sum()==32
for rule in sorted(time["rule"].unique()):
    t=time.filter(pl.col("rule")==rule)
    assert t.height==16
    assert (t["common3"]+t["extra"]-t["hit3"]).abs().max()<1e-12
    assert (t["zero"]+t["one"]+t["two"]+t["hit3"]).abs().max()<1e-12
    print(rule, "large/small time", round(t["steps_l"].mean()/t["steps_s"].mean(),3))
    for key in ["steps","units","hit1","hit2","hit3","common3","scaled3","fixed"]:
        print(key,round(t[key+"_s"].mean(),5),round(t[key+"_l"].mean(),5),stats(t[key].to_list()))
t=time.filter(pl.col("rule")==focal)
print("First / third drop",t["hit1"].mean()/t["hit3"].mean())
print("Scaled / ordinary common drop",t["scaled3"].mean()/t["common3"].mean())"""),
md("""All 16 focal patches gave more time in the large window. Yet the third-write fraction fell by 17.34 percentage points. Under equal step counts the gap was 47.42 points. The longer records compensated for part of it. Dividing by area attenuated the gap but left 18.68 points. Zero interior writes explained only 51% of the full difference, missing the 75% prediction. Almost as much came from exactly one interior write.

## What happened before depth 1?
A fresh panel (202612251201–216) counts every boundary departure b and interior departure i before reaching 25. Here a positive difference means **more** low counts in the larger window. Exactly two total writes is a subset of i < 3. Within i ≥ 3 we can check the full phase histogram against uniformity."""),
code("""counts=read("boundary")
assert counts.height==counts["ok"].sum()==32
for rule in sorted(counts["rule"].unique()):
    a=counts.filter(pl.col("rule")==rule)
    print(rule, "two total",stats(a["total2"].to_list()), "under three interior",stats(a["low"].to_list()))
    for suffix in ["_s","_l"]:
        bins=[f"p{j}"+suffix for j in range(12)]
        assert (a["total2"+suffix]<=a["low"+suffix]+1e-12).all()
        for row in a.select(bins+["tv"+suffix]).rows():
            assert abs(sum(row[:-1])-1)<1e-12
            assert abs(sum(abs(x-1/12) for x in row[:-1])/2-row[-1])<1e-12
        print(suffix,"phase means",[round(a[k].mean(),5) for k in bins])
        for k in ["zero_b1","zero_b2","zero_other","one_b1","one_b2","one_other","tv","right"]:
            col=a[k+suffix].drop_nulls()
            if len(col)>=12:
                print(k,stats(col.to_list()))
a=counts.filter(pl.col("rule")==focal)
print("Share of the mean increase",a["total2"].mean()/a["low"].mean())
fig,axes=plt.subplots(1,2,figsize=(9,3.9),layout="constrained")
for j,k in enumerate(["hit3","common3","scaled3"]):
    axes[0].scatter([j+(i%5-2)*.04 for i in range(16)],100*t[k],alpha=.65,color="#25658c")
    axes[0].scatter(j,100*t[k].mean(),marker="D",color="black")
axes[0].set(xticks=[0,1,2],xticklabels=["Full","Equal steps","Area scaled"],ylabel="Small minus large (pp)",title="Three or more interior writes")
axes[0].axhline(0,color="gray",ls=":")
axes[1].plot([0,45],[0,45],ls=":",color="gray")
axes[1].scatter(100*a["low"],100*a["total2"],color="#a74625")
axes[1].set(xlabel="Increase with fewer than three interior (pp)",ylabel="Increase with exactly two total (pp)",title="Counting boundary writes as well")
plt.show()"""),
md("""Each dot is a patch of RLLLRRLRRRLR. The diamonds on the left show means. The second panel attributes 95.3% of the mean increase to exactly two total writes. The conditional test missed 90% for one interior write in the small window. The mean phase distance exceeded .025 in the large window. The comparator had no low group here. These observations select cells that remained in the strip. Do cells reach a third departure later, or do some stay at two while the boundary recedes?""")
])

book.cells.extend([
md("""## Did the ant have a chance to enter?
Follow every cell from its second departure. Its checkerboard colour fixes its arrival axis because the heading changes axis every step. A choice at either eligible neighbour ends in a return or a missed turn. Count the former at arrival. The area at departure determines the band, [49152,98304) or [110592,221184). No later strip selection. PatchedAnt radius 2, seeds 202612280101–116 per word, 4096 square. Stop 2²³ moves after area 221184, with edge and 2²⁹ guards. Registrations 0fc4fb0 and aac347e. See README for gates and commands.

First compare fractions of **all** enrolled cells still awaiting return after 2²³ moves. Differences are large minus small in percentage points. Every start counts equally."""),
code("""o=read("opportunities")
j=read("adjacent")
assert o.height==192 and j.height==64 and (o["status"]=="done").all()
assert o["n"].min()>=1000
def band(r,b,clock="long"):
    t=o.filter((pl.col("rule")==r)&(pl.col("band")==b)&(pl.col("clock")==clock)).sort("seed")
    assert t.height==16 and t["seed"].to_list()==list(range(202612280101,202612280117))
    assert (sum(t[k] for k in "w0 w1 w23 w4 h0 h1 h23 h4 already pending".split())==t["n"]).all()
    return t
def shares(t):
    n=t["n"]-t["pending"]-t["already"]
    z=t["w0"]/n
    one=t["w1"]/n
    many=(t["w23"]+t["w4"])/n
    return [z,one,many,z+one+many]
for r0 in sorted(o["rule"].unique()):
    for clock in ["long","short","depth"]:
        a,b=[band(r0,i,clock) for i in (0,1)]
        print(r0,clock,"pending",a["pending"].sum(),b["pending"].sum())
        for label,x,y in zip(["zero","one","multiple","waiting"],shares(a),shares(b)):
            print(label,round(x.mean()*100,3),round(y.mean()*100,3),stats(((y-x)*100).to_list()))
s,l=[shares(band(focal,i)) for i in (0,1)]
print("Repeated share", (l[2]-s[2]).mean()/(l[3]-s[3]).mean())
print("Single share", (l[1]-s[1]).mean()/(l[3]-s[3]).mean())"""),
md("""Only 1.03% of the 43.80-point increase came from repeated missed turns. The prediction was at least half. One miss supplied 94.8%. At the shorter deadline the zero and single terms are similar. Depth 25 counts only cells reaching it after enrolment and by the stop, with 15.90% pending in the large focal window. None of those clocks describes permanent abandonment.

### Did the same squares stay at one?
This follow-up uses the same trajectories after inspecting the marginal counts. For a cell still waiting at both deadlines with one miss at each, no eligible approach occurred between them. Count departures from all four neighbours in those 7,340,032 moves. The comparison word lacks 100 cells per start in the intersection."""),
code("""fig,ax=plt.subplots(1,2,figsize=(9,3.6))
for i,(x,y,c) in enumerate(zip(s[:3],l[:3],["#426487","#b84c1b","#38776a"])):
    d=(y-x)*100
    ax[0].barh(i,d.mean(),xerr=d.std(),color=c,capsize=3)
ax[0].set(yticks=[0,1,2],yticklabels=["None","One","Two or more"],xlabel="Change in share of all cells (points)",title="Misses among cells still waiting")
ax[0].axvline(0,color="0.3",lw=.75)
for i in (0,1):
    t=j.filter((pl.col("rule")==focal)&(pl.col("band")==i)).sort("seed")
    a,b=band(focal,i,"short"),band(focal,i)
    assert t["seed"].equals(b["seed"]) and t["both"].min()>=100
    print("Band",i,"both",t["both"].sum(),"quiet",t["quiet"].sum())
    for key,x in [("both / long",t["both"]/b["w1"]), ("quiet / both",t["quiet"]/t["both"]),
                  ("median delay",t["twice_median"]/2), ("returned / short",t["returned"]/a["w1"])]:
        print(key,stats(x.to_list()))
    y=t["returned"]/a["w1"]*100
    if i==0: before=y
for x,y in zip(before,y):
    ax[1].plot([0,1],[x,y],"o-",ms=3,color="#296496",alpha=.65)
ax[1].set(xticks=[0,1],xticklabels=["Small","Large"],xlim=(-.2,1.2),ylim=(0,100),ylabel="Returned by the later deadline (%)",title="One miss at the early deadline")
fig.tight_layout()
plt.show()"""),
md("""Left shows means and between-start sample SD for RLLLRRLRRRLR. Right connects the two bands within a start. In the larger band 93.43% of long one-miss cells were already waiting with one miss at the short deadline. Of the intersection 91.73% had no adjacent departure in the interval. Every large-band start had a median delay of three moves to that miss. The intersection is selected on future absence. To learn whether such an early turn predicts an absence, enrol at the turn itself and retain prompt returns.""")
])

book.cells.extend([
md("""## Can the turn predict the ending?
We originally selected long waits. Now start at every second departure in the same two area bands, and record the next three turns. LLL and RRR return on move three. Among cells still waiting at that point, LLR and RRL missed, LRR and RLL got equally far (two lattice steps) without an opportunity, and alternating turns took the ant four steps away. Include all later returns.

The first panel trains on 202612280101–116 and tests on 201–216. A separate check uses 301–316. Both use radius-two PatchedAnt, the same two rules and areas, a 2²³ deadline from second departure, and the original stop and guards. Compare squared probability error (Brier loss, lower is better) against forecasts based on area quartile, boundary membership and age since discovery. See README for frozen smoothing, support and the separate registrations bc065d8 and 0bc699c."""),
code("""first=read("turn_test")
second=read("suffix_test")
h=["LLR","RRL"]
d=["LRR","RLL"]
far=["LRL","RLR"]
def total(t,g,key):
    return sum(t[k+"_"+key] for k in g)
def prob(t,g,key="long"):
    return total(t,g,key)/total(t,g,"n")
def large(t):
    return t.filter((pl.col("rule")==focal)&(pl.col("band")==1)).sort("seed")
assert read("turn_weights").height==576 and read("suffix_weights").height==192
for panel in (first,second):
    assert panel.height==64 and (panel["status"]=="done").all()
    assert total(panel,h+d+far,"n").min()>=1000
a=large(first)
b=large(second)
for data,start in [(a,202612280201),(b,202612280301)]:
    assert data["seed"].to_list()==list(range(start,start+16))
    assert all(data[x+"_n"].min()>=100 for x in h+d+far)
for g in (d+far,d):
    print("Miss minus",g,"(points)",stats(((prob(a,h)-prob(a,g))*100).to_list()))
for t in (a,b):
    for k in ("miss","full"):
        print("Brier gain",k,stats((t["baseline"]-t[k]).to_list()))
for k in ("full","miss"):
    assert (b["baseline"]-b[k]-b[k+"_lr"]-b[k+"_other"]).abs().max()<1e-12
print("Suffix gain / full gain",(b["baseline"]-b["suffix"]).mean()/(b["baseline"]-b["full"]).mean())"""),
md("""In the larger focal window, an early miss increased the wait probability by just 0.64 points against all other open paths. Against the distance-two controls the difference went negative. Both registered margins failed. Adding the miss to a forecast already using other information improved Brier loss on all 16 starts. A small marginal contrast can hide information within groups.

The two rare triples ending LR had no overdue cells on this first test. We chose that suffix after seeing these results. Only the second test below checks the fresh prediction of zero exceptions."""),
code("""fig,axes=plt.subplots(1,2,figsize=(9.5,3.6),sharex=True,sharey=True)
order=["LLR","RLR","LRL","RLL","LRR","RRL"]
for ax,t,title in zip(axes,[a,b],["First test","Fresh suffix test"]):
    for j,key in enumerate(order):
        points=prob(t,[key])*100
        print(title,key,t[key+"_long"].sum(),"of",t[key+"_n"].sum(),stats(points.to_list()))
        ax.scatter(points.to_list(),[j+(i-7.5)*.027 for i in range(16)],s=12,color="#b84c1b" if key.endswith("LR") else "#296496",alpha=.62)
        ax.scatter(points.mean(),j,marker="D",color="#1c2934",s=23)
    ax.set(title=title,xlabel="Still waiting after 8,388,608 moves (%)",yticks=range(6),yticklabels=order,xlim=(-4,87))
    ax.grid(axis="x",alpha=.2)
axes[0].invert_yaxis()
fig.tight_layout()
plt.show()
w=read("turn_witness")
assert total(b,["LLR","RLR"],"long").sum()==w.height==2
for r0 in w.iter_rows(named=True):
    assert r0["third"]-r0["departure"]==r0["lag"]
    print(r0["seed"],r0["turns"],r0["misses"],"misses, late by",r0["lag"]-2**23)"""),
md("""Each dot is one start of RLLLRRLRRRLR in the large window. Diamonds are means. Orange marks endings in LR. On the fresh test two of 16,316 such cells missed the deadline, one for each triple. The sparse ant confirmed both. One missed two chances, the other had none. The suffix forecast recovered 49.82% of the full gain, just below the 50% threshold. Neither prediction passed. Comparable paths can have very different return times. Do the two rare sequences mark a particular stage of boundary growth? This observation cannot establish a guaranteed return, a causal effect or a growth law.""")
])


book.cells.extend([
md("""## Before the left turn
Freeze a 5×5 picture with the ant at its centre facing up. This is one move after departure two. The square underneath says L and the one to its left says R. We can therefore select both LLR and RLR without observing any future move. What do the remaining 23 colours tell us about a third arrival?

Training starts were 202612280201–216 and 301–316 on RLLLRRLRRRLR and 201–216 on RLRLLLLLLRLR. Test starts were 401–416 on each. Same patched radius, area bands and stop as above. All focal cases, one in 32 in enrolment order within each comparator band and start for scoring. Target 1 means still waiting at lag 2²⁰ from departure two. Lag 2¹⁶ is secondary. The longest horizon is reported as counts only. See registrations b55fd8d, b6f6e93 and 11bcde2 and the README for commands, settings and gates.

Each model sees first turn, area, age, time and boundary status (A). V adds which cells were visited. B adds the two colours ordering LR. Starting from B the variants see the remaining next turns T, the histogram Q, or colours in place C. Brier loss is the mean squared error of the predicted probability. Smaller is better."""),
code("""coverage=read("colour_test")
scores=read("colour_scores")
assert coverage.height==128 and (coverage["status"]=="done").all()
assert read("colour_train").height==192
print("Training gate failures",read("colour_manifest").filter(pl.col("digest")=="").select("rule","band","power").unique().rows())
print("All focal cells by deadline")
print(coverage.filter((pl.col("rule")==focal)&(pl.col("band")==1)).select("n","w64","w16","w20","w23").sum())
def colour_scores(h,band=1,group="all",word=focal):
    return scores.filter((pl.col("rule")==word)&(pl.col("band")==band)&(pl.col("power")==h)&(pl.col("group")==group)&(pl.col("n")>=100)).sort("seed")
def delta(t,k1,k2):
    d=t[k1]-t[k2]
    return round(d.mean(),8),round(d.std(),8),int((d>0).sum())
for w0 in sorted(scores["rule"].unique()):
    for band0 in (0,1):
        for h in (16,20):
            t=colour_scores(h,band0,word=w0)
            if t.height>=12:
                print(w0,band0,h,t.height,"B−C",delta(t,"B","C"),"Q−C",delta(t,"Q","C"))
t=colour_scores(20)
assert t["seed"].to_list()==list(range(202612280401,202612280417))
for k in ("C_low","C_high","B_low","B_high"):
    print(k,stats(t[k].to_list()))
for g in ("LLR","RLR"):
    sub=colour_scores(20,group=g)
    print(g,sub["n"].sum(),sub["late"].sum(),delta(sub,"B","C"))
local=read("colour_local")
for h in (16,20):
    q=colour_scores(h).join(local.filter(pl.col("power")==h),on=["seed","n","power"],validate="1:1")
    assert q.height==16
    print(h,"B minus each forecast, mean, sample SD, wins")
    for k in ["landing","inner","ring","T","Q","C"]:
        print(k,delta(q,"B",k))
    print("T minus C",delta(q,"T","C"))"""),
md("""On the primary panel C beat B on all starts but by .001783 on average, below the registered .002. The gain over colour counts was .001191, above .001. At the shorter deadline B minus C was .018247. Scores for T were close to C. The comparisons cannot establish equivalence. On the smaller focal window and large comparator at lag 2²⁰ there was no average improvement over B."""),
code("""fig,axes=plt.subplots(1,2,figsize=(9.4,3.7))
a=axes[0]
for j,k in enumerate(["Q","T","C"]):
    v=(t["B"]-t[k])*1000
    a.scatter(v,[j+(i-7.5)*.029 for i in range(16)],s=14,color="#256b8e",alpha=.65)
    a.scatter(v.mean(),j,s=28,color="#1c2934",marker="D")
a.axvline(0,color="0.5",lw=.8)
a.set(yticks=[0,1,2],yticklabels=["Counts","Turns","Colours"],ylim=(-.5,2.5),title="Gain over the two LR colours",xlabel="Reduction in Brier loss × 1,000")
a=axes[1]
for row in t.iter_rows(named=True):
    a.plot([0,1],[row["C_low"]*100,row["C_high"]*100],"o-",color="#b84c1b",ms=3,alpha=.55)
a.set(xlim=(-.2,1.2),xticks=[0,1],xticklabels=["Lowest fifth","Highest fifth"],ylim=(0,None),ylabel="Still waiting (%)",title="Risk groups from the full model",xlabel="Predicted chance of waiting")
fig.tight_layout()
plt.show()
re=read("colour_replay")
for h in (16,20):
    q=re.filter(pl.col("power")==h).sort("seed")
    assert (q["hit"]+q["exit"]+q["pending"]==q["n"]).all()
    assert (q["gain_hit"]+q["gain_exit"]+q["gain_pending"]-q["gain"]).abs().max()<1e-12
    assert (q["gain_quick"]+q["gain_later"]-q["gain"]).abs().max()<1e-12
    print(h, q["hit"].sum(), q["exit"].sum(), q["pending"].sum(), "exit share", q["gain_exit"].mean()/q["gain"].mean())"""),
md("""Left, one dot per start with the mean shown as a diamond. Right, within each start the highest and lowest fifths are selected using all the model inputs. The separation is not attributable to surrounding colours alone.

The local replay was designed after scoring. For 2,282 cases the recorded patch sufficed to reach the square again before leaving. On the remaining 13,049 cases the ant left first. These contributed 57.37% of the primary gain. The larger question is why the local instructions forecast later behaviour even after an exit. No intervention was made. The data cannot tell us whether the ant is about to continue a larger circuit or whether the patch merely marks its stage of growth.""")
])


book.cells.extend([
md("""## Can the first crossing replace the colours?

Take the large window again. Reuse the 28 December training starts. Hold back 202612290101 through 116 for each rule. Replay the rotated 5×5 from before L. The first outside tile gives both position and heading. Read no colours beyond the edge. Exclude a return inside or no decision by lag 64. Direct paths agreed for every test example.

We fit on exits. B knows timing, area, interior status, LLR or RLR, visited sites and the two LR colours. Give it heading (H), the precise exit (E), the other 23 colours (C), both colours and exit (CE), time to exit (D) or time and exit (ED). Compare squared probability error within each start. Predictions in the README precede fresh testing."""),
code("""runs = read('colour_exit_runs')
cross = read('colour_exit_scores')
tiles = read('colour_exit_tiles')
matched = read('colour_exit_matched')
assert runs.height==32 and set(runs['status'])=={'done'}
print(runs.group_by('rule').agg(pl.col('n','hit','exit','pending','surviving').sum()).sort('rule'))
for key,sample in cross.partition_by(['rule','group','power'],as_dict=True).items():
    assert sample.height==16 and sample['n'].min()>=100
    print(key,'cases, late',sample['n'].sum(),sample['late'].sum())
    pairs=['B-C','B-E','E-CE','C-CE']
    if key[1]=='exit':
        pairs.extend(['B0-C0','B-H','H-E','B-D','D-ED','E-ED'])
    for pair in pairs:
        a,b=pair.split('-')
        print(pair,stats(sample[a]-sample[b]))
    print('relative to B-C',[(sample[a]-sample[b]).mean()/(sample['B']-sample['C']).mean()
                             for a,b in [('B','E'),('E','CE')]])"""),
code("""# Descriptive pooling across starts. Report even very thin cells.
for word in sorted(tiles['rule'].unique()):
    print(word, 'first u v h n p(wait past 64) p(wait past 65536) p(wait past 1048576)')
    grid=(tiles.filter(pl.col('rule')==word).group_by('first','u','v','h')
          .agg(pl.col('n','w64','w16','w20').sum()).sort('first','u','v'))
    assert grid['n'].sum()==runs.filter(pl.col('rule')==word)['exit'].sum()
    for first,u,v,h,n,*counts in grid.rows():
        print(['LLR','RLR'][first],u,v,h,n,*(round(k/n,4) for k in counts))"""),
md("""At 1,048,576 moves, the exact crossing recovered just 4.06% of the colour gain and improved eight starts. The targets were 75% of the gain and at least twelve starts. Position added .000006 over heading, short of .0002. Colours after the crossing gained 106.7% of the original improvement, above the predicted ceiling of 25%. Ratios compare separately fitted models and can exceed one.

**Exploratory check after scoring**. Is the remaining gain visible between trips using the very same exit? Within each start group by turn triple and crossing, then add the exact exit lag. Centre each model's errors in each group. The average squared error splits into within-group variation and squared group means. A lone trip counts towards the denominator and contributes zero variation. This uses outcomes for accounting only."""),
code("""import numpy as np
primary=cross.filter((pl.col('rule')==focal)&(pl.col('power')==20))
for (group,timed),m in matched.partition_by(['group','timed'],as_dict=True).items():
    t=primary.filter(pl.col('group')==group).sort('seed')
    m=m.sort('seed')
    assert t['seed'].equals(m['seed'])
    for k in ('E','CE'):
        assert (m['within_'+k]+m['between_'+k]-t[k]).abs().max()<1e-12
    print(group,timed,m['singletons'].sum(),stats(m['within_E']-m['within_CE']))
fig,axes=plt.subplots(1,2,figsize=(10,3.4),sharey=True,layout='constrained')
for ax,h in zip(axes,[16,20]):
    r0=cross.filter((pl.col('rule')==focal)&(pl.col('power')==h)&(pl.col('group')=='exit'))
    ax.axvline(0,color='#8b979f',lw=1)
    for j,(a,b) in enumerate([('B','H'),('B','E'),('B','C'),('E','CE')]):
        values=(r0[a]-r0[b]).to_numpy()*1000
        col='#146f79' if j<2 else '#b54821'
        ax.scatter(values,j+np.linspace(-.19,.19,16),s=18,color=col,alpha=.6)
        ax.scatter(values.mean(),j,marker='D',s=60,color=col,edgecolor='white',zorder=3)
    ax.set_title(f'{2**h:,} moves',loc='left')
    ax.set_xlabel('Reduction in Brier loss × 1,000')
    ax.set_yticks(range(4),['Heading','Exact exit','Colours','Colours given exit'])
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(axis='y',length=0)
axes[0].invert_yaxis()
plt.show()"""),
md("""Each dot is one RLLLRRLRRRLR start. Diamonds show means. The horizontal scales differ. The first three comparisons add to B. The last adds colours to E. Greater savings lie to the right.

Even matching the exit time, the within-group advantage at the later deadline was positive on 14 starts. Among trips still waiting at 64 the count was 13. These are the same test starts used to suggest the check. The crossing is a poor summary here. The surrounding colours could predict the field outside, or matter when the ant comes back into the patch. Which happens first, a change in route outside or a consequential reread inside?""")
])

book.cells.extend([
md("""## How long until the ant first steps back inside?

Keep the same patch, even if the ant travels far away. Start on the first outside tile. The first step from it is parallel to the side, so two moves is the earliest re-entry. Stop on landing anywhere inside, before reading the tile. This makes the first outside leg special. During it, nothing inside the patch can directly steer the ant.

Train as for the exit forecasts. Use fresh seeds 202612290201 through 216 on each word. Predict the probability of still being outside at eight deadlines, with one fit per deadline. ED knows the baseline context, visited mask, two LR colours, precise crossing (including heading) and exit lag. CED adds the remaining colours from before L. Compare on the same trips. The primary forecast required a mean reduction of at least .001 in squared error on RLLLRRLRRRLR and wins on at least three quarters of starts. At 65,536 we predicted a positive mean with as many wins."""),
code("""entry=read('colour_entry_scores').with_columns(
    outside_rate=pl.col('outside')/pl.col('n'), target_rate=pl.col('target')/pl.col('n'),
    gain=pl.col('ED')-pl.col('CED'), within=pl.col('within_ED')-pl.col('within_CED'))
runs=read('colour_entry_runs')
print(runs.group_by('rule').agg(pl.col('n','hit','exits','pending').sum()).sort('rule'))
assert (entry['n']>=100).all() and (entry['outside']<=entry['target']).all()
for (word,seed),t in entry.partition_by(['rule','seed'],as_dict=True).items():
    t=t.sort('power')
    assert t['power'].to_list()==[1,2,4,6,8,12,16,20]
    assert t['outside'].is_sorted(descending=True) and t['target'].is_sorted(descending=True)
    assert t['n'].unique().item()==runs.filter((pl.col('rule')==word)&(pl.col('seed')==seed))['exits'].item()
for (word,k),t in entry.sort(['rule','power','seed']).partition_by(['rule','power'],as_dict=True).items():
    print(word,2**k,'outside',t['outside'].sum(),'target',t['target'].sum(),
          'gain and within (mean, SD, wins)',(stats(t['gain']),stats(t['within'])) if t['gain'].count() else 'low training support')
f=entry.filter(pl.col('rule')==focal)
overall=f.group_by('seed').agg(pl.col('gain','within').mean()).sort('seed')
assert f['gain'].count()==16*8
print('Eight horizons',stats(overall['gain']),stats(overall['within']))"""),
code("""q=f.group_by('power').agg(pl.col('outside_rate','target_rate','gain').mean(),
                         pl.col('gain').std().alias('sd')).sort('power')
ks=q['power'].to_numpy()
fig,axes=plt.subplots(1,2,figsize=(11,3.7),layout='constrained')
ax=axes[0]
for name,label,colour in [('target_rate','Still waiting for original square','#65518b'),
                          ('outside_rate','Still on first trip outside','#08746d')]:
    ax.plot(ks,q[name].to_numpy()*100,'o-',lw=2,ms=5,label=label,color=colour)
ax.set_ylim(-3,104)
ax.set_ylabel('Mean across starts (%)')
ax.set_title('Two different waits',loc='left')
ax.legend(frameon=False,fontsize=9)
ax=axes[1]
ax.axhline(0,lw=1,color='#849797')
ax.errorbar(ks,q['gain'].to_numpy()*1000,yerr=q['sd'].to_numpy()*1000,
            fmt='o-',color='#b44926',capsize=4,lw=1.7,ms=5)
ax.set_title('What the colours add',loc='left')
ax.set_ylabel('Brier loss reduction × 1,000')
for ax in axes:
    ax.set_xticks(ks,['2','4','16','64','256','4,096','65,536','1,048,576'],rotation=40,ha='right')
    ax.set_xlabel('Moves since first exit')
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
plt.show()"""),
md("""Both predictions passed. The left panel uses the same exit clock for two events. At the last deadline only 174 of the 1,481 pooled waits for the original square were still on the initial outside trip. The right panel shows the mean reduction from adding the 23 colours, with between-start sample SD. Points are separate forecasts. When late trips are rare, even a constant probability can have small squared error.

On RLRLLLLLLRLR the picture helped at 2 and 4 moves. At 16 through 256 moves the mean gain was negative. There were too few training positives to score longer horizons on that word.

**Exploratory check after scoring**. Could recognising the quickest turnarounds explain the long-deadline result? Refit on trips surviving 2 or 64 moves outside, keeping deadlines measured from exit."""),
code("""conditional=read('colour_entry_conditional')
for (cutoff,k),t in conditional.partition_by(['cutoff','power'],as_dict=True).items():
    assert t.height==16 and t['n'].min()>=100
    assert t['n'].sum()==f.filter(2**pl.col('power')==cutoff)['outside'].sum()
    assert t['late'].sum()==f.filter(pl.col('power')==k)['outside'].sum()
    print('past',cutoff,'deadline',2**k,t['n'].sum(),stats(t['ED']-t['CED']))"""),
md("""After 64 the gain at 65,536 was positive on eleven starts. Its mean rose, against the exploratory expectation, but varied widely. Evidence for timing among prolonged trips is weaker. No independent panel was used for this check.

Colours inside cannot directly change this leg once the ant exits. They may tell us about the surrounding field through the history of the walk. Which exterior tiles make the two-move returns predictable?""")
])

for i,c in enumerate(book.cells):
    c.id=f"exit-{i}"
NotebookClient(book,timeout=90,kernel_name="python3").execute(cwd=str(p))
for c in book.cells:
    c.metadata.pop("execution",None)
figures = [o for c in book.cells for o in c.get("outputs", []) if "image/png" in o.get("data", {})]
descriptions = [
    "Across six rules displacement times stay close to a ratio of one, while inward exits increase. Bars show between-start SD.",
    "The difference between depth and pooled shuffles varies widely on the focal rule and clusters near zero on the comparator.",
    "The shallow intervention recovers most of the edited effect. Absolute decline errors often fall with the two added turn counts.",
    "The mean right-turn gap rises from near zero at depth 1 to 12 points by depth 25. The contribution from the three-write split tracks the gap across 16 fresh starts.",
    "The third-write difference widens when time is equalised. Across a new panel the increase in cells with two total writes tracks the increase with fewer than three interior writes.",
    "The one-miss contribution dominates. In all sixteen starts fewer cells with one early miss returned by the later deadline in the larger band.",
]
descriptions.append("The two LR endings have much lower waiting fractions than the other four open turn triples in both large focal panels.")
descriptions.append("Colour positions and next instructions have similar gains. The highest risk fifth waits more often than the lowest on each test start.")
descriptions.append("The crossing improves predictions a little at 65,536 moves and barely at a million. Colours still help given the crossing at both deadlines.")
descriptions.append("The share still on the first trip outside drops faster than the share waiting for the original square. Adding colours helps most at two and four moves.")
for output, description in zip(figures, descriptions, strict=True):
    output.metadata.setdefault("image/png", {})["alt"] = description
nb.validate(book)
nb.write(book,p/"notebook.ipynb")
