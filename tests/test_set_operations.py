"""Tests for toolkit.set_operations.

Four kinds of tests are used:
    1. Example tests     -- small cases calculated by hand.
    2. Edge-case tests   -- empty sets, identical sets, duplicates...
    3. Oracle tests      -- compare against Python's built-in operators.
    4. Identity tests    -- check laws of set theory on many random sets.
"""

import random
import unittest

from toolkit.set_operations import (
    are_disjoint,
    are_equal,
    cartesian_product,
    difference,
    intersection,
    is_proper_subset,
    is_subset,
    is_superset,
    make_set,
    power_set,
    reverse_difference,
    symmetric_difference,
    union,
)

S = make_set
EMPTY = make_set()


def random_sets(count=200, seed=173):
    """Yield reproducible pairs of small random sets (fixed seed)."""
    rng = random.Random(seed)
    universe = list(range(8)) + ["a", "b", "c"]
    for _ in range(count):
        a = S(rng.sample(universe, rng.randint(0, 6)))
        b = S(rng.sample(universe, rng.randint(0, 6)))
        yield a, b


class TestMakeSet(unittest.TestCase):
    def test_duplicates_are_removed(self):
        self.assertEqual(S([1, 1, 2, 2, 2]), frozenset({1, 2}))
        self.assertEqual(len(S([1, 1, 2])), 2)

    def test_empty(self):
        self.assertEqual(S(), frozenset())

    def test_mixed_types(self):
        self.assertEqual(S([1, "a"]), frozenset({1, "a"}))


# ---------------------------------------------------------------------------
# 1. Operations that build a set
# ---------------------------------------------------------------------------

class TestUnion(unittest.TestCase):
    def test_example(self):
        self.assertEqual(union(S({1, 2, 3}), S({3, 4})), S({1, 2, 3, 4}))

    def test_with_empty(self):
        self.assertEqual(union(S({1, 2}), EMPTY), S({1, 2}))
        self.assertEqual(union(EMPTY, S({1, 2})), S({1, 2}))
        self.assertEqual(union(EMPTY, EMPTY), EMPTY)

    def test_with_itself(self):
        self.assertEqual(union(S({1, 2}), S({1, 2})), S({1, 2}))

    def test_returns_frozenset_and_does_not_modify_inputs(self):
        a, b = S({1}), S({2})
        result = union(a, b)
        self.assertIsInstance(result, frozenset)
        self.assertEqual(a, S({1}))
        self.assertEqual(b, S({2}))


class TestIntersection(unittest.TestCase):
    def test_example(self):
        self.assertEqual(intersection(S({1, 2, 3}), S({2, 3, 4})), S({2, 3}))

    def test_no_common_elements(self):
        self.assertEqual(intersection(S({1, 2}), S({3, 4})), EMPTY)

    def test_with_empty(self):
        self.assertEqual(intersection(S({1, 2}), EMPTY), EMPTY)
        self.assertEqual(intersection(EMPTY, EMPTY), EMPTY)


class TestDifference(unittest.TestCase):
    def test_example(self):
        self.assertEqual(difference(S({1, 2, 3}), S({2, 4})), S({1, 3}))

    def test_not_commutative(self):
        a, b = S({1, 2}), S({2, 3})
        self.assertEqual(difference(a, b), S({1}))
        self.assertEqual(difference(b, a), S({3}))

    def test_edge_cases(self):
        self.assertEqual(difference(S({1, 2}), EMPTY), S({1, 2}))
        self.assertEqual(difference(EMPTY, S({1, 2})), EMPTY)
        self.assertEqual(difference(S({1, 2}), S({1, 2})), EMPTY)


class TestReverseDifference(unittest.TestCase):
    def test_example(self):
        # B − A with A = {1, 2, 3}, B = {2, 4}
        self.assertEqual(reverse_difference(S({1, 2, 3}), S({2, 4})), S({4}))

    def test_equals_swapped_difference(self):
        for a, b in random_sets(50):
            self.assertEqual(reverse_difference(a, b), difference(b, a))

    def test_edge_cases(self):
        self.assertEqual(reverse_difference(S({1}), EMPTY), EMPTY)
        self.assertEqual(reverse_difference(EMPTY, S({1})), S({1}))


class TestSymmetricDifference(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            symmetric_difference(S({1, 2, 3}), S({3, 4})), S({1, 2, 4})
        )

    def test_identical_sets_give_empty(self):
        self.assertEqual(symmetric_difference(S({1, 2}), S({1, 2})), EMPTY)

    def test_with_empty(self):
        self.assertEqual(symmetric_difference(S({1, 2}), EMPTY), S({1, 2}))

    def test_commutative(self):
        for a, b in random_sets(50):
            self.assertEqual(
                symmetric_difference(a, b), symmetric_difference(b, a)
            )


class TestCartesianProduct(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            cartesian_product(S({1, 2}), S({"x", "y"})),
            S({(1, "x"), (1, "y"), (2, "x"), (2, "y")}),
        )

    def test_with_empty_set_is_empty(self):
        self.assertEqual(cartesian_product(S({1, 2}), EMPTY), EMPTY)
        self.assertEqual(cartesian_product(EMPTY, S({1, 2})), EMPTY)
        self.assertEqual(cartesian_product(EMPTY, EMPTY), EMPTY)

    def test_order_of_pairs_matters(self):
        a, b = S({1}), S({"x"})
        self.assertEqual(cartesian_product(a, b), S({(1, "x")}))
        self.assertEqual(cartesian_product(b, a), S({("x", 1)}))
        self.assertNotEqual(cartesian_product(a, b), cartesian_product(b, a))

    def test_set_with_itself(self):
        self.assertEqual(
            cartesian_product(S({0, 1}), S({0, 1})),
            S({(0, 0), (0, 1), (1, 0), (1, 1)}),
        )

    def test_size_law(self):
        # |A × B| = |A| · |B|
        for a, b in random_sets(100):
            self.assertEqual(len(cartesian_product(a, b)), len(a) * len(b))


class TestPowerSet(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            power_set(S({1, 2})),
            S({S(), S({1}), S({2}), S({1, 2})}),
        )

    def test_empty_set_has_one_subset(self):
        # 𝒫(∅) = {∅}: exactly ONE element, the empty set.
        result = power_set(EMPTY)
        self.assertEqual(result, S({EMPTY}))
        self.assertEqual(len(result), 1)

    def test_singleton(self):
        self.assertEqual(power_set(S({"a"})), S({EMPTY, S({"a"})}))

    def test_size_is_two_to_the_n(self):
        for n in range(0, 11):
            self.assertEqual(len(power_set(S(range(n)))), 2 ** n)

    def test_contains_empty_set_and_itself(self):
        a = S({1, 2, 3})
        p = power_set(a)
        self.assertIn(EMPTY, p)
        self.assertIn(a, p)

    def test_every_member_is_a_subset(self):
        a = S({1, 2, 3, "x"})
        for subset in power_set(a):
            self.assertTrue(is_subset(subset, a))


# ---------------------------------------------------------------------------
# 2. Relations (True / False)
# ---------------------------------------------------------------------------

class TestSubset(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(is_subset(S({1, 2}), S({1, 2, 3})))
        self.assertFalse(is_subset(S({1, 4}), S({1, 2, 3})))

    def test_every_set_is_a_subset_of_itself(self):
        self.assertTrue(is_subset(S({1, 2}), S({1, 2})))

    def test_empty_set_is_subset_of_everything(self):
        self.assertTrue(is_subset(EMPTY, S({1, 2})))
        self.assertTrue(is_subset(EMPTY, EMPTY))

    def test_nonempty_not_subset_of_empty(self):
        self.assertFalse(is_subset(S({1}), EMPTY))


class TestProperSubset(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(is_proper_subset(S({1}), S({1, 2})))
        self.assertFalse(is_proper_subset(S({1, 3}), S({1, 2})))

    def test_set_is_not_proper_subset_of_itself(self):
        self.assertFalse(is_proper_subset(S({1, 2}), S({1, 2})))

    def test_empty_set_cases(self):
        self.assertTrue(is_proper_subset(EMPTY, S({1})))
        self.assertFalse(is_proper_subset(EMPTY, EMPTY))


class TestSuperset(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(is_superset(S({1, 2, 3}), S({1, 2})))
        self.assertFalse(is_superset(S({1, 2}), S({1, 2, 3})))

    def test_edge_cases(self):
        self.assertTrue(is_superset(S({1}), EMPTY))
        self.assertTrue(is_superset(EMPTY, EMPTY))
        self.assertFalse(is_superset(EMPTY, S({1})))
        self.assertTrue(is_superset(S({1, 2}), S({1, 2})))


class TestEquality(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(are_equal(S({1, 2, 3}), S({3, 2, 1})))
        self.assertFalse(are_equal(S({1, 2}), S({1, 2, 3})))

    def test_duplicates_do_not_matter(self):
        self.assertTrue(are_equal(S([1, 1, 2]), S([2, 1])))

    def test_empty_sets(self):
        self.assertTrue(are_equal(EMPTY, EMPTY))
        self.assertFalse(are_equal(EMPTY, S({0})))

    def test_type_matters(self):
        # The integer 1 and the string "1" are different elements.
        self.assertFalse(are_equal(S({1}), S({"1"})))


class TestDisjoint(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(are_disjoint(S({1, 2}), S({3, 4})))
        self.assertFalse(are_disjoint(S({1, 2}), S({2, 3})))

    def test_empty_set_is_disjoint_from_everything(self):
        self.assertTrue(are_disjoint(EMPTY, S({1, 2})))
        self.assertTrue(are_disjoint(S({1, 2}), EMPTY))
        self.assertTrue(are_disjoint(EMPTY, EMPTY))

    def test_nonempty_set_not_disjoint_from_itself(self):
        self.assertFalse(are_disjoint(S({1}), S({1})))


# ---------------------------------------------------------------------------
# 3. Oracle tests: our implementation vs. Python's built-in operators
# ---------------------------------------------------------------------------

class TestAgainstBuiltinOperators(unittest.TestCase):
    """Two independent methods agreeing is strong evidence of correctness."""

    def test_all_operations(self):
        for a, b in random_sets():
            with self.subTest(a=a, b=b):
                self.assertEqual(union(a, b), a | b)
                self.assertEqual(intersection(a, b), a & b)
                self.assertEqual(difference(a, b), a - b)
                self.assertEqual(reverse_difference(a, b), b - a)
                self.assertEqual(symmetric_difference(a, b), a ^ b)
                self.assertEqual(is_subset(a, b), a <= b)
                self.assertEqual(is_proper_subset(a, b), a < b)
                self.assertEqual(is_superset(a, b), a >= b)
                self.assertEqual(are_equal(a, b), a == b)
                self.assertEqual(are_disjoint(a, b), a.isdisjoint(b))


# ---------------------------------------------------------------------------
# 4. Identity tests: the code obeys the laws of set theory
# ---------------------------------------------------------------------------

class TestSetTheoryLaws(unittest.TestCase):
    def test_laws(self):
        for a, b in random_sets():
            with self.subTest(a=a, b=b):
                # Commutative laws
                self.assertEqual(union(a, b), union(b, a))
                self.assertEqual(intersection(a, b), intersection(b, a))
                # A △ B = (A ∪ B) − (A ∩ B)
                self.assertEqual(
                    symmetric_difference(a, b),
                    difference(union(a, b), intersection(a, b)),
                )
                # Absorption: A ∪ (A ∩ B) = A
                self.assertEqual(union(a, intersection(a, b)), a)
                # A − B = A ∩ (A − B)  and  (A − B) ∩ B = ∅
                self.assertTrue(are_disjoint(difference(a, b), b))
                # Inclusion–exclusion: |A ∪ B| = |A| + |B| − |A ∩ B|
                self.assertEqual(
                    len(union(a, b)),
                    len(a) + len(b) - len(intersection(a, b)),
                )
                # A ∩ B ⊆ A ⊆ A ∪ B
                self.assertTrue(is_subset(intersection(a, b), a))
                self.assertTrue(is_subset(a, union(a, b)))
                # Disjoint ⇔ intersection is empty
                self.assertEqual(
                    are_disjoint(a, b), intersection(a, b) == EMPTY
                )
                # A = B ⇔ A △ B = ∅
                self.assertEqual(
                    are_equal(a, b), symmetric_difference(a, b) == EMPTY
                )


if __name__ == "__main__":
    unittest.main()
