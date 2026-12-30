#!/usr/bin/env python3
"""Finite checks of swap sensing. Run with Python 3 and NumPy."""
from itertools import product
import numpy as np

I = np.eye(2)
X = I[::-1]
swap = np.eye(4)[[0, 2, 1, 3]]
anti = (np.eye(4) - swap) / 2
encode = np.kron(I, np.eye(4) - anti) + np.kron(X, anti)
check = np.testing.assert_allclose


def physical_slot(theta, odd):
    phase = np.diag([np.exp(-1j * theta), (-1)**odd * np.exp(1j * theta)])
    out = encode @ np.kron(phase, np.eye(4)) @ encode[:, :4]
    ideal = np.cos(theta) * np.eye(4) - 1j * np.sin(theta) * swap
    check(out[4:], 0, atol=1e-14)  # physical sensor returned to zero
    check(out[:4], swap @ ideal if odd else ideal, atol=1e-14)
    # Relative to vacuum. Coordinates are bus |10> and new register |01>.
    return out[np.ix_([2, 1], [2, 1])] / out[0, 0]


def enumerate_cycle(k, h, omega):
    u = h / k
    theta = omega * u / 2
    q, c = np.exp(-u), np.cos(theta)
    odd = (1 - q*q) / 2
    slots = [physical_slot(theta, s) for s in (0, 1)]
    mass = correct = bus_only = 0
    # j=0 means no timestamp in the window. Otherwise use the first mark.
    for j in range(k + 1):
        for tail in product((0, 1), repeat=k-j+1 if j else 0):
            parity = (0,) * (j-1) + tail if j else (0,) * k
            prob = q**k
            expected = (np.exp(1j * theta) * c)**k
            if j:
                # Even at the marked slot means a positive even count.
                prob = q**(j-1) * (odd if tail[0] else (1-q)**2 / 2)
                prob *= np.prod([odd if s else 1-odd for s in tail[1:]])
                expected = np.exp(1j*j*theta) * c**(j-1)
                expected *= c if tail[0] else -1j * np.sin(theta)
            amplitudes = np.eye(k+1, dtype=complex)[0]
            for i, s in enumerate(parity, 1):
                amplitudes[[0, i]] = slots[s] @ amplitudes[[0, i]]
            check(np.linalg.norm(amplitudes), 1, atol=1e-14)
            check(amplitudes[j], expected, atol=1e-14)
            mass += prob
            correct += prob * amplitudes[j]
            bus_only += prob * amplitudes[0]
    check(mass, 1, atol=1e-14)
    return correct, bus_only


def main():
    k, h = 5, 0.5
    u = h / k
    q = np.exp(-u)
    # Condition on the first hit at time t in a live slot, then integrate.
    nodes, weights = np.polynomial.legendre.leggauss(16)
    t = u * (nodes + 1) / 2
    p = (1 + np.exp(-2*(u-t))) / 2
    # For logical + at zero, vacuum on discarded qubits has likelihood
    # 1 given odd parity and 1/2 given even parity.
    posterior = p / (p + (1-p)/2)
    assert np.all((p < posterior) & (posterior < 1))
    odd, even = (u/2 * np.dot(weights, np.exp(-t)*r) for r in (p, 1-p))
    check([odd, even], [(1-q*q)/2, (1-q)**2/2], atol=1e-14)
    v, wrong = enumerate_cycle(k, h, 0)
    check(v, 1 - (1-q**k)*(1-q)/2, atol=1e-14)
    check(wrong, (1-odd)**k, atol=1e-14)
    assert wrong.real < v.real < 1
    j = np.arange(1, k+1)
    slope = (h*q**k + u*np.sum(q**(j-1)*(j*odd-even))) / 2
    enumerate_cycle(k, h, 1.37)
    step = 1e-5
    diff = enumerate_cycle(k, h, step)[0] - enumerate_cycle(k, h, -step)[0]
    check(diff/(2*step), 1j*slope, rtol=1e-10, atol=1e-12)
    print(f"K={k} h={h} contrast={v.real:.9f} slope={slope:.9f} "
          f"bus-only contrast={wrong.real:.9f}")


if __name__ == "__main__":
    main()
