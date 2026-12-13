"""Turn Python objects and results into readable text.

Why sort before printing?
    Python does not guarantee the order in which a set's elements are
    listed, and that order can change between runs. Sorting makes the
    output identical every time, which matters for demonstrations,
    documentation and tests.

The formatter only *builds strings*. It never prints and never asks
for input; that is the CLI's job.
"""

from __future__ import annotations

from typing import Hashable, Iterable, List

from toolkit.functions import ClassificationResult, Function

__all__ = [
    "EMPTY_SET",
    "sort_key",
    "sorted_elements",
    "format_element",
    "format_set",
    "format_set_preview",
    "format_power_set",
    "format_bool",
    "format_mapping",
    "explain",
]

EMPTY_SET = "∅"


def sort_key(x: Hashable):
    """A key that can order a mix of ints, strings, tuples and sets.

    Numbers come first, then words, then ordered pairs, then sets.
    Sets are ordered by size first, so a power set is listed the way a
    textbook lists it: ∅, then singletons, then pairs, ...
    """
    if isinstance(x, int):
        return (0, x)
    if isinstance(x, str):
        return (1, x)
    if isinstance(x, tuple):
        return (2, tuple(sort_key(item) for item in x))
    if isinstance(x, frozenset):
        return (3, len(x), tuple(sorted(sort_key(item) for item in x)))
    return (4, repr(x))


def sorted_elements(elements: Iterable[Hashable]) -> List[Hashable]:
    return sorted(elements, key=sort_key)


def format_element(x: Hashable) -> str:
    """1 -> '1', 'a' -> 'a', (1, 'a') -> '(1, a)', frozenset -> '{...}'."""
    if isinstance(x, frozenset):
        return format_set(x)
    if isinstance(x, tuple):
        return "(" + ", ".join(format_element(item) for item in x) + ")"
    return str(x)


def format_set(s: Iterable[Hashable]) -> str:
    """{3, 1, 'b'} -> '{1, 3, b}';  the empty set -> '∅'."""
    items = sorted_elements(s)
    if not items:
        return EMPTY_SET
    return "{" + ", ".join(format_element(x) for x in items) + "}"


def format_set_preview(s: Iterable[Hashable], limit: int) -> str:
    """Like format_set, but show at most ``limit`` elements.

    {1, 2, 3, 4, 5} with limit 2 -> '{1, 2, ...}'. The elements shown
    are the first ones in sorted order, so the preview is always the same.
    """
    items = sorted_elements(s)
    if len(items) <= limit:
        return format_set(items)
    shown = ", ".join(format_element(x) for x in items[:limit])
    return "{" + shown + ", ...}"


def format_power_set(p: frozenset) -> List[str]:
    """One subset per line, smallest subsets first."""
    return [format_set(subset) for subset in sorted_elements(p)]


def format_bool(value: bool) -> str:
    return "True" if value else "False"


def format_mapping(f: Function) -> List[str]:
    """['f(1) = a', 'f(2) = b', ...] in domain order."""
    return [f"f({format_element(a)}) = {format_element(f(a))}"
            for a in sorted_elements(f.domain)]


# ---------------------------------------------------------------------------
# Explanations for function classification
# ---------------------------------------------------------------------------

def _explain_injective(f: Function, r: ClassificationResult) -> List[str]:
    n, m = len(f.domain), len(f.codomain)
    if r.holds:
        lines = ["f IS injective (one-to-one): no two different inputs "
                 "share the same output."]
        if n == 0:
            lines.append("  (Vacuously true: the domain is empty, so there "
                         "are no inputs that could collide.)")
        return lines

    lines = ["f is NOT injective: different inputs share an output."]
    for b in sorted_elements(r.collisions):
        inputs = sorted_elements(r.collisions[b])
        equal_chain = " = ".join(f"f({format_element(a)})" for a in inputs)
        names = [format_element(a) for a in inputs]
        if len(names) == 2:
            different = f"{names[0]} ≠ {names[1]}"
        else:
            different = f"{', '.join(names)} are all different"
        lines.append(f"  Counterexample: {equal_chain} = {format_element(b)},"
                     f" but {different}.")
    if n > m:
        lines.append(f"  (Pigeonhole principle: |A| = {n} > |B| = {m}, so "
                     f"no function A → B can be injective.)")
    return lines


def _explain_surjective(f: Function, r: ClassificationResult) -> List[str]:
    n, m = len(f.domain), len(f.codomain)
    image = format_set(f.image())
    if r.holds:
        lines = ["f IS surjective (onto): every element of the codomain is "
                 "the image of at least one input."]
        lines.append(f"  f(A) = {image} = B")
        if m == 0:
            lines.append("  (Vacuously true: the codomain is empty, so there "
                         "is no element that needs to be reached.)")
        return lines

    lines = ["f is NOT surjective: some codomain elements are never reached."]
    lines.append(f"  Unreached elements B − f(A) = {format_set(r.unreached)}")
    lines.append(f"  f(A) = {image} ≠ B = {format_set(f.codomain)}")
    if n < m:
        lines.append(f"  (Pigeonhole principle: |A| = {n} < |B| = {m}, so "
                     f"no function A → B can be surjective.)")
    return lines


def _explain_bijective(f: Function, r: ClassificationResult) -> List[str]:
    if r.holds:
        lines = [
            "f IS bijective: it is both injective and surjective.",
            "  Every element of B is paired with exactly one element of A,"
            f" so |A| = |B| = {len(f.domain)} and f has an inverse.",
        ]
        if not f.domain:
            lines.append("  (Both sets are empty: f is the empty function, "
                         "which is its own inverse.)")
        return lines
    failed = []
    if r.collisions:
        failed.append("not injective")
    if r.unreached:
        failed.append("not surjective")
    return [f"f is NOT bijective, because it is {' and '.join(failed)}."]


_EXPLAINERS = {
    "injective": _explain_injective,
    "surjective": _explain_surjective,
    "bijective": _explain_bijective,
}


def explain(f: Function, result: ClassificationResult) -> List[str]:
    """Human-readable reasoning for one classification result."""
    return _EXPLAINERS[result.property_name](f, result)
