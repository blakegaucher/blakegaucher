"""Standard pure-three-qubit illustration; not the 2026 paper's new monotones.

This diagnostic illustrates why three named roles do not establish entanglement.
It is not a proposed new quantum theory or a general mixed-state criterion.
"""
from math import isfinite


def normalized_pure_state(amplitudes):
    if len(amplitudes) != 8:
        raise ValueError("Expected a pure three-qubit vector of length eight")
    try:
        state = tuple(complex(x) for x in amplitudes)
    except (TypeError, ValueError) as exc:
        raise ValueError("Expected amplitudes, not a density matrix") from exc
    if any(not isfinite(z.real) or not isfinite(z.imag) for z in state):
        raise ValueError("Nonfinite amplitude")
    norm = sum(abs(z)**2 for z in state)
    if abs(norm-1) > 1e-10:
        raise ValueError("Input must be normalized")
    return state


def reduced_qubit(amplitudes, party):
    a = normalized_pure_state(amplitudes)
    if party not in (0, 1, 2):
        raise ValueError("Party must be 0, 1, or 2")
    shift = 2-party
    rho = [[0j, 0j], [0j, 0j]]
    for i in range(8):
        for j in range(8):
            if (i & ~(1 << shift)) == (j & ~(1 << shift)):
                rho[(i >> shift) & 1][(j >> shift) & 1] += a[i]*a[j].conjugate()
    return tuple(tuple(row) for row in rho)


def pure_cut_diagnostic(amplitudes):
    """4 min(det rho_i). Positive iff all pure 1|2 cuts are entangled,
    in exact arithmetic. Finite-precision results near zero need tolerance.
    No LO/LOCC monotonicity or subadditivity theorem is asserted here.
    """
    determinants = []
    for i in range(3):
        rho = reduced_qubit(amplitudes, i)
        d = rho[0][0]*rho[1][1]-rho[0][1]*rho[1][0]
        if abs(d.imag) > 1e-10 or d.real < -1e-10:
            raise ArithmeticError("Numerically inconsistent reduction")
        determinants.append(max(0., d.real))
    return 4*min(determinants)
