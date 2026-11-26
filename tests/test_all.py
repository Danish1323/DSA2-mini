import random
import unittest

from src.brute_force import BruteForce
from src.prefix_sum import PrefixSum
from src.fenwick_tree import FenwickTree
from src.segment_tree import SegmentTree

ENGINES = [BruteForce, PrefixSum, FenwickTree, SegmentTree]


class TestRangeSumEngines(unittest.TestCase):
    def test_hand_worked_example(self):
        # Daily meter readings: [10, 20, 30, 40, 50]
        data = [10, 20, 30, 40, 50]
        for Engine in ENGINES:
            eng = Engine(data)
            self.assertEqual(eng.query(0, 4), 150)
            self.assertEqual(eng.query(1, 3), 90)
            self.assertEqual(eng.query(2, 2), 30)

            # Update index 2 from 30 -> 35
            eng.update(2, 35)
            self.assertEqual(eng.query(0, 4), 155)
            self.assertEqual(eng.query(1, 3), 95)

            # Update index 0 from 10 -> 0
            eng.update(0, 0)
            self.assertEqual(eng.query(0, 1), 20)

    def test_single_element(self):
        for Engine in ENGINES:
            eng = Engine([42])
            self.assertEqual(eng.query(0, 0), 42)
            eng.update(0, -7)
            self.assertEqual(eng.query(0, 0), -7)

    def test_empty_array(self):
        for Engine in ENGINES:
            eng = Engine([])
            with self.assertRaises(IndexError):
                eng.query(0, 0)
            with self.assertRaises(IndexError):
                eng.update(0, 10)

    def test_negative_values_and_repeated_updates(self):
        data = [-5, 10, -3, 0, 8, -2]
        for Engine in ENGINES:
            eng = Engine(data)
            self.assertEqual(eng.query(0, 5), 8)
            self.assertEqual(eng.query(0, 2), 2)

            # Repeated updates on same index
            eng.update(1, -10)
            eng.update(1, 25)
            eng.update(1, 5)
            self.assertEqual(eng.query(0, 2), -3)
            self.assertEqual(eng.query(0, 5), 3)

    def test_invalid_ranges(self):
        for Engine in ENGINES:
            eng = Engine([1, 2, 3])
            with self.assertRaises(IndexError):
                eng.query(-1, 2)
            with self.assertRaises(IndexError):
                eng.query(0, 3)
            with self.assertRaises(IndexError):
                eng.query(2, 1)
            with self.assertRaises(IndexError):
                eng.update(3, 5)

    def test_random_differential(self):
        # Compare PrefixSum, FenwickTree, SegmentTree against BruteForce
        random.seed(42)
        n = 100
        arr = [random.randint(-1000, 1000) for _ in range(n)]

        bf = BruteForce(arr)
        others = [PrefixSum(arr), FenwickTree(arr), SegmentTree(arr)]

        for _ in range(500):
            if random.random() < 0.4:
                idx = random.randint(0, n - 1)
                val = random.randint(-1000, 1000)
                bf.update(idx, val)
                for eng in others:
                    eng.update(idx, val)
            else:
                l = random.randint(0, n - 1)
                r = random.randint(l, n - 1)
                expected = bf.query(l, r)
                for eng in others:
                    self.assertEqual(eng.query(l, r), expected)


if __name__ == "__main__":
    unittest.main()
