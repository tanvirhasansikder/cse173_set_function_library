"""Functions f: A -> B and their classification.

Mathematical background
-----------------------
A function f from A (the domain) to B (the codomain) is a relation
f ⊆ A × B in which EVERY element of A is paired with EXACTLY ONE
element of B.

The ``Function`` class enforces this definition in its constructor, so
any ``Function`` object that exists is guaranteed to be a valid
function. The classification methods can then rely on that guarantee.

Classification
--------------
Injective (one-to-one):
    ∀a₁, a₂ ∈ A : f(a₁) = f(a₂) → a₁ = a₂
    "No two different inputs share an output."

Surjective (onto):
    ∀b ∈ B ∃a ∈ A : f(a) = b
    "Every element of the codomain is reached."  Equivalently f(A) = B.

Bijective:
    Injective ∧ surjective.

Each classification method returns a ``ClassificationResult`` that
contains both the answer and the *evidence* (which inputs collide,
which codomain elements are missed). The formatter turns that evidence
into a human-readable explanation; this module never prints anything.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Hashable, Iterable, Tuple

from toolkit.exceptions import InvalidFunctionError
from toolkit.set_operations import are_equal, difference, make_set

__all__ = ["Function", "ClassificationResult"]


def _list_in_words(items: list) -> str:
    """['a', 'b'] -> 'both a and b';  ['a', 'b', 'c'] -> 'a, b and c'."""
    words = [str(item) for item in items]
    if len(words) == 2:
        return f"both {words[0]} and {words[1]}"
    return f"{', '.join(words[:-1])} and {words[-1]}"


@dataclass(frozen=True)
class ClassificationResult:
    """The answer to "is f injective / surjective / bijective?" plus evidence.

    Attributes
    ----------
    property_name : "injective", "surjective" or "bijective".
    holds         : True if f has the property.
    collisions    : {output: inputs} for every output reached by two or
                    more inputs. Non-empty  ⇔  f is NOT injective.
    unreached     : codomain elements that no input maps to, B − f(A).
                    Non-empty  ⇔  f is NOT surjective.
    """

    property_name: str
    holds: bool
    collisions: Dict[Hashable, frozenset] = field(default_factory=dict)
    unreached: frozenset = frozenset()

    def __bool__(self) -> bool:
        # Allows natural code such as:  if f.is_injective(): ...
        return self.holds


class Function:
    """A validated function f: A -> B.

    Parameters
    ----------
    domain   : the set A (any iterable; duplicates are ignored)
    codomain : the set B (any iterable; duplicates are ignored)
    pairs    : the mapping as a list of (input, output) pairs,
               e.g. [(1, 'a'), (2, 'b')]

    Why a list of pairs and not a dict?
        Converting to a dict first would silently hide a conflict:
        {1: 'a', 1: 'b'} becomes {1: 'b'} before we ever see it.
        Accepting raw pairs lets us detect that 1 was mapped twice.

    Raises
    ------
    InvalidFunctionError if the mapping is not a function from A to B.
    """

    def __init__(
        self,
        domain: Iterable[Hashable],
        codomain: Iterable[Hashable],
        pairs: Iterable[Tuple[Hashable, Hashable]],
    ) -> None:
        # Stored privately and exposed through read-only properties, so the
        # validated state cannot be changed after construction.
        self._domain = make_set(domain)
        self._codomain = make_set(codomain)
        self._mapping = self._validate(list(pairs))

    @property
    def domain(self) -> frozenset:
        """The domain A (read-only)."""
        return self._domain

    @property
    def codomain(self) -> frozenset:
        """The codomain B (read-only)."""
        return self._codomain

    # ------------------------------------------------------------------
    # Validation: enforce the definition of a function
    # ------------------------------------------------------------------

    def _validate(self, pairs: list) -> Dict[Hashable, Hashable]:
        """Check the four rules and return the mapping as a dict.

        Rule 1: every input belongs to the domain A.
        Rule 2: every output belongs to the codomain B.
        Rule 3: well-defined -- no input has two different outputs.
        Rule 4: total -- every element of A has an output.
        """
        problems = []

        # Special case worth explaining on its own: if A ≠ ∅ and B = ∅
        # there is nowhere to send the elements of A, so NO function
        # A -> ∅ can exist, whatever mapping the user typed.
        impossible = bool(self.domain) and not self.codomain
        if impossible:
            problems.append(
                "no function can exist from a non-empty domain to an "
                "empty codomain (there is nothing to map to)"
            )

        # For each input, every DIFFERENT output it was given, in the order
        # typed. Repeating an identical pair (1->a twice) adds nothing:
        # as a set of ordered pairs it is still one pair.
        outputs: Dict[Hashable, list] = {}
        for pair in pairs:
            if not isinstance(pair, tuple) or len(pair) != 2:
                raise InvalidFunctionError(
                    [f"{pair!r} is not an (input, output) pair"]
                )
            x, y = pair

            if x not in self.domain:                                # Rule 1
                problems.append(f"input {x} is not in the domain")
            if y not in self.codomain:                              # Rule 2
                problems.append(f"output {y} of f({x}) is not in the codomain")

            seen = outputs.setdefault(x, [])
            if y not in seen:
                seen.append(y)

        for x, ys in outputs.items():                               # Rule 3
            if len(ys) > 1:
                problems.append(
                    f"f({x}) is not well-defined: it is mapped to "
                    f"{_list_in_words(ys)}"
                )

        # Rule 4. Skipped when no function can exist at all: "1 has no
        # image" would only repeat the special-case message above.
        if not impossible:
            for x in self.domain:
                if x not in outputs:
                    problems.append(f"domain element {x} has no image")

        if problems:
            # Remove exact duplicate messages while keeping their order.
            raise InvalidFunctionError(list(dict.fromkeys(problems)))
        return {x: ys[0] for x, ys in outputs.items()}

    # ------------------------------------------------------------------
    # Basic queries
    # ------------------------------------------------------------------

    def __call__(self, x: Hashable) -> Hashable:
        """Evaluate f(x), so a Function can be used like f(1)."""
        if x not in self.domain:
            raise InvalidFunctionError([f"{x} is not in the domain"])
        return self._mapping[x]

    @property
    def pairs(self) -> frozenset:
        """The function as a set of ordered pairs, a subset of A × B."""
        return frozenset(self._mapping.items())

    def image(self) -> frozenset:
        """The image (range) f(A) = { f(a) | a ∈ A } ⊆ B."""
        return frozenset(self._mapping[a] for a in self.domain)

    def preimages(self) -> Dict[Hashable, frozenset]:
        """For every reached output b, the set of inputs a with f(a) = b."""
        result: Dict[Hashable, set] = {}
        for a, b in self._mapping.items():
            result.setdefault(b, set()).add(a)
        return {b: frozenset(inputs) for b, inputs in result.items()}

    # ------------------------------------------------------------------
    # Classification
    # ------------------------------------------------------------------

    def is_injective(self) -> ClassificationResult:
        """∀a₁, a₂ ∈ A : f(a₁) = f(a₂) → a₁ = a₂

        Group the inputs by their output. f is injective exactly when no
        output has more than one input. Any such output is a
        counterexample (a "collision").

        If A = ∅ there are no inputs, so no collision is possible and f
        is (vacuously) injective.
        """
        collisions = {
            b: inputs for b, inputs in self.preimages().items()
            if len(inputs) > 1
        }
        return ClassificationResult(
            "injective", holds=not collisions, collisions=collisions
        )

    def is_surjective(self) -> ClassificationResult:
        """∀b ∈ B ∃a ∈ A : f(a) = b,  equivalently  f(A) = B.

        The elements of B that are never reached are B − f(A).
        f is surjective exactly when that set is empty.
        """
        image = self.image()
        unreached = difference(self.codomain, image)
        return ClassificationResult(
            "surjective",
            holds=are_equal(image, self.codomain),
            unreached=unreached,
        )

    def is_bijective(self) -> ClassificationResult:
        """f is bijective  ⇔  f is injective ∧ f is surjective."""
        inj = self.is_injective()
        surj = self.is_surjective()
        return ClassificationResult(
            "bijective",
            holds=inj.holds and surj.holds,
            collisions=inj.collisions,
            unreached=surj.unreached,
        )

    def classify(self) -> Tuple[ClassificationResult, ...]:
        """All three results, in the order injective, surjective, bijective."""
        return self.is_injective(), self.is_surjective(), self.is_bijective()

    def __repr__(self) -> str:
        return (
            f"Function(domain={set(self.domain)!r}, "
            f"codomain={set(self.codomain)!r}, mapping={self._mapping!r})"
        )
