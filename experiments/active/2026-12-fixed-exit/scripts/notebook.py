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
print('Evidence aed33a1e5df215803335971158dec15f92ff5259')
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
for i,c in enumerate(book.cells):
    c.id=f"exit-{i}"
NotebookClient(book,timeout=90,kernel_name="python3").execute(cwd=str(p))
for c in book.cells:
    c.metadata.pop("execution",None)
nb.validate(book)
nb.write(book,p/"notebook.ipynb")
