# Created and owned by Shoukhin.
import unittest
from decimal import Decimal
from tool import calculate
def outages(*pairs):
    return [dict(start=a,end=b) for a,b in pairs]
class Tests(unittest.TestCase):
    def test_union(self):
        r=calculate(0,1000,95,outages((100,130),(120,140),(200,210)))
        self.assertEqual(r["downtime_seconds"],50)
        self.assertTrue(r["slo_met"])
        self.assertEqual(Decimal(r["remaining_budget_seconds"]),0)
    def test_clip(self):
        r=calculate(100,200,90,outages((50,110),(190,210),(1,10),(201,220)))
        self.assertEqual(r["merged_outages"],[[100,110],[190,200]])
        self.assertFalse(r["slo_met"])
    def test_adjacent(self):
        self.assertEqual(calculate(0,100,90,outages((10,15),(15,20)))["merged_outages"],[[10,20]])
    def test_perfect(self):
        self.assertTrue(calculate(0,100,100,[])["slo_met"])
        self.assertFalse(calculate(0,100,100,outages((0,1)))["slo_met"])
    def test_fractional(self):
        r=calculate(0,1000,"99.99",outages((10,11)))
        self.assertEqual(Decimal(r["error_budget_seconds"]),Decimal("0.1"))
        self.assertFalse(r["slo_met"])
    def test_all_down(self):
        r=calculate(0,100,0,outages((0,100)))
        self.assertTrue(r["slo_met"])
        self.assertEqual(Decimal(r["availability_percent"]),0)
    def test_invalid(self):
        for args in [(0,0,99,[]),(0,100,True,[]),(0,100,101,[]),(0,100,"NaN",[]),(0,100,"99.0000000000001",[]),(0,100,99,outages((20,20))),(0,100,99,None)]:
            with self.assertRaises(ValueError): calculate(*args)
