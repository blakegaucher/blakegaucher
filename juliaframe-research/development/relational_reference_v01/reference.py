"""Public, synthetic reference examples for Viewer--Viewed--View-site.

Written 2026-11-29 with ChatGPT/Codex assistance for Blake Gaucher.
Uses standard geometry and set restriction, not protected JuliaFrame anchors.
No hardware control, input images, network, or third-party implementation.
"""
from dataclasses import dataclass
from math import isfinite


def _vec(values, n):
    if len(values) != n or any(not isfinite(float(x)) for x in values):
        raise ValueError("Expected finite vector")
    return tuple(float(x) for x in values)


def mv(a, x):
    return tuple(sum(row[j] * x[j] for j in range(3)) for row in a)


def transpose(a):
    return tuple(zip(*a))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def rotation(a):
    if len(a) != 3:
        raise ValueError("Expected three rows")
    a = tuple(_vec(row, 3) for row in a)
    gram = mm(a, transpose(a))
    if any(abs(gram[i][j] - (i == j)) > 1e-9
           for i in range(3) for j in range(3)):
        raise ValueError("Rotation must preserve lengths")
    det = sum(a[0][i] * (a[1][(i+1)%3] * a[2][(i+2)%3]
                         - a[1][(i+2)%3] * a[2][(i+1)%3]) for i in range(3))
    if abs(det - 1) > 1e-9:
        raise ValueError("Expected proper rotation, not a reflection")
    return a


IDENTITY = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))


@dataclass(frozen=True)
class Viewer:
    center: tuple
    world_to_camera: tuple = IDENTITY


@dataclass(frozen=True)
class Viewed:
    point: tuple


@dataclass(frozen=True)
class ViewSite:
    fx: float
    fy: float
    cx: float
    cy: float


def project(viewer, viewed, site):
    """Standard distortion-free pinhole example, in declared pixel units."""
    c, x = _vec(viewer.center, 3), _vec(viewed.point, 3)
    r = rotation(viewer.world_to_camera)
    fx, fy, cx, cy = _vec((site.fx, site.fy, site.cx, site.cy), 4)
    if fx <= 0 or fy <= 0:
        raise ValueError("Focal lengths must be positive")
    q = mv(r, tuple(a-b for a, b in zip(x, c)))
    if q[2] <= 1e-12:
        raise ValueError("Point has no valid forward projection")
    return (fx*q[0]/q[2]+cx, fy*q[1]/q[2]+cy)


def restrict(candidates, constraint):
    """Epistemic set restriction; empty output records a contradiction."""
    return frozenset(x for x in candidates if constraint(x))


def scalar_example(viewer, viewed, site):
    """Deliberately simple declared task, not a universal physical law."""
    return site * (viewed - viewer)


def cnc_displacement(tool_position_mm, target_work_units,
                     work_rotation, work_origin_mm, mm_per_work_unit):
    """Offline geometric displacement only. Does not generate motion/G-code."""
    tool = _vec(tool_position_mm, 3)
    point = _vec(target_work_units, 3)
    origin = _vec(work_origin_mm, 3)
    q = rotation(work_rotation)
    scale = float(mm_per_work_unit)
    if not isfinite(scale) or scale <= 0:
        raise ValueError("Explicit positive unit conversion required")
    target = mv(q, tuple(scale*x for x in point))
    return tuple(t+b-v for t, b, v in zip(target, origin, tool))
