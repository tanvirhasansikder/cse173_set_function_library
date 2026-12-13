"""Preset data for the "Example demonstrations" menu.

This module contains ONLY data, no logic. Keeping examples separate
means the demonstration content can be changed without touching the
CLI code. Mappings are written in the same text format a user would
type, so the examples also exercise the parser.
"""

from __future__ import annotations

from typing import List, NamedTuple


class SetExample(NamedTuple):
    title: str
    a: str
    b: str


class FunctionExample(NamedTuple):
    title: str
    note: str
    domain: str
    codomain: str
    mapping: str


SET_EXAMPLES: List[SetExample] = [
    SetExample("Overlapping sets", "{1, 2, 3, 4}", "{3, 4, 5}"),
    SetExample("Subset relationship", "{1, 2}", "{1, 2, 3}"),
    SetExample("Disjoint sets", "{a, b}", "{1, 2}"),
    SetExample("Empty set as A", "{}", "{1, 2}"),
]

FUNCTION_EXAMPLES: List[FunctionExample] = [
    FunctionExample(
        "Injective but not surjective",
        "Two inputs, three possible outputs: one output must be missed.",
        "{1, 2}", "{a, b, c}", "1->a, 2->b",
    ),
    FunctionExample(
        "Surjective but not injective",
        "Three inputs, two outputs: two inputs must share an output.",
        "{1, 2, 3}", "{a, b}", "1->a, 2->b, 3->a",
    ),
    FunctionExample(
        "Bijective",
        "Every output is hit by exactly one input.",
        "{1, 2, 3}", "{a, b, c}", "1->c, 2->a, 3->b",
    ),
    FunctionExample(
        "Neither injective nor surjective",
        "A constant function on a two-element codomain.",
        "{1, 2}", "{a, b}", "1->a, 2->a",
    ),
    FunctionExample(
        "Edge case: the empty function f: ∅ → ∅",
        "No inputs means no collisions, and nothing needs to be reached.",
        "{}", "{}", "",
    ),
    FunctionExample(
        "Edge case: f: ∅ → {a}",
        "Vacuously injective, but 'a' is never reached.",
        "{}", "{a}", "",
    ),
]

INVALID_FUNCTION_EXAMPLES: List[FunctionExample] = [
    FunctionExample(
        "Not total (an input has no output)",
        "Every element of the domain must be mapped.",
        "{1, 2, 3}", "{a, b}", "1->a, 2->b",
    ),
    FunctionExample(
        "Not well-defined (an input has two outputs)",
        "Each input must have exactly one output.",
        "{1, 2}", "{a, b}", "1->a, 1->b, 2->b",
    ),
    FunctionExample(
        "Output outside the codomain",
        "Every output must belong to B.",
        "{1, 2}", "{a, b}", "1->a, 2->z",
    ),
    FunctionExample(
        "Input outside the domain",
        "Only elements of A may be mapped.",
        "{1, 2}", "{a, b}", "1->a, 2->b, 3->a",
    ),
    FunctionExample(
        "Non-empty domain, empty codomain",
        "There is nothing to map to, so no function exists.",
        "{1}", "{}", "",
    ),
]
