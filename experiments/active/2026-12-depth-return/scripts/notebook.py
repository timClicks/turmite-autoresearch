"""Execute a compact guide to the committed results."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

p=Path(__file__).resolve().parents[1]
book=nb.v4.new_notebook(metadata={"kernelspec":dict(name="python3",language="python",display_name="Python 3")})
md=nb.v4.new_markdown_cell
code=nb.v4.new_code_cell
book.cells=[
md("""# When does the extra time accumulate?
An interior excursion starts one step inside the visited boundary. Compare an ant with itself at two stages of growth. A long excursion lasts at least 4,096 steps. Depth counts lattice steps to the nearest boundary, including holes. The visited area bands are [16,384, 32,768) and [65,536, 131,072). See README.md for both registrations, the seed ranges and commands."""),
code("""from pathlib import Path
import hashlib, random
import polars as pl
random.seed(20261224)
root=next(x for x in [Path.cwd(),*Path.cwd().parents] if (x/'Cargo.toml').is_file())
r=root/'experiments/active/2026-12-depth-return/results'
print('Evidence 42b0064cbd87bde932d5712e485ab6b7dd0e11ab')
for f in sorted(r.glob('*.csv')):
    print(f.name,hashlib.sha256(f.read_bytes().replace(bytes([13,10]),bytes([10]))).hexdigest())
a=pl.read_csv(r/'rules.csv').filter((pl.col('cutoff')==4096)&(pl.col('width')==8))
print(a.select('rule','n','nc','P1','P2','P3'))"""),
md("""## The matching problem
Only one rule has six starts passing both count and overlap checks, and only four qualify for the crossing comparison. Neither reaches the five-rule gate. The follow-up instead counts where time was spent, including unique peaks, on 16 new starts per rule. Report means across starts. Ratios of time differences can exceed one when another layer loses time."""),
code("""b=pl.read_csv(r/'follow_rules.csv').filter(pl.col('gate')=='ok')
print(b.select('rule','n','cross','A','B','C'))
s=b.filter(pl.col('n')>=12)
print(s.select('rule','H0','H1',*[(pl.col(k)/pl.col('T')).round(3).alias(k) for k in ['d64','d96','d128','new']]))
print(b.select('rule','first','first_sd','final','final_sd'))"""),
md("""Five rules have sufficient long trips. Their mean peak rises by 29–55 cells. Depths 64 and above account for 63–89% of added time. Trips reaching depth 128 are important, yet the time actually spent there accounts for just 8–19% of the increase. At a higher 100-trip gate only one rule qualifies."""),
code("""import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,3.6))
for i,row in enumerate(b.iter_rows(named=True)):
    ax.plot([row['final'],row['first']],[i,i],color='0.75')
    for k,c,mark in [('first','#1965a7','o'),('final','#bc5318','s')]:
        ax.scatter(row[k],i,color=c,marker=mark,label=k if i==0 else None)
ax.axvline(1,color='0.45',ls=':')
ax.set_yticks(range(len(b)),b['rule'].to_list())
ax.set_xlabel('Large / small mean time left from depth 16, averaged over starts')
ax.legend(frameon=False)
fig.tight_layout()
plt.show()"""),
md("""## Why the two clocks disagree
After the first visit to depth 16 the ant can travel deeper. After the last visit there is only the final stretch home. The first interval increases on every rule, while the last stays near its original duration. These are different conditional samples of time along the same paths. Final exits and matched peaks select on the future. Repeated deep loops, geometry and local speed remain entangled. Next measure exits to either side of a fixed depth interval without conditioning on the eventual maximum.""")]
for i,c in enumerate(book.cells):
    c.id=f"depth-{i}"
NotebookClient(book,timeout=90,kernel_name="python3").execute(cwd=str(p))
for c in book.cells:
    c.metadata.pop("execution",None)
nb.write(book,p/"notebook.ipynb")
