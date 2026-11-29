# One mark, two possible depths

**November 29, 2026.** Blake Gaucher’s Viewer–Viewed–View-site framework, applied to a constructed camera example. ChatGPT/Codex prepared the numerical example and checks. The pinhole projection and stereo disparity relation are established geometry. [Blake’s original wording](../../theories/2026-11-29-owner-clarification-supplement.md) · [OpenCV’s stereo geometry tutorial](https://docs.opencv.org/4.13.0/dd/d53/tutorial_py_depthmap.html)

Imagine one stationary mark. There are two proposed locations for it. **Viewer** is the camera pose. **Viewed** is the mark at whichever location it occupies. **View-site** fixes the calibration and pixel conventions. The camera initially looks along the positive depth axis. For the second view, slide the camera one scene unit to the right. Keep its orientation and calibration fixed.

| Candidate location (scene units) | Pixel in first view | Pixel in second view | Leftward shift |
| --- | --- | --- | --- |
| Nearer mark at (2, 4, 10) | (480, 480) | (400, 480) | 80 pixels |
| Farther mark at (4, 8, 20) | (480, 480) | (440, 480) | 40 pixels |

The first view fits both locations. The second separates them because the nearer mark shifts more. For these parallel views the leftward shift in pixels is $d=f_x B/Z$, where $f_x=800$ pixels, $B=1$ scene unit is the camera displacement, and $Z$ is depth in the same scene units. This assumes the same mark is identified in each view. Calibration error, camera rotation or a mistaken correspondence would change the interpretation.

**How precise must the second reading be?** A horizontal reading of 400 pixels with an error allowance of ±5 fits only the nearer candidate. A reading of 420 with an allowance of ±20 fits both, including the endpoints. A reading of 420 with an allowance of ±5 fits neither. In the last case, report the mismatch and revisit the candidates or assumptions. Choosing the nearer-looking answer would hide the result.

## Reproduce the example

From the repository root, run the following in a terminal with Python 3. The command checks the displayed outputs against the published reference implementation. A mismatch is reported as a failure.

```sh
cd juliaframe-research/development/relational_reference_v01
python3 -m doctest -v two-views.md
```

```pycon
>>> from reference import Viewer, Viewed, ViewSite, project
>>> site = ViewSite(fx=800, fy=600, cx=320, cy=240)
>>> candidates = {"near": Viewed((2, 4, 10)), "far": Viewed((4, 8, 20))}
>>> def pixels(camera_x):
...     camera = Viewer((camera_x, 0, 0))
...     return {name: project(camera, point, site) for name, point in candidates.items()}
>>> first = pixels(0)
>>> second = pixels(1)
>>> first
{'near': (480.0, 480.0), 'far': (480.0, 480.0)}
>>> second
{'near': (400.0, 480.0), 'far': (440.0, 480.0)}
>>> {name: first[name][0] - second[name][0] for name in candidates}
{'near': 80.0, 'far': 40.0}
>>> def compatible(horizontal_reading, allowance):
...     return sorted(name for name, (x, _) in second.items() if abs(x - horizontal_reading) <= allowance)
>>> compatible(400, 5)
['near']
>>> compatible(420, 20)
['far', 'near']
>>> compatible(420, 5)
[]

```

These readings are illustrative inputs. No camera measurements or participant data were collected. The calculation demonstrates how a declared change of viewer can resolve ambiguity under specified conditions. Whether naming the three roles helps another person make more accurate predictions remains an open empirical question.

Independent readers are welcome to share the tested commit, Python version and any differing output in writing. [Reference suite](README.md) · [Repository issues](https://github.com/blakegaucher/blakegaucher/issues)
