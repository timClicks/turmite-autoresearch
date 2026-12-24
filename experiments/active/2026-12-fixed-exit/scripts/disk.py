"""Post hoc tests of how much information is in the paired sites."""
import csv
import math
from statistics import mean, median, stdev
from analyze import P, save, split


def evaluate(obs, mult, disk):
    n = len(obs)
    paired = [abs(x/y-1) for x,y in zip(mult,obs,strict=True)]
    fixed = [abs(disk/y-1) for y in obs]
    other = [mean(abs(x/y-1) for j,x in enumerate(mult) if i != j)
             for i,y in enumerate(obs)]
    return dict(n=n, factor=disk, disk_med=median(fixed), disk=mean(fixed),
                paired=mean(paired), other=mean(other),
                disk_sd=stdev(fixed), paired_sd=stdev(paired), other_sd=stdev(other),
                wins=mean(paired)<min(mean(fixed),mean(other)) if n>=12 else None)


def scores():
    radius = math.sqrt(49152*math.sqrt(2)/math.pi)
    disk = (2*radius-80)/(radius-80)
    with (P/"results/follow.csv").open() as file:
        groups = split(csv.DictReader(file),lambda r:r["rule"])
    for rule, rows in groups.items():
        use = [r for r in rows if r["ok"]=="1" and r["mult"]]
        yield dict(rule=rule, **evaluate([float(r["observed"]) for r in use],
                                        [float(r["mult"]) for r in use],disk))


test = evaluate([3]*16,[3]*16,3)
assert test["paired"] == test["other"] == test["disk"] == 0
assert evaluate([2,4]*8,[2,4]*8,3)["wins"]
save("disk.csv",scores())
