"""Tests for the Streamlit web app (app.py).

These use Streamlit's own headless test runner (AppTest), which runs the
script without a browser. Streamlit is needed only for the web app, so
if it is not installed these tests are skipped and the rest of the suite
still runs with no dependencies.
"""

import logging
import pathlib
import unittest

try:
    from streamlit.testing.v1 import AppTest
except ImportError:  # Streamlit not installed: skip this file.
    AppTest = None
else:
    # Running a script outside a server makes Streamlit log a harmless
    # "missing ScriptRunContext" warning on every run; hide that noise.
    for name in ("streamlit", "streamlit.runtime.scriptrunner_utils.script_run_context"):
        logging.getLogger(name).setLevel(logging.ERROR)

APP = str(pathlib.Path(__file__).resolve().parent.parent / "app.py")


@unittest.skipIf(AppTest is None, "streamlit is not installed")
class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.at = AppTest.from_file(APP, default_timeout=30).run()
        self.assertNoException()

    def assertNoException(self):
        self.assertEqual([x.value for x in self.at.exception], [])

    def go(self, page):
        self.at.sidebar.radio(key="page").set_value(page).run()
        self.assertNoException()

    def page_text(self):
        """All markdown/HTML the app produced on this run, as one string."""
        return "\n".join(m.value for m in self.at.markdown)

    def type_into(self, key, text):
        self.at.text_input(key=key).set_value(text).run()
        self.assertNoException()


class TestPages(AppTestCase):
    def test_every_page_renders_without_errors(self):
        for page in ["Set operations", "Function classification",
                     "Examples", "About", "Set operations"]:
            with self.subTest(page=page):
                self.go(page)
                self.assertEqual(self.at.title[0].value,
                                 {"Set operations": "Set operations",
                                  "Function classification": "Function classification",
                                  "Examples": "Examples",
                                  "About": "About this toolkit"}[page])


class TestSetOperationsPage(AppTestCase):
    def test_default_results(self):
        text = self.page_text()
        self.assertIn("{1, 2, 3, 4, 5}", text)     # A ∪ B
        self.assertIn("<svg", text)                # Venn diagram drawn
        self.assertIn("|A × B| = |A| · |B| = 4 · 3 = <b>12</b>", text)

    def test_results_follow_the_input(self):
        self.type_into("set_a", "{1}")
        self.type_into("set_b", "{1, 2}")
        text = self.page_text()
        # Subset and proper subset True; superset, equality, disjoint False.
        self.assertEqual(text.count("✓ True"), 2)
        self.assertEqual(text.count("✗ False"), 3)

    def test_equal_sets(self):
        # A = B: subset, superset and equality hold; a set is never a
        # proper subset of itself, and a non-empty set is not disjoint
        # from itself.
        self.type_into("set_a", "{x, y}")
        self.type_into("set_b", "{y, x}")
        text = self.page_text()
        self.assertEqual(text.count("✓ True"), 3)
        self.assertEqual(text.count("✗ False"), 2)

    def test_relation_rows_in_order(self):
        # Check each row's verdict, not just the totals: A = {1}, B = {1, 2}.
        self.type_into("set_a", "{1}")
        self.type_into("set_b", "{1, 2}")
        text = self.page_text()
        order = [text.index(name) for name in
                 ("Subset", "Proper subset", "Superset", "Equality", "Disjoint")]
        self.assertEqual(order, sorted(order))
        verdicts = [v for v in ("✓ True", "✗ False") for _ in range(text.count(v))]
        rows = text[text.index("<tr><td><div class=\"op\">Subset"):].split("</tr>")[:5]
        got = ["True" in row.split("</td>")[-2] for row in rows]
        self.assertEqual(got, [True, True, False, False, False])
        self.assertEqual(len(verdicts), 5)

    def test_parse_error_is_shown_not_raised(self):
        self.type_into("set_a", "1, 2")
        self.assertIn("must be written in braces",
                      self.at.error[0].value)
        self.assertEqual(self.at.info[0].value,
                         "Fix the set above to see the results.")

    def test_huge_number_is_an_error_message(self):
        self.type_into("set_a", "{" + "1" * 5000 + "}")
        self.assertIn("at most 4300 digits", self.at.error[0].value)

    def test_duplicate_is_reported(self):
        self.type_into("set_a", "{1, 1, 2}")
        captions = [c.value for c in self.at.caption]
        self.assertTrue(any("Duplicate 1 removed" in c for c in captions))

    def test_large_cartesian_product_is_previewed(self):
        self.type_into("set_a", "{" + ", ".join(map(str, range(11))) + "}")
        self.type_into("set_b", "{" + ", ".join(map(str, range(11))) + "}")
        captions = [c.value for c in self.at.caption]
        self.assertTrue(any("first 50 of 121 ordered pairs" in c for c in captions))

    def test_power_set_limit(self):
        self.type_into("set_a", "{" + ", ".join(map(str, range(11))) + "}")
        self.assertTrue(any("2048 subsets" in i.value for i in self.at.info))

    def test_power_set_grouped_by_size(self):
        self.type_into("set_a", "{1, 2, 3}")
        text = self.page_text()
        self.assertIn("C(3, 2) = 3", text)
        self.assertIn("{1, 2}, {1, 3}, {2, 3}", text)


class TestFunctionPage(AppTestCase):
    def setUp(self):
        super().setUp()
        self.go("Function classification")

    def test_default_example_is_classified(self):
        text = self.page_text()
        self.assertIn("Counterexample: f(1) = f(3) = a, but 1 ≠ 3.", text)
        self.assertIn('class="verdict holds"', text)   # surjective
        self.assertEqual(text.count('class="verdict fails"'), 2)

    def test_choosing_an_example_loads_it(self):
        self.at.selectbox(key="preset").set_value("Bijective").run()
        self.assertNoException()
        self.assertEqual(self.at.text_input(key="f_map").value,
                         "1->c, 2->a, 3->b")
        self.assertEqual(self.page_text().count('class="verdict holds"'), 3)

    def test_typed_function(self):
        self.type_into("f_dom", "{1, 2}")
        self.type_into("f_cod", "{a, b, c}")
        self.type_into("f_map", "1->a, 2->b")
        text = self.page_text()
        self.assertIn("B − f(A) = {c}", text)
        self.assertEqual(self.at.selectbox(key="preset").value, "Type my own")

    def test_invalid_mapping_is_explained(self):
        self.type_into("f_map", "1->a, 1->b")
        text = self.page_text()
        self.assertIn("This mapping is not a function from A to B", text)
        self.assertIn("f(1) is not well-defined: it is mapped to both a and b", text)
        self.assertIn("domain element 2 has no image", text)
        self.assertNotIn('class="verdict', text)

    def test_mapping_syntax_error(self):
        self.type_into("f_map", "1 a")
        self.assertIn("is not a mapping", self.at.error[0].value)

    def test_empty_function(self):
        self.at.selectbox(key="preset").set_value(
            "Edge case: the empty function f: ∅ → ∅").run()
        text = self.page_text()
        self.assertEqual(text.count('class="verdict holds"'), 3)
        self.assertIn("Vacuously true: the codomain is empty", text)


class TestExamplesPage(AppTestCase):
    def setUp(self):
        super().setUp()
        self.go("Examples")

    def test_all_examples_are_shown(self):
        text = "\n".join(m.value for m in self.at.markdown)
        for title in ["Injective but not surjective", "Bijective",
                      "Not total (an input has no output)", "Disjoint sets"]:
            self.assertIn(title, text)

    def test_open_function_example(self):
        self.at.button(key="open-Bijective").click().run()
        self.assertNoException()
        self.assertEqual(self.at.sidebar.radio(key="page").value,
                         "Function classification")
        self.assertEqual(self.at.text_input(key="f_map").value,
                         "1->c, 2->a, 3->b")

    def test_open_set_example(self):
        self.at.button(key="open-set-Disjoint sets").click().run()
        self.assertNoException()
        self.assertEqual(self.at.sidebar.radio(key="page").value, "Set operations")
        self.assertEqual(self.at.text_input(key="set_a").value, "{a, b}")
        self.assertIn("✓ True", self.page_text())   # disjoint


if __name__ == "__main__":
    unittest.main()
