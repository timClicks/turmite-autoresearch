"""Deterministic regression checks for original-ID bootstrap support."""
import numpy as np
from common import summary,resampled,contrast

h=np.repeat([5.,10.,20.],10)
a=dict(h=h,t=h*h,w=np.ones(30),L=np.full(30,100.),cens=np.zeros(30),id=np.arange(30))
s=summary(a)
b=resampled([s],np.array([0,0,0,0]))
assert np.all(b["bins"][:3,3]==10),"Resampling cannot create original departures"
assert np.all(b["bins"][:3,0]==40),"Probability mass must retain multiplicity"
assert not np.isfinite(contrast(b,b)["delta_nu"]),"Insufficient point support must remain missing"
parts=[s,s,s]
c=resampled(parts,np.array([0,1,2]))
assert np.isclose(contrast(c,c)["delta_nu"],0)
assert np.isclose(contrast(c,c)["c_ratio"],1)
print("PASS: duplicate clusters retain mass without inventing original-ID support; missing and identity contrasts checked")
