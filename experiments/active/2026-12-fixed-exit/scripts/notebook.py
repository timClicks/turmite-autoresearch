"""Build and execute the research notebook against committed evidence."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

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
print('Evidence 1b98467ef50a670b65b372315c8acf599f420d5c')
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
for i,c in enumerate(book.cells):
    c.id=f"exit-{i}"
NotebookClient(book,timeout=90,kernel_name="python3").execute(cwd=str(p))
for c in book.cells:
    c.metadata.pop("execution",None)
nb.write(book,p/"notebook.ipynb")
