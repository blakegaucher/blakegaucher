# Worked checks for What can a change of view prove?

**Blake Gaucher · Ancient Immortal Art · 18 December 2026**  
[Read the equations and assumptions](../theories/2026-12-18-what-a-view-can-prove.md)

Run this Markdown file with Python 3.9 or newer from the root of the profile repository. The examples use only the standard library and synthetic or analytically specified inputs. The prompts include imports and definitions. The number of prompts has no statistical interpretation.

```sh
python3 -m doctest -v juliaframe-research/verification/2026-12-18-worked-checks.md

```

### 1. Rotation and uniform scale versus reflection

Fit the segment endpoints. Compare the withheld point with a separate construction that doubles both coordinates and rotates through a right angle.

```pycon
>>> from math import cos, sin, pi, isclose, radians, dist
>>> from itertools import product
>>> from fractions import Fraction as F
>>> a, b, c = 0j, 4+0j, 1+2j
>>> A, B = 10+3j, 10+11j
>>> q = (c-a)/(b-a)
>>> q, A + q*(B-A), A + q.conjugate()*(B-A)
((0.25+0.5j), (6+5j), (14+5j))
>>> (10-2*c.imag, 3+2*c.real)
(6.0, 5.0)
>>> (A+q*(B-A)) == A+2j*c
True

```

### 2. Closed error intervals

```pycon
>>> def pixels(move):
...     return tuple(320+800*(x-move)/z for x,z in [(2,10),(4,20)])
>>> pixels(0), pixels(0.25), pixels(1)
((480.0, 480.0), (460.0, 470.0), (400.0, 440.0))
>>> def compatible(move, reading, error):
...     return tuple(abs(reading-u)<=error for u in pixels(move))
>>> compatible(.25,465,5), compatible(1,420,5), compatible(1,400,5)
((True, True), (False, False), (True, False))
>>> tuple(abs(x-y)>10 for x,y in map(pixels,[0.24,0.25,0.26]))
(False, False, True)
>>> max(abs(e1-e2) for e1,e2 in product([-5,5], repeat=2))
10

```

### 3. Filtering possibilities

```pycon
>>> def intersect(*bounds):
...     lo, hi = max(x for x,y in bounds), min(y for x,y in bounds)
...     return (lo,hi) if lo<=hi else ()
>>> intersect((2,6),(5,8)), intersect((2,6),(5,8),(7,9))
((5, 6), ())
>>> intersect((2,6),(5,8),(5,8)), intersect((1,2),(2,3))
((5, 6), (2, 2))

```

### 4. Mirror geometry

```pycon
>>> def reflect(x,y):
...     return 4-x, y
>>> reflect(5,4), reflect(*reflect(5,4)), reflect(2,17)
((-1, 4), (5, 4), (2, 17))

```

### 5. Shadow position and brightness

```pycon
>>> def shadows(lamp):
...     return [lamp+6*(x-lamp)/z for x,z in ((1,2),(2,4))]
>>> shadows(0), shadows(1)
([3.0, 3.0], [1.0, 2.5])
>>> [round(max(0,cos(radians(t))),6) for t in (0,60,120)]
[1.0, 0.5, 0]

```

### 6. Detection and base rates

```pycon
>>> p, sensitivity, false_alarm = F(10,1000), F(9,10), F(99,990)
>>> sensitivity*p/(sensitivity*p+false_alarm*(1-p)) == F(9,108) == F(1,12)
True

```

### 7. Crossing paths

```pycon
>>> def states(t):
...     return (sin(t),sin(t)*cos(t),cos(t),cos(2*t))
>>> dist(states(0), (0,0,1,1)) < 1e-12 and dist(states(pi), (0,0,-1,1)) < 1e-12
True

```

### 8. Directional tests

The 360 midpoints below enumerate equal one-degree bins. With the boundaries used here, no midpoint is exactly on a tolerance boundary. The ten-draw expression assumes independent uniform angles.

```pycon
>>> def off_axis(angle):
...     return abs((angle+22.5)%45-22.5)
>>> h = F(sum(off_axis(k+.5)<=5 for k in range(360)),360)
>>> h, round(100*float(1-(1-h)**10),1)
(Fraction(2, 9), 91.9)
>>> from cmath import exp
>>> def moment(angles):
...     z = sum(exp(8j*radians(t)) for t in angles)/len(angles)
...     return round(abs(z),8), round(z.real,8)
>>> angles = [0,45,90,135]
>>> moment(angles), moment([t+22.5 for t in angles]), moment([0]*4)
((1.0, 1.0), (1.0, -1.0), (1.0, 1.0))

```

### 9. Shape and scale

```pycon
>>> all(isclose((1/r)*(2*pi*r),2*pi) for r in (2,6))
True
>>> 2*1.5**3, 2+3*1
(6.75, 5)

```

### 10. Two strings at the same frequency

```pycon
>>> def mode(n, length, speed):
...     return n*speed/(2*length), n-1
>>> mode(2,1,100), mode(1,.5,100), mode(2,1,200)
((100.0, 1), (100.0, 0), (200.0, 1))

```

### 11. Three-way interaction coefficient

```pycon
>>> def beta(f):
...     return sum(a*b*c*f(a,b,c) for a,b,c in product([-1,1],repeat=3))/8
>>> beta(lambda a,b,c: a+b+c), beta(lambda a,b,c: a*b*c)
(0.0, 1.0)

```

### 12. Signed distance gain

```pycon
>>> def gain(b, prediction, target):
...     return dist(b,target)-dist(prediction,target)
>>> gain((3,4),(0,2),(0,0)), gain((0,2),(3,4),(0,0))
(3.0, -3.0)

```

These checks test the arithmetic and the stated examples. The [historical withheld-segment results](2026-11-29-prediction-audit.md) remain separate. No photographs, concealed surfaces, participant files or competition inputs are read. ChatGPT assisted with these illustrative calculations and verification.
