"""Tests for toolkit.diagrams (standard library only)."""

import unittest
import xml.etree.ElementTree as ET

from toolkit.diagrams import COLORS, DIAGRAM_ELEMENT_LIMIT, mapping_svg, venn_svg
from toolkit.functions import Function

NS = {"s": "http://www.w3.org/2000/svg"}


def parse(svg):
    """Parse the SVG; raises if it is not well-formed XML."""
    return ET.fromstring(svg)


def texts(root):
    return [(t.text, t.attrib) for t in root.iter("{http://www.w3.org/2000/svg}text")]


def lines(root):
    return list(root.iter("{http://www.w3.org/2000/svg}line"))


class TestVenn(unittest.TestCase):
    def region_of(self, root, label):
        """Which region (by x position) a label was drawn in."""
        xs = [float(a["x"]) for t, a in texts(root) if t == label]
        self.assertEqual(len(xs), 1, f"{label} drawn {len(xs)} times")
        return {140.0: "A only", 280.0: "both", 420.0: "B only"}[xs[0]]

    def test_elements_are_placed_in_correct_regions(self):
        root = parse(venn_svg(frozenset({1, 2, 3}), frozenset({3, 4})))
        self.assertEqual(self.region_of(root, "1"), "A only")
        self.assertEqual(self.region_of(root, "2"), "A only")
        self.assertEqual(self.region_of(root, "3"), "both")
        self.assertEqual(self.region_of(root, "4"), "B only")

    def test_disjoint_sets_have_empty_middle(self):
        root = parse(venn_svg(frozenset({"a"}), frozenset({"b"})))
        self.assertEqual(self.region_of(root, "a"), "A only")
        self.assertEqual(self.region_of(root, "b"), "B only")

    def test_empty_sets(self):
        root = parse(venn_svg(frozenset(), frozenset()))
        self.assertIn("Both sets are empty", [t for t, _ in texts(root)])

    def test_large_region_is_summarised(self):
        # Shown elements plus "+k more" must account for every element.
        root = parse(venn_svg(frozenset(range(20)), frozenset()))
        labels = [t for t, _ in texts(root) if t not in ("A", "B")]
        more = [t for t in labels if t.endswith(" more")]
        self.assertEqual(len(more), 1)
        hidden = int(more[0].strip("+ more"))
        shown = len(labels) - 1
        self.assertEqual(shown + hidden, 20)
        self.assertEqual(labels[:shown], [str(i) for i in range(shown)])

    def test_special_characters_are_escaped(self):
        svg = venn_svg(frozenset({"<a&b>"}), frozenset())
        parse(svg)  # would raise if not escaped
        self.assertIn("&lt;a&amp;b&gt;", svg)

    def test_long_labels_are_shortened(self):
        root = parse(venn_svg(frozenset({"abcdefghijklmnop"}), frozenset()))
        self.assertIn("abcdefg…", [t for t, _ in texts(root)])


class TestMappingDiagram(unittest.TestCase):
    def colours(self, root):
        return [line.attrib["stroke"] for line in lines(root)]

    def test_one_arrow_per_domain_element(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "b"), (3, "a")])
        self.assertEqual(len(lines(parse(mapping_svg(f)))), 3)

    def test_collision_arrows_are_red(self):
        f = Function({1, 2, 3}, {"a", "b"}, [(1, "a"), (2, "b"), (3, "a")])
        colours = self.colours(parse(mapping_svg(f)))
        self.assertEqual(colours.count(COLORS["red"]), 2)   # 1->a and 3->a
        self.assertEqual(colours.count(COLORS["blue"]), 1)  # 2->b

    def test_injective_function_has_no_red(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        svg = mapping_svg(f)
        self.assertNotIn(COLORS["red"], self.colours(parse(svg)))
        self.assertNotIn("share an output", svg)

    def test_unreached_elements_are_amber(self):
        f = Function({1, 2}, {"a", "b", "c"}, [(1, "a"), (2, "b")])
        root = parse(mapping_svg(f))
        amber = [t for t, a in texts(root) if a.get("fill") == COLORS["amber"]]
        self.assertEqual(amber, ["c"])
        self.assertIn("never reached", [t for t, _ in texts(root)])

    def test_bijection_has_no_legend(self):
        f = Function({1, 2}, {"a", "b"}, [(1, "b"), (2, "a")])
        svg = mapping_svg(f)
        self.assertNotIn("never reached", svg)
        self.assertNotIn("share an output", svg)

    def test_empty_function(self):
        root = parse(mapping_svg(Function(set(), set(), [])))
        self.assertEqual(lines(root), [])
        self.assertEqual([t for t, _ in texts(root)].count("∅"), 2)

    def test_too_large_returns_none(self):
        n = DIAGRAM_ELEMENT_LIMIT + 1
        f = Function(range(n), range(n), [(i, i) for i in range(n)])
        self.assertIsNone(mapping_svg(f))

    def test_at_the_limit_is_drawn(self):
        n = DIAGRAM_ELEMENT_LIMIT
        f = Function(range(n), range(n), [(i, i) for i in range(n)])
        self.assertEqual(len(lines(parse(mapping_svg(f)))), n)

    def test_several_diagrams_use_unique_ids(self):
        f = Function({1}, {"a"}, [(1, "a")])
        first, second = mapping_svg(f), mapping_svg(f)
        self.assertNotEqual(first, second)  # ids differ, so pages can hold both


if __name__ == "__main__":
    unittest.main()
