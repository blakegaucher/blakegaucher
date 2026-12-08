"""Bounded synthetic checks, not physical or independent validation."""
from fractions import Fraction as F
from math import sin, cos, pi, isclose, sqrt
import json
checks=[]
def check(name, value, details):
    checks.append(dict(name=name, passed=bool(value), details=details))
def project(p):
    x,y,z=p
    return (F(x,z), F(y,z))
p=(2,3,5)
check('Uniform radial scale preserves pinhole projection',all(project(tuple(k*v for v in p))==project(p) for k in (1,2,3,10)),str(project(p)))
check('Different depths can share the same projection',project(p)==project((4,6,10)) and p[2]!=10,'Depth 5 vs 10, identical image coordinates')
# Lambertian plane: unit surface normal and unit illumination directions.
n=(0,0,1); lights=((0,0,1),(sqrt(3)/2,0,0.5),(1,0,0))
ints=[max(0,sum(a*b for a,b in zip(n,L))) for L in lights]
check('Fixed geometry, varying illumination',ints==[1,0.5,0],ints)
check('Lighting variation does not change ideal pinhole location',all(project(p)==(F(2,5),F(3,5)) for L in lights),'Fixed camera and point')
def r(t): return (sin(t),sin(2*t)/2)
def near(a,b): return all(isclose(x,y,abs_tol=1e-12) for x,y in zip(a,b))
check('Figure eight closes',near(r(0),r(2*pi)),[r(0),r(2*pi)])
check('Distinct parameter values share crossing',near(r(0),r(pi)),[r(0),r(pi)])
check('Different tangents at crossing',not near((cos(0),cos(0)),(cos(pi),cos(2*pi))),[[1,1],[-1,1]])
check('Horizontal extrema at quarter and three-quarter cycle',isclose(r(pi/2)[0],1) and isclose(r(3*pi/2)[0],-1) and abs(cos(pi/2))<1e-12 and abs(cos(3*pi/2))<1e-12,[r(pi/2),r(3*pi/2)])
# Distinct parameter values can share spatial coordinates but not the full (t,x,y) event.
check('Spatial recurrence does not imply time recurrence',near(r(0),r(pi)) and not isclose(0,pi,abs_tol=1e-12),'Different time coordinates even at a shared spatial location')
def brier(p,y): return sum((a-b)**2 for a,b in zip(p,y))/len(y)
check('Brier score perfect forecast',brier([1,0],[1,0])==0,0)
check('Brier score neutral forecast',brier([.5,.5],[1,0])==.25,.25)
check('Brier score incorrect certainty',brier([0,1],[1,0])==1,1)
print(json.dumps({'scope':'Synthetic mathematical checks; fixtures chosen by AI; no independent replication or empirical validation','passed':sum(c['passed'] for c in checks),'total':len(checks),'checks':checks},indent=2))
assert all(c['passed'] for c in checks)
