"""Analytic fixtures, invariance properties and limiting counterexamples.

Passing these tests checks the examples, not empirical JuliaFrame advantage.
"""
import cmath
import itertools
import math
import random
import unittest
from reference import (Viewer, Viewed, ViewSite, IDENTITY, project, mm, mv,
                       transpose, restrict, scalar_example, cnc_displacement)
from quantum_contrast import reduced_qubit, pure_cut_diagnostic


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, -s, 0.), (s, c, 0.), (0., 0., 1.))


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, 0., s), (0., 1., 0.), (-s, 0., c))


class ProjectionTests(unittest.TestCase):
    def setUp(self):
        self.site = ViewSite(800, 600, 320, 240)
        self.v = Viewer((0, 0, 0))
        self.o = Viewed((2, 4, 10))

    def near(self, x, y):
        for a, b in zip(x, y):
            self.assertAlmostEqual(a, b, places=8)

    def test_known_analytic_projection(self):
        self.near(project(self.v, self.o, self.site), (480, 480))

    def test_translated_and_rotated_camera_fixture(self):
        self.near(project(Viewer((1, -2, 1), rz(math.pi/2)),
                          Viewed((3, 1, 6)), self.site), (-160, 480))

    def test_common_world_reexpression_preserves_pixels(self):
        rng = random.Random(20261129)
        for _ in range(120):
            q = mm(rz(rng.uniform(-3, 3)), ry(rng.uniform(-3, 3)))
            b = tuple(rng.uniform(-10, 10) for _ in range(3))
            x = tuple(a+t for a, t in zip(mv(q, self.o.point), b))
            c = b
            self.near(project(Viewer(c, transpose(q)), Viewed(x), self.site), (480, 480))

    def test_viewer_change_changes_output(self):
        self.near(project(Viewer((1, 0, 0)), self.o, self.site), (400, 480))

    def test_viewed_change_changes_output(self):
        self.near(project(self.v, Viewed((3, 4, 10)), self.site), (560, 480))

    def test_site_change_changes_output(self):
        self.near(project(self.v, self.o, ViewSite(1600, 600, 320, 240)), (640, 480))

    def test_uniform_display_resize(self):
        for k in (.5, 1.5, 3):
            self.near(project(self.v, self.o, ViewSite(800*k, 600*k, 320*k, 240*k)),
                      (480*k, 480*k))

    def test_no_forward_point_is_rejected(self):
        for z in (0., -1.):
            with self.assertRaises(ValueError):
                project(self.v, Viewed((1, 2, z)), self.site)

    def test_invalid_calibration_and_local_stretch_are_rejected(self):
        for site in (ViewSite(0, 600, 320, 240), ViewSite(float('nan'), 600, 320, 240)):
            with self.assertRaises(ValueError):
                project(self.v, self.o, site)
        with self.assertRaises(ValueError):
            project(Viewer((0, 0, 0), ((2, 0, 0), (0, 1, 0), (0, 0, 1))), self.o, self.site)

    def test_ray_depth_ambiguity_is_a_counterexample(self):
        self.near(project(self.v, self.o, self.site),
                  project(self.v, Viewed((4, 8, 20)), self.site))
        self.assertNotEqual(self.o.point, (4, 8, 20))


class UnknownAndBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.candidates = frozenset(itertools.product((0, 1), (0, 1), (-1, 1)))

    def test_resolving_viewed_reduces_candidates(self):
        c = restrict(self.candidates, lambda t: t[1] == 1)
        self.assertEqual(len(c), 4)
        self.assertTrue(c <= self.candidates)

    def test_constraint_order_agrees(self):
        a = lambda t: t[0] == 0
        b = lambda t: t[2] == 1
        self.assertEqual(restrict(restrict(self.candidates, a), b),
                         restrict(restrict(self.candidates, b), a))

    def test_inconsistent_constraints_stay_empty(self):
        c = restrict(restrict(self.candidates, lambda t: t[0] == 0), lambda t: t[0] == 1)
        self.assertEqual(c, frozenset())

    def test_unknown_assignment_does_not_modify_existing_tuple(self):
        known = (0, 1, 1)
        c = restrict(self.candidates, lambda t: t == known)
        self.assertEqual(c, frozenset([known]))

    def test_missing_viewer_is_ambiguous_for_declared_task(self):
        self.assertEqual({scalar_example(v, 1, 1) for v in (0, 1)}, {0, 1})

    def test_missing_viewed_is_ambiguous_for_declared_task(self):
        self.assertEqual({scalar_example(0, o, 1) for o in (0, 1)}, {0, 1})

    def test_missing_site_is_ambiguous_for_declared_task(self):
        self.assertEqual({scalar_example(0, 1, s) for s in (-1, 1)}, {-1, 1})

    def test_three_role_names_alone_do_not_determine_application(self):
        triple = (0, 1, 1)
        self.assertNotEqual(scalar_example(*triple), triple[2]*(triple[1]-triple[0])+1)

    def test_constant_task_is_counterexample_to_universal_minimality(self):
        self.assertEqual({0 for triple in self.candidates}, {0})
        self.assertGreater(len(self.candidates), 1)


class CNCTests(unittest.TestCase):
    def near(self, x, y):
        for a, b in zip(x, y):
            self.assertAlmostEqual(a, b, places=8)

    def test_work_offset_rotation_and_tool_fixture(self):
        self.near(cnc_displacement((90, 200, 5), (10, 0, 5), rz(math.pi/2), (100, 200, 0), 1),
                  (10, 10, 0))

    def test_inches_and_millimetres_agree_when_declared(self):
        a = cnc_displacement((0, 0, 0), (1, 2, 0), IDENTITY, (0, 0, 0), 25.4)
        b = cnc_displacement((0, 0, 0), (25.4, 50.8, 0), IDENTITY, (0, 0, 0), 1)
        self.near(a, b)

    def test_unit_mismatch_is_measurable_counterexample(self):
        a = cnc_displacement((0, 0, 0), (1, 0, 0), IDENTITY, (0, 0, 0), 1)
        b = cnc_displacement((0, 0, 0), (1, 0, 0), IDENTITY, (0, 0, 0), 25.4)
        self.assertNotEqual(a, b)

    def test_common_origin_shift_leaves_displacement_unchanged(self):
        a = cnc_displacement((2, 3, 4), (5, 6, 7), IDENTITY, (10, 20, 30), 1)
        b = cnc_displacement((102, -17, 11), (5, 6, 7), IDENTITY, (110, 0, 37), 1)
        self.near(a, b)

    def test_rotated_machine_frame_covaries_displacement(self):
        q = rz(.77)
        p, o, target = (2, 3, 4), (10, 20, 30), (5, 6, 7)
        a = cnc_displacement(p, target, IDENTITY, o, 1)
        b = cnc_displacement(mv(q, p), target, q, mv(q, o), 1)
        self.near(b, mv(q, a))

    def test_invalid_units_and_stretch_rejected(self):
        for scale in (0, -1, float('inf')):
            with self.assertRaises(ValueError):
                cnc_displacement((0, 0, 0), (1, 0, 0), IDENTITY, (0, 0, 0), scale)
        with self.assertRaises(ValueError):
            cnc_displacement((0, 0, 0), (1, 0, 0),
                             ((2, 0, 0), (0, 1, 0), (0, 0, 1)), (0, 0, 0), 1)


class QuantumContrastTests(unittest.TestCase):
    def setUp(self):
        self.product = (1, 0, 0, 0, 0, 0, 0, 0)
        self.ghz = (1/math.sqrt(2), 0, 0, 0, 0, 0, 0, 1/math.sqrt(2))
        self.w = (0, 1/math.sqrt(3), 1/math.sqrt(3), 0, 1/math.sqrt(3), 0, 0, 0)

    def test_three_factor_product_has_zero_diagnostic(self):
        self.assertAlmostEqual(pure_cut_diagnostic(self.product), 0)

    def test_ghz_has_maximal_example_diagnostic(self):
        self.assertAlmostEqual(pure_cut_diagnostic(self.ghz), 1)

    def test_w_differs_from_ghz_and_is_positive(self):
        self.assertAlmostEqual(pure_cut_diagnostic(self.w), 8/9)

    def test_bell_pair_with_separable_third_party_is_zero(self):
        bell = (1/math.sqrt(2), 0, 0, 0, 0, 0, 1/math.sqrt(2), 0)
        self.assertAlmostEqual(pure_cut_diagnostic(bell), 0)
        self.assertAlmostEqual(reduced_qubit(bell, 2)[0][0].real, 1)

    def test_global_phase_invariance(self):
        for state in (self.ghz, self.w, self.product):
            phased = tuple(z*cmath.exp(.812j) for z in state)
            self.assertAlmostEqual(pure_cut_diagnostic(state), pure_cut_diagnostic(phased))

    def test_local_hadamard_invariance(self):
        for state in (self.ghz, self.w):
            transformed = [0j]*8
            for i in range(8):
                j = i ^ 4
                transformed[i] = (state[i]+state[j]) / math.sqrt(2) if i < 4 else (state[j]-state[i]) / math.sqrt(2)
            self.assertAlmostEqual(pure_cut_diagnostic(state), pure_cut_diagnostic(transformed))

    def test_invalid_norm_and_zero_vector_rejected(self):
        for state in [(0,)*8, (1, 1, 0, 0, 0, 0, 0, 0)]:
            with self.assertRaises(ValueError):
                pure_cut_diagnostic(state)

    def test_mixed_density_matrix_is_outside_domain(self):
        mixed = [[(1/8 if i == j else 0) for j in range(8)] for i in range(8)]
        with self.assertRaises(ValueError):
            pure_cut_diagnostic(mixed)

    def test_nonfinite_amplitude_rejected(self):
        with self.assertRaises(ValueError):
            pure_cut_diagnostic((float('nan'), 0, 0, 0, 0, 0, 0, 0))


if __name__ == '__main__':
    unittest.main(verbosity=2)
