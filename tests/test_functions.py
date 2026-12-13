"""Tests for toolkit.functions."""

import itertools
import math
import unittest

from toolkit.exceptions import InvalidFunctionError, ToolkitError
from toolkit.functions import ClassificationResult, Function


def surjection_count(n, m):
    """Number of surjections from an n-set onto an m-set.

    Inclusion–exclusion:  Σ_{k=0}^{m} (−1)^k · C(m, k) · (m − k)^n
    """
    return sum(
        (-1) ** k * math.comb(m, k) * (m - k) ** n for k in range(m + 1)
    )


def all_functions(domain, codomain):
    """Generate every function from domain to codomain.

    There are |B|^|A| of them: each element of A independently chooses
    one of |B| outputs.
    """
    domain = sorted(domain)
    for outputs in itertools.product(sorted(codomain), repeat=len(domain)):
        yield Function(domain, codomain, list(zip(domain, outputs)))


# ---------------------------------------------------------------------------
# Validation: the four rules of the definition of a function
# ---------------------------------------------------------------------------

class TestValidation(unittest.TestCase):
    def test_valid_function_is_accepted(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "a"), (2, "b")])
        self.assertEqual(f(1), "a")
        self.assertEqual(f(2), "b")

    def test_input_outside_domain(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1, 2}, {"a"}, [(1, "a"), (2, "a"), (5, "a")])
        self.assertIn("input 5 is not in the domain", ctx.exception.problems)

    def test_output_outside_codomain(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, {"a"}, [(1, "z")])
        self.assertIn(
            "output z of f(1) is not in the codomain", ctx.exception.problems
        )

    def test_conflicting_mapping_is_not_well_defined(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, {"a", "b"}, [(1, "a"), (1, "b")])
        self.assertTrue(
            any("not well-defined" in p for p in ctx.exception.problems)
        )

    def test_missing_mapping_is_not_total(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1, 2, 3}, {"a"}, [(1, "a"), (2, "a")])
        self.assertIn("domain element 3 has no image", ctx.exception.problems)

    def test_repeated_identical_pair_is_allowed(self):
        f = Function({1}, {"a"}, [(1, "a"), (1, "a")])
        self.assertEqual(f(1), "a")
        self.assertEqual(f.pairs, frozenset({(1, "a")}))

    def test_duplicates_in_domain_and_codomain_are_ignored(self):
        f = Function([1, 1, 2], ["a", "a", "b"], [(1, "a"), (2, "b")])
        self.assertEqual(f.domain, frozenset({1, 2}))
        self.assertEqual(f.codomain, frozenset({"a", "b"}))

    def test_all_problems_are_reported_together(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1, 2}, {"a"}, [(1, "z"), (9, "a")])
        problems = ctx.exception.problems
        self.assertIn("output z of f(1) is not in the codomain", problems)
        self.assertIn("input 9 is not in the domain", problems)
        self.assertIn("domain element 2 has no image", problems)

    def test_nonempty_domain_to_empty_codomain_is_impossible(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, set(), [])
        self.assertTrue(
            any("empty codomain" in p for p in ctx.exception.problems)
        )

    def test_error_is_a_toolkit_error(self):
        # The CLI catches ToolkitError, so this relationship matters.
        with self.assertRaises(ToolkitError):
            Function({1}, {"a"}, [])

    def test_malformed_pair(self):
        with self.assertRaises(InvalidFunctionError):
            Function({1}, {"a"}, [(1, "a", "extra")])

    def test_calling_outside_domain(self):
        f = Function({1}, {"a"}, [(1, "a")])
        with self.assertRaises(InvalidFunctionError):
            f(2)

    # --- Regression tests for audit findings -----------------------------

    def test_three_way_conflict_is_one_message(self):
        # M2: used to produce two messages, "both a and b" and "both a and c".
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, {"a", "b", "c"}, [(1, "a"), (1, "b"), (1, "c")])
        self.assertEqual(
            ctx.exception.problems,
            ["f(1) is not well-defined: it is mapped to a, b and c"],
        )

    def test_two_way_conflict_wording(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, {"a", "b"}, [(1, "a"), (1, "b"), (1, "a")])
        self.assertEqual(
            ctx.exception.problems,
            ["f(1) is not well-defined: it is mapped to both a and b"],
        )

    def test_empty_codomain_gives_a_single_message(self):
        # M3: "domain element 1 has no image" used to repeat the point.
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1, 2}, set(), [])
        self.assertEqual(len(ctx.exception.problems), 1)
        self.assertIn("empty codomain", ctx.exception.problems[0])

    def test_empty_codomain_still_reports_typed_mistakes(self):
        with self.assertRaises(InvalidFunctionError) as ctx:
            Function({1}, set(), [(1, "a"), (5, "b")])
        problems = ctx.exception.problems
        self.assertIn("output a of f(1) is not in the codomain", problems)
        self.assertIn("input 5 is not in the domain", problems)
        self.assertFalse(any("has no image" in p for p in problems))

    def test_domain_and_codomain_are_read_only(self):
        # M7: reassigning f.domain used to break the validated state.
        f = Function({1}, {"a"}, [(1, "a")])
        with self.assertRaises(AttributeError):
            f.domain = frozenset({1, 2})
        with self.assertRaises(AttributeError):
            f.codomain = frozenset()
        self.assertEqual(f.domain, frozenset({1}))
        self.assertEqual(f.image(), frozenset({"a"}))


class TestImageAndPreimages(unittest.TestCase):
    def test_image(self):
        f = Function({1, 2, 3}, {"a", "b", "c"}, [(1, "a"), (2, "a"), (3, "b")])
        self.assertEqual(f.image(), frozenset({"a", "b"}))

    def test_preimages(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "a"), (3, "b")])
        self.assertEqual(
            f.preimages(),
            {"a": frozenset({1, 2}), "b": frozenset({3})},
        )

    def test_image_is_subset_of_codomain(self):
        for f in all_functions({1, 2, 3}, {"x", "y"}):
            self.assertTrue(f.image() <= f.codomain)


# ---------------------------------------------------------------------------
# Classification: the four textbook cases
# ---------------------------------------------------------------------------

class TestClassificationCases(unittest.TestCase):
    def test_injective_not_surjective(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        inj, surj, bij = f.classify()
        self.assertTrue(inj)
        self.assertFalse(surj)
        self.assertFalse(bij)
        self.assertEqual(surj.unreached, frozenset({"c"}))

    def test_surjective_not_injective(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "b"), (3, "a")])
        inj, surj, bij = f.classify()
        self.assertFalse(inj)
        self.assertTrue(surj)
        self.assertFalse(bij)
        self.assertEqual(inj.collisions, {"a": frozenset({1, 3})})

    def test_bijective(self):
        f = Function({1, 2, 3}, {"a", "b", "c"}, [(1, "c"), (2, "a"), (3, "b")])
        inj, surj, bij = f.classify()
        self.assertTrue(inj and surj and bij)
        self.assertEqual(bij.collisions, {})
        self.assertEqual(bij.unreached, frozenset())

    def test_neither(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "a"), (2, "a")])
        inj, surj, bij = f.classify()
        self.assertFalse(inj)
        self.assertFalse(surj)
        self.assertFalse(bij)
        # Bijective result carries the evidence of both failures.
        self.assertEqual(bij.collisions, {"a": frozenset({1, 2})})
        self.assertEqual(bij.unreached, frozenset({"b"}))

    def test_several_collisions(self):
        f = Function(
            {1, 2, 3, 4}, {"a", "b"}, [(1, "a"), (2, "a"), (3, "b"), (4, "b")]
        )
        self.assertEqual(
            f.is_injective().collisions,
            {"a": frozenset({1, 2}), "b": frozenset({3, 4})},
        )

    def test_result_type_and_name(self):
        f = Function({1}, {"a"}, [(1, "a")])
        result = f.is_injective()
        self.assertIsInstance(result, ClassificationResult)
        self.assertEqual(result.property_name, "injective")
        self.assertEqual(f.is_surjective().property_name, "surjective")
        self.assertEqual(f.is_bijective().property_name, "bijective")


class TestClassificationEdgeCases(unittest.TestCase):
    def test_empty_function_is_bijective(self):
        # f: ∅ -> ∅ has no inputs (no collisions) and nothing to reach.
        f = Function(set(), set(), [])
        inj, surj, bij = f.classify()
        self.assertTrue(inj and surj and bij)

    def test_empty_domain_nonempty_codomain(self):
        # f: ∅ -> {a}: vacuously injective, but 'a' is never reached.
        f = Function(set(), {"a"}, [])
        inj, surj, bij = f.classify()
        self.assertTrue(inj)
        self.assertFalse(surj)
        self.assertFalse(bij)
        self.assertEqual(surj.unreached, frozenset({"a"}))

    def test_single_element(self):
        f = Function({1}, {"a"}, [(1, "a")])
        self.assertTrue(f.is_bijective())

    def test_constant_function(self):
        f = Function({1, 2, 3}, {"a"}, [(1, "a"), (2, "a"), (3, "a")])
        self.assertFalse(f.is_injective())
        self.assertTrue(f.is_surjective())

    def test_identity_function_is_bijective(self):
        a = {1, 2, 3, 4}
        f = Function(a, a, [(x, x) for x in a])
        self.assertTrue(f.is_bijective())

    def test_mixed_element_types(self):
        f = Function({1, "x"}, {"1", 2}, [(1, "1"), ("x", 2)])
        self.assertTrue(f.is_bijective())


# ---------------------------------------------------------------------------
# Exhaustive tests: every function between small sets
# ---------------------------------------------------------------------------

class TestExhaustive(unittest.TestCase):
    """Check every possible function for small |A| and |B|.

    For each function we compare the classification against an
    independent one-line definition, and we check that the TOTAL counts
    match the counting formulas from discrete mathematics:

        all functions  A -> B :  m^n
        injections            :  m! / (m − n)!   (0 if n > m)
        surjections           :  Σ (−1)^k C(m,k) (m−k)^n
        bijections            :  n!  if n = m, else 0
    where n = |A| and m = |B|.
    """

    def test_all_small_functions(self):
        for n in range(0, 5):
            for m in range(0, 5):
                if n > 0 and m == 0:
                    continue  # no function from a non-empty set to ∅
                domain = set(range(n))
                codomain = {chr(ord("a") + i) for i in range(m)}
                counts = {"total": 0, "inj": 0, "surj": 0, "bij": 0}

                for f in all_functions(domain, codomain):
                    values = [f(a) for a in domain]
                    expected_inj = len(set(values)) == len(values)
                    expected_surj = set(values) == codomain
                    inj, surj, bij = f.classify()
                    with self.subTest(n=n, m=m, f=f):
                        self.assertEqual(inj.holds, expected_inj)
                        self.assertEqual(surj.holds, expected_surj)
                        self.assertEqual(
                            bij.holds, expected_inj and expected_surj
                        )
                    counts["total"] += 1
                    counts["inj"] += inj.holds
                    counts["surj"] += surj.holds
                    counts["bij"] += bij.holds

                with self.subTest(n=n, m=m):
                    self.assertEqual(counts["total"], m ** n)
                    self.assertEqual(
                        counts["inj"], math.perm(m, n) if n <= m else 0
                    )
                    self.assertEqual(counts["surj"], surjection_count(n, m))
                    self.assertEqual(
                        counts["bij"], math.factorial(n) if n == m else 0
                    )

    def test_pigeonhole_principle(self):
        # |A| > |B|  ⇒  no injection;  |A| < |B|  ⇒  no surjection.
        for f in all_functions({1, 2, 3}, {"a", "b"}):
            self.assertFalse(f.is_injective())
        for f in all_functions({1, 2}, {"a", "b", "c"}):
            self.assertFalse(f.is_surjective())


if __name__ == "__main__":
    unittest.main()
