"""Тесты для калькулятора."""
import unittest
from calculator import calculate, run


class TestCalculate(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_sub(self):
        self.assertEqual(calculate(10, "-", 4), 6)

    def test_mul(self):
        self.assertEqual(calculate(3, "*", 3), 9)

    def test_div(self):
        self.assertEqual(calculate(10, "/", 4), 2.5)

    def test_power(self):
        self.assertEqual(calculate(2, "**", 10), 1024)

    def test_mod(self):
        self.assertEqual(calculate(10, "%", 3), 1)

    def test_div_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(1, "/", 0)

    def test_unknown_op(self):
        with self.assertRaises(ValueError):
            calculate(1, "@", 2)

    def test_run_expression_with_spaces(self):
        self.assertEqual(run("7 + 3"), 10)

    def test_run_negative_first(self):
        self.assertEqual(run("-5 - 5"), -10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
