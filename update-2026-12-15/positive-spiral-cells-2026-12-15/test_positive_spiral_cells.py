import unittest
from fractions import Fraction
from positive_spiral_cells import *

class TestCells(unittest.TestCase):
    def test_top_cell(self):
        c = classify_gr2(canonical_point(6, "top"))
        self.assertTrue(c.is_top); self.assertEqual(c.dimension, 8)  # 2n-4
        self.assertEqual(len(c.positive), 15)

    def test_nested_boundaries(self):
        top = classify_gr2(canonical_point(6, "top"))
        m1 = classify_gr2(canonical_point(6, "merge1"))
        m2 = classify_gr2(canonical_point(6, "merge2"))
        deep = classify_gr2(canonical_point(6, "deep"))
        self.assertEqual((m1.dimension, m2.dimension), (7, 6))
        self.assertTrue(in_closure_pattern(m1, top))
        self.assertTrue(in_closure_pattern(m2, m1))
        self.assertTrue(in_closure_pattern(deep, m1))
        self.assertIn((1, 2), m1.zero)

    def test_zero_and_antipodal(self):
        z = classify_gr2(canonical_point(6, "zero"))
        a = classify_gr2(canonical_point(6, "antipodal"))
        self.assertEqual(z.zero_columns, (2,)); self.assertEqual(z.dimension, 6)
        self.assertIn((0, 5), a.zero); self.assertEqual(a.dimension, 7)

    def test_negative_and_rank_rejected(self):
        with self.assertRaises(ValueError):
            classify_gr2([(1,0),(1,2),(1,1),(1,3)])  # p12 < 0
        with self.assertRaises(ValueError):
            classify_gr2([(1,0),(2,0),(3,0)])

    def test_plucker_relation_exact(self):
        for kind in ["top","merge1","merge2","zero","deep","antipodal"]:
            cols = canonical_point(6, kind)
            for quad in [(0,1,2,3),(0,2,4,5),(1,2,3,5)]:
                self.assertEqual(plucker_relation_residual(cols, *quad), Fraction(0))

    def test_gl2_invariance(self):
        cols = canonical_point(6, "merge1")
        # GL(2) row operation with positive determinant keeps the cell
        moved = [(2*x + y, x + 3*y) for x, y in cols]
        self.assertEqual(classify_gr2(cols).signature, classify_gr2(moved).signature)

    def test_replacement_inherits_everything(self):
        s = PositiveSpirals()
        q = s.add_glyph("physics", "ym", "g1", {"x": 1}, canonical_point(6, "deep"), level=5)
        r = s.replace(q)
        self.assertNotEqual(q.qudit_id, r.qudit_id)
        for f in ["spiral","thread","turn","glyph","cell_signature","boundary","level"]:
            self.assertEqual(getattr(q, f), getattr(r, f))
        self.assertIs(q.hub, r.hub); self.assertEqual(s.unlinked_interval, 0)
        self.assertEqual(s.hub.execution_steps, 0)

    def test_cross_link_only_at_shared_boundary(self):
        s = PositiveSpirals()
        a = s.add_glyph("physics", "t", "a", {}, canonical_point(6, "top"))
        b = s.add_glyph("harness", "t", "b", {}, canonical_point(6, "top"))
        with self.assertRaises(ValueError):
            s.cross_link(a, b)  # top cells: no boundary, no leak
        c = s.add_glyph("physics", "t", "c", {}, canonical_point(6, "merge1"))
        d = s.add_glyph("harness", "t", "d", {}, canonical_point(6, "merge2"))
        link = s.cross_link(c, d)
        self.assertIn([1, 2], link["shared_boundary"])

    def test_benchmark_audit(self):
        out = benchmark(per_spiral=120)
        a = out["audit"]
        self.assertEqual(a["glyphs"], 960)
        self.assertEqual((a["loss"], a["drops"], a["leaks"], a["unlinked_interval"]), (0,0,0,0))
        self.assertEqual(a["cross_links"], 2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
