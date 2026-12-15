
"""Set operations implemented directly from their mathematical definitions.

Design notes
------------
* Every operation is a plain function: it takes sets and returns a new
  value. Nothing is printed and nothing is modified, which keeps the
  mathematics independent of the user interface and easy to test.

* Sets are represented as ``frozenset``:
    - a frozenset is *hashable*, so a set may contain other sets
      (the power set needs this);
    - a frozenset is *immutable*, so computing A ∪ B can never change A,
      exactly as in mathematics.

* Python already provides operators such as ``A | B`` and ``A <= B``.
  We deliberately do NOT use them here. Each function is written to
  mirror the textbook definition, using only membership tests
  (``x in A``). The test suite then checks our results against Python's
  built-in operators as an independent "oracle".

Logic-to-Python dictionary used throughout this module:

    x ∈ A    ->  x in A
    x ∉ A    ->  x not in A
    ∧ / ∨    ->  and / or
    ∀x P(x)  ->  all(P(x) for x in ...)
    ∃x P(x)  ->  any(P(x) for x in ...)
"""

from __future__ import annotations

from typing import Hashable, Iterable

__all__ = [
    "make_set",
    "union",
    "intersection",
    "difference",
    "reverse_difference",
    "symmetric_difference",
    "is_subset",
    "is_proper_subset",
    "is_superset",
    "are_equal",
    "are_disjoint",
    "cartesian_product",
    "power_set",
]


def make_set(elements: Iterable[Hashable] = ()) -> frozenset:
    """Build a set from any collection of elements.

    Duplicates disappear automatically, because a set records only
    *whether* an element belongs, not how many times it was listed:
    {1, 1, 2} = {1, 2}.
    """
    return frozenset(elements)


# ---------------------------------------------------------------------------
# Operations that build a new set
# ---------------------------------------------------------------------------

def union(a: frozenset, b: frozenset) -> frozenset:
    """A ∪ B = { x | x ∈ A ∨ x ∈ B }

    Every element of A, together with every element of B.
    """
    return frozenset([x for x in a] + [x for x in b if x not in a])


def intersection(a: frozenset, b: frozenset) -> frozenset:
    """A ∩ B = { x | x ∈ A ∧ x ∈ B }

    Keep an element of A only if it is also in B.
    """
    return frozenset(x for x in a if x in b)


def difference(a: frozenset, b: frozenset) -> frozenset:
    """A − B = { x | x ∈ A ∧ x ∉ B }

    Keep an element of A only if it is NOT in B.
    """
    return frozenset(x for x in a if x not in b)


def reverse_difference(a: frozenset, b: frozenset) -> frozenset:
    """B − A = { x | x ∈ B ∧ x ∉ A }

    This is the same operation as ``difference`` with the arguments
    swapped, so we reuse it instead of writing the logic twice.
    """
    return difference(b, a)


def symmetric_difference(a: frozenset, b: frozenset) -> frozenset:
    """A △ B = (A − B) ∪ (B − A)

    The elements that belong to exactly one of the two sets. Built from
    the operations above, exactly as the definition is written.
    """
    return union(difference(a, b), difference(b, a))


def cartesian_product(a: frozenset, b: frozenset) -> frozenset:
    """A × B = { (a, b) | a ∈ A ∧ b ∈ B }

    Python tuples are ordered, which matches ordered pairs:
    (1, 'x') ≠ ('x', 1). Consequently A × B ≠ B × A in general.
    Size: |A × B| = |A| · |B|.
    """
    return frozenset((x, y) for x in a for y in b)


def power_set(a: frozenset) -> frozenset:
    """𝒫(A) = { S | S ⊆ A }

    Algorithm ("doubling"):
        Start with the collection {∅}.
        For each element x of A, every subset found so far gives rise to
        two subsets: one without x (already present) and one with x
        (new). The collection therefore doubles at every step.

    After n elements we have 2 · 2 · ... · 2 = 2ⁿ subsets, which is why
    |𝒫(A)| = 2^|A|.

    Subsets are frozensets, because the elements of a set must be
    hashable.
    """
    subsets = [frozenset()]
    for x in a:
        subsets = subsets + [union(s, frozenset([x])) for s in subsets]
    return frozenset(subsets)


# ---------------------------------------------------------------------------
# Relations between sets (these return True / False)
# ---------------------------------------------------------------------------

def is_subset(a: frozenset, b: frozenset) -> bool:
    """A ⊆ B  ⇔  ∀x (x ∈ A → x ∈ B)

    "For every x in A, x is in B" becomes ``all(x in b for x in a)``.

    If A = ∅ there is no x to check, so ``all`` returns True. This is
    *vacuous truth*: ∅ ⊆ B for every set B.
    """
    return all(x in b for x in a)


def are_equal(a: frozenset, b: frozenset) -> bool:
    """A = B  ⇔  A ⊆ B ∧ B ⊆ A

    Two sets are equal when each is a subset of the other (the axiom of
    extensionality: sets with the same elements are the same set).
    """
    return is_subset(a, b) and is_subset(b, a)


def is_proper_subset(a: frozenset, b: frozenset) -> bool:
    """A ⊂ B  ⇔  A ⊆ B ∧ A ≠ B

    A is inside B and B has at least one extra element.
    A set is never a proper subset of itself, so ∅ ⊂ ∅ is False.
    """
    return is_subset(a, b) and not are_equal(a, b)


def is_superset(a: frozenset, b: frozenset) -> bool:
    """A ⊇ B  ⇔  B ⊆ A"""
    return is_subset(b, a)


def are_disjoint(a: frozenset, b: frozenset) -> bool:
    """A and B are disjoint  ⇔  A ∩ B = ∅  ⇔  ¬∃x (x ∈ A ∧ x ∈ B)

    "There is no x in both" becomes ``not any(x in b for x in a)``.
    Note: ∅ is disjoint from every set, including itself.
    """
    return not any(x in b for x in a)
