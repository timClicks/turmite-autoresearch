from pathlib import Path
import sys
p = Path(__file__).resolve()
sys.path.insert(0, str(p.parents[4]/"experiments/_lib"))
import lawmod
lawmod.PRIMES[11] = 3  # resolve 11-torsion in length-11 clocks
sys.argv = ["lawmod.py", *(p.parents[1]/"rules.txt").read_text().split(), "--family", "F2"]
raise SystemExit(lawmod.main())
