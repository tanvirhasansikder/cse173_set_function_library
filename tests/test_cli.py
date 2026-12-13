"""Tests for toolkit.cli.

The CLI accepts its input and output functions as parameters, so these
tests replace the keyboard with a scripted list of answers and capture
everything the program would print.
"""

import unittest

from toolkit.cli import (
    CARTESIAN_DISPLAY_LIMIT,
    POWER_SET_DISPLAY_LIMIT,
    ToolkitCLI,
)


def run_session(*answers):
    """Run the CLI with the given answers; return all printed text."""
    script = iter(answers)
    printed = []

    def fake_input(prompt):
        printed.append(prompt)
        return next(script)  # raises StopIteration when answers run out

    def fake_print(text=""):
        printed.append(text)

    cli = ToolkitCLI(input_func=fake_input, output_func=fake_print)
    try:
        cli.run()
    except StopIteration:
        raise AssertionError("the CLI asked for more input than scripted")
    return "\n".join(printed)


class TestMainMenu(unittest.TestCase):
    def test_exit(self):
        out = run_session("0")
        self.assertIn("MAIN MENU", out)
        self.assertIn("Goodbye!", out)

    def test_invalid_choice_is_rejected(self):
        out = run_session("9", "hello", "", "0")
        self.assertIn("Invalid choice '9'", out)
        self.assertIn("Invalid choice 'hello'", out)
        self.assertIn("Goodbye!", out)

    def test_end_of_input_exits_cleanly(self):
        # Ctrl+D (EOF) must not crash the program.
        def eof_input(prompt):
            raise EOFError

        printed = []
        ToolkitCLI(eof_input, printed.append).run()
        self.assertIn("Goodbye!", printed)


class TestSetMenu(unittest.TestCase):
    def test_all_set_operations(self):
        out = run_session(
            "1", "{1, 2, 3}", "{3, 4}",
            "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11",
            "12", "A", "0", "0",
        )
        self.assertIn("A ∪ B = {1, 2, 3, 4}", out)
        self.assertIn("A ∩ B = {3}", out)
        self.assertIn("A − B = {1, 2}", out)
        self.assertIn("B − A = {4}", out)
        self.assertIn("A △ B = {1, 2, 4}", out)
        self.assertIn("A × B = {(1, 3), (1, 4), (2, 3), (2, 4), (3, 3), (3, 4)}",
                      out)
        self.assertIn("|A × B| = |A| · |B| = 3 · 2 = 6", out)
        self.assertIn("|P(A)| = 2^3 = 8 subsets:", out)
        self.assertIn("Result: False", out)

    def test_invalid_set_is_asked_again(self):
        out = run_session("1", "1, 2", "{1, 2}", "{}", "6", "0", "0")
        self.assertIn("Input error: a set must be written in braces", out)
        self.assertIn("A = {1, 2}", out)
        self.assertIn("B = ∅", out)

    def test_duplicates_are_reported(self):
        out = run_session("1", "{1, 1, 2}", "{2}", "0", "0")
        self.assertIn("duplicate element(s) 1 removed", out)

    def test_enter_new_sets(self):
        out = run_session("1", "{1}", "{2}", "13", "{5}", "{5}", "9", "0", "0")
        self.assertIn("A = {5}    B = {5}", out)
        self.assertIn("Result: True", out)

    def test_power_set_of_b_and_invalid_letter(self):
        out = run_session("1", "{1}", "{x, y}", "12", "C", "b", "0", "0")
        self.assertIn("Please enter A or B.", out)
        self.assertIn("|P(B)| = 2^2 = 4 subsets:", out)

    def test_power_set_display_limit(self):
        big = "{" + ", ".join(str(i) for i in range(POWER_SET_DISPLAY_LIMIT + 1)) + "}"
        out = run_session("1", big, "{}", "12", "A", "0", "0")
        self.assertIn("Display is limited", out)

    def test_sets_are_remembered_between_visits(self):
        out = run_session("1", "{1}", "{2}", "0", "1", "1", "0", "0")
        self.assertIn("A ∪ B = {1, 2}", out)


class TestFunctionMenu(unittest.TestCase):
    def test_full_classification(self):
        out = run_session(
            "2", "1", "{1, 2, 3}", "{a, b}", "1->a, 2->b, 3->a",
            "5", "0", "0",
        )
        self.assertIn("Valid function f: A → B", out)
        self.assertIn("Injective? NO", out)
        self.assertIn("f(1) = f(3) = a, but 1 ≠ 3", out)
        self.assertIn("Surjective? YES", out)
        self.assertIn("Bijective? NO", out)

    def test_individual_checks(self):
        out = run_session(
            "2", "1", "{1, 2}", "{a, b}", "1->b, 2->a",
            "2", "3", "4", "0", "0",
        )
        self.assertIn("Injective? YES", out)
        self.assertIn("Surjective? YES", out)
        self.assertIn("Bijective? YES", out)

    def test_check_before_entering_function(self):
        out = run_session("2", "4", "0", "0")
        self.assertIn("No function entered yet", out)

    def test_invalid_function_is_explained(self):
        out = run_session(
            "2", "1", "{1, 2}", "{a}", "1->a, 1->b", "5", "0", "0",
        )
        self.assertIn("NOT a valid function", out)
        self.assertIn("not well-defined", out)
        self.assertIn("domain element 2 has no image", out)
        self.assertIn("No function entered yet", out)

    def test_bad_mapping_text_is_asked_again(self):
        out = run_session(
            "2", "1", "{1}", "{a}", "1 a", "1->a", "2", "0", "0",
        )
        self.assertIn("Input error", out)
        self.assertIn("Injective? YES", out)


def last_result(*answers):
    """Run a session and return the text after the final 'Result: '."""
    out = run_session(*answers)
    results = [line for line in out.splitlines() if line.startswith("Result: ")]
    return results[-1][len("Result: "):]


class TestRelationsAreWiredCorrectly(unittest.TestCase):
    """T1 regression: each menu option must call the right relation.

    The original CLI test used sets for which all five relations were
    False, so a menu option wired to the wrong function went unnoticed.
    These cases are chosen so that every pair of relations disagrees on
    at least one of them.
    """

    MENU = {"6": "subset", "7": "proper subset", "8": "superset",
            "9": "equality", "10": "disjoint"}

    CASES = [
        # A        B          ⊆      ⊂      ⊇      =      disjoint
        ("{1}",    "{1, 2}",  True,  True,  False, False, False),
        ("{1, 2}", "{1}",     False, False, True,  False, False),
        ("{1, 2}", "{2, 1}",  True,  False, True,  True,  False),
        ("{1}",    "{2}",     False, False, False, False, True),
        ("{}",     "{}",      True,  False, True,  True,  True),
    ]

    def test_every_relation_on_every_case(self):
        for a, b, *expected in self.CASES:
            for key, want in zip(["6", "7", "8", "9", "10"], expected):
                with self.subTest(A=a, B=b, relation=self.MENU[key]):
                    got = last_result("1", a, b, key, "0", "0")
                    self.assertEqual(got, str(want))

    def test_cases_really_distinguish_every_pair_of_relations(self):
        # Guard against someone later "simplifying" CASES into sets that
        # no longer separate the relations.
        columns = list(zip(*[case[2:] for case in self.CASES]))
        for i in range(len(columns)):
            for j in range(i + 1, len(columns)):
                self.assertNotEqual(columns[i], columns[j])

    def test_set_building_operations_individually(self):
        expected = {"1": "A ∪ B = {1, 2, 3, 4}", "2": "A ∩ B = {2, 3}",
                    "3": "A − B = {1}", "4": "B − A = {4}",
                    "5": "A △ B = {1, 4}"}
        for key, want in expected.items():
            with self.subTest(operation=key):
                self.assertEqual(
                    last_result("1", "{1, 2, 3}", "{2, 3, 4}", key, "0", "0"),
                    want)


class TestAuditRegressions(unittest.TestCase):
    """One test (or more) for each bug found in the audit."""

    def test_b1_huge_integer_shows_error_not_traceback(self):
        out = run_session("1", "{" + "1" * 5000 + "}", "{1}", "{2}", "0", "0")
        self.assertIn("Input error: the number starting 111111111111...", out)
        self.assertIn("at most 4300 digits", out)
        self.assertIn("A = {1}", out)  # asked again, then continued
        self.assertIn("Goodbye!", out)

    def test_b1_huge_integer_in_mapping(self):
        out = run_session("2", "1", "{1}", "{a}", "1->" + "9" * 5000,
                          "1->a", "2", "0", "0")
        self.assertIn("at most 4300 digits", out)
        self.assertIn("Injective? YES", out)

    def test_b2_bengali_digit_is_a_word(self):
        out = run_session("1", "{3, ৩}", "{}", "0", "0")
        self.assertIn("A = {3, ৩}", out)
        self.assertNotIn("duplicate", out)

    def test_b3_large_cartesian_product_is_previewed(self):
        ten = "{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}"
        out = run_session("1", ten, ten, "11", "0", "0")
        self.assertIn("Result: A × B has 100 ordered pairs; showing the "
                      f"first {CARTESIAN_DISPLAY_LIMIT} in sorted order:", out)
        self.assertIn("|A × B| = |A| · |B| = 10 · 10 = 100", out)
        preview = [line for line in out.splitlines()
                   if line.startswith("{(0, 0)")][0]
        self.assertTrue(preview.endswith(", ...}"))
        self.assertEqual(preview.count("("), CARTESIAN_DISPLAY_LIMIT)

    def test_b3_product_at_the_limit_is_shown_in_full(self):
        five = "{0, 1, 2, 3, 4}"
        ten = "{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}"
        out = run_session("1", five, ten, "11", "0", "0")
        self.assertNotIn("showing the first", out)
        self.assertIn("(4, 9)}", out)
        self.assertIn("= 5 · 10 = 50", out)

    def test_m3_empty_codomain_single_message(self):
        out = run_session("2", "1", "{1}", "{}", "", "0", "0")
        self.assertIn("empty codomain", out)
        self.assertNotIn("has no image", out)

    def test_m4_cancel_first_set_entry(self):
        out = run_session("1", "back", "1", "{5}", "{6}", "1", "0", "0")
        self.assertIn("Cancelled. Returning to the main menu.", out)
        self.assertIn("A ∪ B = {5, 6}", out)

    def test_m4_cancel_new_sets_keeps_old_ones(self):
        # Cancel at the B prompt after a valid A: neither set changes.
        out = run_session("1", "{1}", "{2}", "13", "{9}", "BACK", "1", "0", "0")
        self.assertIn("Cancelled. A and B are unchanged.", out)
        self.assertIn("A ∪ B = {1, 2}", out)

    def test_m4_cancel_function_entry_keeps_old_function(self):
        out = run_session("2", "1", "{1}", "{a}", "1->a",
                          "1", "{1, 2}", "{b}", "back", "5", "0", "0")
        self.assertIn("Cancelled. The previously entered function is still "
                      "in use: f(1) = a.", out)
        self.assertIn("Bijective? YES", out)

    def test_m4_cancel_with_no_function(self):
        out = run_session("2", "1", "back", "4", "0", "0")
        self.assertIn("Cancelled. No function is stored yet.", out)
        self.assertIn("No function entered yet", out)

    def test_invalid_entry_keeps_previous_valid_function(self):
        # T1 regression: an invalid entry must not erase the stored function.
        out = run_session(
            "2", "1", "{1, 2}", "{a, b}", "1->b, 2->a",       # valid, bijective
            "1", "{1, 2}", "{a}", "1->a",                     # invalid
            "5", "0", "0",
        )
        self.assertIn("NOT a valid function", out)
        self.assertIn("The previously entered function is still in use: "
                      "f(1) = b, f(2) = a.", out)
        self.assertIn("Bijective? YES", out)
        self.assertNotIn("No function entered yet", out)

    def test_m8_single_check_prints_only_that_check(self):
        out = run_session("2", "1", "{1}", "{a}", "1->a", "2", "0", "0")
        self.assertIn("Injective? YES", out)
        self.assertNotIn("Surjective?", out)
        self.assertNotIn("Bijective?", out)


class TestExamplesMenu(unittest.TestCase):
    def test_all_examples_run(self):
        out = run_session("3", "1", "2", "3", "0", "0")
        self.assertIn("EXAMPLE: Overlapping sets", out)
        self.assertIn("EXAMPLE: Bijective", out)
        self.assertIn("EXAMPLE: Edge case: the empty function", out)
        self.assertIn("EXAMPLE: Not total", out)
        self.assertIn("|P(A)| = 2^0 = 1 subset:", out)
        self.assertNotIn("Traceback", out)


if __name__ == "__main__":
    unittest.main()
