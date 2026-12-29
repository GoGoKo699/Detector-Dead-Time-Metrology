#!/usr/bin/env python3
"""Exact zero-frequency transfer of equatorial coherence and its slope."""
from math import exp, expm1
import numpy as np

def one(T, wrong=False):
    # Active without a hit, active after a hit, and parked.
    a = T ** (-.25)
    u = .5/T
    r = exp(-u)
    o = -expm1(-2*u)/2
    e = 1-r-o
    A = np.array([[r,0,0], [e-a*a*o,1-o-a*a*o,0],
                  [(-1 if wrong else 1)*(1-a*a)*o,-(1-a*a)*o,1]])
    D = u*a*np.array([[r,0,0],[e-o,1-2*o,0],[0,0,0]])
    M = np.block([[A,np.zeros_like(A)],[D,A]])
    state = np.linalg.matrix_power(M,T)[:,0]
    return state.reshape(2,3) @ [1.,-1.,1.]

for T in [100,10000,1000000]:
    v,b = one(T)
    print(T, T*(1-v), b*T**.25, one(T,True)[0])
    assert 0 < T*(1-v) < .51 and b*T**.25 > .29
    assert one(T,True)[0] < .4
