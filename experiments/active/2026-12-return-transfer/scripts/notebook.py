"""Write and execute the evidence notebook from the repository root."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

p=Path(__file__).resolve().parents[1]
book=nb.v4.new_notebook(metadata={"kernelspec":dict(name="python3",language="python",display_name="Python 3")})
md=nb.v4.new_markdown_cell
code=nb.v4.new_code_cell
book.cells=[
md("""# Which trips break a return forecast?
The same ant rule is observed in bands starting at 131,072 and 524,288 visited sites. Compare completed interior trips on separate starts. We know the original aggregate failure. This reanalysis asks whether long trips become more common or take longer. The registration and commands are in README.md."""),
code("""from pathlib import Path
import hashlib, json, random
import polars as pl
random.seed(20261224)
root=next(x for x in [Path.cwd(),*Path.cwd().parents] if (x/'Cargo.toml').is_file())
r=root/'experiments/active/2026-12-return-transfer/results'
print('Evidence 8832f976d2fdf6b6a41a8503996990f765d34d72')
for f in sorted([*r.glob('*.csv'),r/'summary.json']):
    print(f.name,hashlib.sha256(f.read_bytes().replace(bytes([13,10]),bytes([10]))).hexdigest())
s=json.loads((r/'summary.json').read_text())
print('Archive digest',s['input_sha256'])"""),
md("""## Fix the clock, then move it
Write the trip mean as short steps per entry plus the long fraction times mean long duration. Split the product change at the midpoint of each factor. A duration win requires a positive contribution exceeding both other absolute contributions combined. Compare 4,096 steps on each side, then raise the target threshold fourfold and test whether frequency halves and duration quadruples within a factor 1.25."""),
code("""for g in ['all','stationary','drifting']:
    print(g,{k:round(s[g][k],4) for k in ['rules','fixed_win','fixed_pr','fixed_mr','control_win','move_win','move_p','move_m']})
a=s['all']
print('Duration ratio sensitivity',a['fixed_mr_range'])
print('Median absolute relative errors', {k:round(a['T_err_'+k],4) for k in ['M2','persist','double']})"""),
md("""Duration dominates on 45 of 46 rules, against nine in the same-size control. The moving prediction fails the 33-rule gate. Doubling the smaller-band mean passes the forecast gate on this previously studied panel. The sensitivity range resamples 12 families 2,000 times and has no guaranteed coverage."""),
code("""w=pl.read_csv(r/'weights.csv')
print(w.select('error','residual').mean())
print(w.filter(pl.col('rule')=='RLLRRLLLLLLL'))
print(pl.read_csv(r/'starts.csv').filter(pl.col('rule')=='RLLRRLLLLLLL'))"""),
md("""## Two different questions
The post hoc check compares a pooled target renewal estimate with an average over starts (error) and over steps (residual). Long windows dominate the second average. For the example the boundary fraction falls from 25.38% to 0.58% when weighted by time. This diagnostic uses target data and cannot serve as a forecast. Two rules missed the cap gate and two target starts escaped. The duration split cannot distinguish depth from residence time. Test both on new starts before interpreting the clock physically.""")]
for i,c in enumerate(book.cells):
    c.id=f"transfer-{i}"
NotebookClient(book,timeout=90,kernel_name="python3").execute(cwd=str(p))
for c in book.cells:
    c.metadata.pop("execution",None)
nb.write(book,p/"notebook.ipynb")
