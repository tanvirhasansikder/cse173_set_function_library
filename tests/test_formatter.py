"""Tests for toolkit.formatter."""

import unittest

from toolkit.formatter import (
    explain,
    format_element,
    format_mapping,
    format_power_set,
    format_set,
    format_set_preview,
    sorted_elements,
)
from toolkit.functions import Function
from toolkit.set_operations import cartesian_product, power_set


class TestFormatSet(unittest.TestCase):
    def test_sorted_output(self):
        self.assertEqual(format_set(frozenset({3, 1, 2})), "{1, 2, 3}")

    def test_empty_set_symbol(self):
        self.assertEqual(format_set(frozenset()), "∅")

    def test_numbers_before_words(self):
        self.assertEqual(format_set(frozenset({"b", 2, "a", 1})),
                         "{1, 2, a, b}")

    def test_negative_numbers_sort_numerically(self):
        self.assertEqual(format_set(frozenset({10, -2, 3})), "{-2, 3, 10}")

    def test_pairs(self):
        product = cartesian_product(frozenset({2, 1}), frozenset({"y", "x"}))
        self.assertEqual(format_set(product),
                         "{(1, x), (1, y), (2, x), (2, y)}")

    def test_nested_sets(self):
        self.assertEqual(format_element(frozenset({frozenset(), 1})),
                         "{1, ∅}")

    def test_output_is_deterministic(self):
        s = frozenset({"pear", 5, "apple", -1, 0})
        self.assertEqual({format_set(s) for _ in range(20)},
                         {"{-1, 0, 5, apple, pear}"})


class TestFormatSetPreview(unittest.TestCase):
    def test_small_set_is_shown_in_full(self):
        s = frozenset({3, 1, 2})
        self.assertEqual(format_set_preview(s, 3), format_set(s))
        self.assertEqual(format_set_preview(s, 10), "{1, 2, 3}")

    def test_large_set_is_truncated_in_sorted_order(self):
        self.assertEqual(format_set_preview(frozenset(range(10)), 3),
                         "{0, 1, 2, ...}")

    def test_empty_set(self):
        self.assertEqual(format_set_preview(frozenset(), 5), "∅")

    def test_pairs_preview(self):
        product = cartesian_product(frozenset({1, 2}), frozenset({"x", "y"}))
        self.assertEqual(format_set_preview(product, 2), "{(1, x), (1, y), ...}")


class TestFormatPowerSet(unittest.TestCase):
    def test_textbook_order(self):
        lines = format_power_set(power_set(frozenset({1, 2, 3})))
        self.assertEqual(lines, [
            "∅", "{1}", "{2}", "{3}",
            "{1, 2}", "{1, 3}", "{2, 3}", "{1, 2, 3}",
        ])

    def test_power_set_of_empty(self):
        self.assertEqual(format_power_set(power_set(frozenset())), ["∅"])

    def test_sorted_elements_mixed(self):
        mixed = [frozenset({1}), (1, 2), "a", 3]
        self.assertEqual(sorted_elements(mixed),
                         [3, "a", (1, 2), frozenset({1})])


class TestFormatMapping(unittest.TestCase):
    def test_mapping_lines(self):
        f = Function({2, 1}, {"a", "b"}, [(2, "b"), (1, "a")])
        self.assertEqual(format_mapping(f), ["f(1) = a", "f(2) = b"])


class TestExplanations(unittest.TestCase):
    def text(self, f, result):
        return "\n".join(explain(f, result))

    def test_injective_counterexample(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "b"), (3, "a")])
        text = self.text(f, f.is_injective())
        self.assertIn("NOT injective", text)
        self.assertIn("f(1) = f(3) = a, but 1 ≠ 3", text)
        self.assertIn("Pigeonhole", text)

    def test_three_way_collision(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "a"), (3, "a")])
        text = self.text(f, f.is_injective())
        self.assertIn("f(1) = f(2) = f(3) = a, but 1, 2, 3 are all different",
                      text)

    def test_injective_true(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        self.assertIn("IS injective", self.text(f, f.is_injective()))

    def test_vacuous_injective(self):
        f = Function(set(), {"a"}, [])
        self.assertIn("Vacuously", self.text(f, f.is_injective()))

    def test_surjective_false(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        text = self.text(f, f.is_surjective())
        self.assertIn("NOT surjective", text)
        self.assertIn("B − f(A) = {c}", text)
        self.assertIn("f(A) = {a, b} ≠ B = {a, b, c}", text)
        self.assertIn("Pigeonhole", text)

    def test_surjective_true(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "b"), (3, "a")])
        text = self.text(f, f.is_surjective())
        self.assertIn("IS surjective", text)
        self.assertIn("f(A) = {a, b} = B", text)

    def test_bijective_true(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "b"), (2, "a")])
        text = self.text(f, f.is_bijective())
        self.assertIn("IS bijective", text)
        self.assertIn("|A| = |B| = 2", text)

    # --- Regression tests for audit finding M1 ---------------------------

    def test_empty_function_explanations_are_consistent(self):
        f = Function(set(), set(), [])
        self.assertIn("Vacuously", self.text(f, f.is_injective()))
        self.assertIn("Vacuously true: the codomain is empty",
                      self.text(f, f.is_surjective()))
        self.assertIn("empty function", self.text(f, f.is_bijective()))

    def test_no_vacuous_note_for_ordinary_functions(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "b"), (2, "a")])
        for result in f.classify():
            self.assertNotIn("Vacuously", self.text(f, result))
        self.assertNotIn("empty function", self.text(f, f.is_bijective()))

    def test_bijective_false_names_both_reasons(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "a"), (2, "a")])
        text = self.text(f, f.is_bijective())
        self.assertIn("not injective and not surjective", text)

    def test_bijective_false_one_reason(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        text = self.text(f, f.is_bijective())
        self.assertIn("because it is not surjective.", text)
        self.assertNotIn("not injective", text)


if __name__ == "__main__":
    unittest.main()
