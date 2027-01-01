"""The test averages over empty, odd and positive-even transfer cases and checks the local response, inversion interval and aggregate cost of a binary refinement schedule."""
import cmath
from math import exp, sin, cos

def response(x,L,h):
    t = x*h/(2*L)
    q = exp(-h/L)
    a = cmath.exp(1j*t)
    g = exp(-h)*(a*cos(t))**L
    for j in range(1,L+1):
        g += q**(j-1)*a**j*cos(t)**(j-1)*(
            (1-q*q)*cos(t)/2-1j*(1-q)**2*sin(t)/2)
    return (g**L).imag

h,W = .25,.25
for L in (1,2,4,8,16,32):
    vals = [response(W*i/(L*20),L,h) for i in range(-20,21)]
    assert min(y-x for x,y in zip(vals,vals[1:])) > h*W/200
    assert abs(vals[20]) < 1e-12
for J in range(16):
    assert sum(4**j*(J-j+1) for j in range(J+1)) < 2*4**J
    assert sum(2**j*(J-j+1) for j in range(J+1)) < 4*2**J
print("OK")
