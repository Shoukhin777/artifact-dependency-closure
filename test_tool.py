# Created and owned by Shoukhin.
import unittest
from tool import audit
def c(i,*deps):return dict(id=i,depends=list(deps))
def run(*items,roots=None):return audit(dict(roots=["a"] if roots is None else roots,components=list(items)))
class Tests(unittest.TestCase):
    def test_transitive(self):
        r=run(c("a","b"),c("b","c"),c("c"),c("d"))
        self.assertTrue(r["passed"]);self.assertEqual(r["known_edge_order"],["c","b","a"]);self.assertEqual(r["unused"],["d"])
    def test_missing(self):
        r=run(c("a","b"));self.assertFalse(r["passed"]);self.assertEqual(r["missing_dependencies"],[{"component":"a","dependency":"b"}])
    def test_missing_root(self):self.assertEqual(run(c("b"))["missing_roots"],["a"])
    def test_cycle(self):
        r=run(c("a","b"),c("b","c"),c("c","b"));self.assertEqual(r["cycle_blocked"],["a","b","c"])
    def test_self_cycle(self):self.assertEqual(run(c("a","a"))["cycle_blocked"],["a"])
    def test_unused_bad(self):self.assertTrue(run(c("a"),c("b","unknown"))["passed"])
    def test_diamond(self):
        r=run(c("a","b","c"),c("b","d"),c("c","d"),c("d"));self.assertEqual(r["known_edge_order"],["d","b","c","a"])
    def test_deep(self):
        items=[c(str(i),str(i+1)) for i in range(1500)]+[c("1500")]
        self.assertEqual(len(run(*items,roots=["0"])["reachable"]),1501)
    def test_invalid(self):
        for items in ([c("a"),c("a")],[c("a","b","b")],[c("")]):
            with self.assertRaises(ValueError):run(*items)
        with self.assertRaises(ValueError):run(c("a"),roots=[])
