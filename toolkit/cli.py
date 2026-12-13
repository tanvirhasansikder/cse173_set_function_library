"""Interactive command-line interface.

The CLI's only jobs are: show menus, read input, call the core
modules, and display the formatted results. It contains NO mathematics:
every set operation comes from ``set_operations`` and every
classification from ``functions``.

Testability
-----------
``ToolkitCLI`` receives its input and output functions as parameters
(by default the built-in ``input`` and ``print``). The automated tests
pass a scripted list of answers and capture what would have been
printed, so the whole interface can be tested without a human typing.
"""

from __future__ import annotations

from typing import Callable, List, Optional, Sequence, Tuple

from toolkit import examples
from toolkit.exceptions import InvalidFunctionError, ToolkitError
from toolkit.formatter import (
    explain,
    format_bool,
    format_element,
    format_mapping,
    format_power_set,
    format_set,
    format_set_preview,
)
from toolkit.functions import Function
from toolkit.parser import parse_mapping, parse_set
from toolkit.set_operations import (
    are_disjoint,
    are_equal,
    cartesian_product,
    difference,
    intersection,
    is_proper_subset,
    is_subset,
    is_superset,
    power_set,
    reverse_difference,
    symmetric_difference,
    union,
)

# A set with n elements has 2ⁿ subsets. Above this size the list is too
# long to be useful on screen (2¹⁰ = 1024 lines), so the CLI refuses.
# The mathematical function itself has no limit.
POWER_SET_DISPLAY_LIMIT = 10

# |A × B| = |A| · |B| also grows quickly (two 60-element sets give 3600
# pairs). Above this many pairs, only the first ones are displayed,
# together with the total count. The full product is still computed.
CARTESIAN_DISPLAY_LIMIT = 50

# Typing this at a set or mapping prompt returns to the menu. It cannot
# be confused with real input: a set needs braces and a mapping needs '->'.
CANCEL_WORD = "back"

LINE = "=" * 60
THIN = "-" * 60

# key: (name, notation, definition, implementation)
SET_BUILDING_OPERATIONS = {
    "1": ("Union", "A ∪ B", "{x | x ∈ A or x ∈ B}", union),
    "2": ("Intersection", "A ∩ B", "{x | x ∈ A and x ∈ B}", intersection),
    "3": ("Difference", "A − B", "{x | x ∈ A and x ∉ B}", difference),
    "4": ("Reverse difference", "B − A", "{x | x ∈ B and x ∉ A}",
          reverse_difference),
    "5": ("Symmetric difference", "A △ B", "(A − B) ∪ (B − A)",
          symmetric_difference),
}

SET_RELATIONS = {
    "6": ("Subset", "A ⊆ B", "every element of A is in B", is_subset),
    "7": ("Proper subset", "A ⊂ B", "A ⊆ B and A ≠ B", is_proper_subset),
    "8": ("Superset", "A ⊇ B", "every element of B is in A", is_superset),
    "9": ("Equality", "A = B", "A ⊆ B and B ⊆ A", are_equal),
    "10": ("Disjoint", "A ∩ B = ∅", "A and B have no common element",
           are_disjoint),
}


class _Cancelled(Exception):
    """Raised when the user types CANCEL_WORD at an input prompt."""


class ToolkitCLI:
    """The interactive menu system."""

    def __init__(
        self,
        input_func: Callable[[str], str] = input,
        output_func: Callable[[str], None] = print,
    ) -> None:
        self._input = input_func
        self._output = output_func
        self.set_a: Optional[frozenset] = None
        self.set_b: Optional[frozenset] = None
        self.function: Optional[Function] = None

    # ------------------------------------------------------------------
    # Small helpers
    # ------------------------------------------------------------------

    def say(self, text: str = "") -> None:
        self._output(text)

    def ask(self, prompt: str) -> str:
        return self._input(prompt).strip()

    def choose(self, title: str, options: Sequence[Tuple[str, str]]) -> str:
        """Show a numbered menu and return a valid choice.

        Invalid choices are reported and the question is asked again, so
        a typing mistake can never crash the program.
        """
        valid = [key for key, _ in options]
        self.say()
        self.say(LINE)
        self.say(f"  {title}")
        self.say(LINE)
        for key, label in options:
            self.say(f"  {key:>2}. {label}")
        while True:
            choice = self.ask("Enter your choice: ")
            if choice in valid:
                return choice
            self.say(f"Invalid choice '{choice}'. "
                     f"Please enter one of: {', '.join(valid)}.")

    def ask_input(self, prompt: str) -> str:
        """Like ask(), but typing CANCEL_WORD raises _Cancelled."""
        text = self.ask(prompt)
        if text.lower() == CANCEL_WORD:
            raise _Cancelled
        return text

    def ask_set(self, name: str, role: str = "set") -> frozenset:
        """Ask for a set until the user types a valid one."""
        while True:
            text = self.ask_input(f"Enter {role} {name} (e.g. {{1, 2, 3}}, "
                                  f"or '{CANCEL_WORD}' to cancel): ")
            try:
                parsed = parse_set(text)
            except ToolkitError as error:
                self.say(f"Input error: {error}. Please try again.")
                continue
            if parsed.duplicates:
                dupes = ", ".join(format_element(d) for d in parsed.duplicates)
                self.say(f"Note: duplicate element(s) {dupes} removed; "
                         f"a set contains each element only once.")
            self.say(f"{name} = {format_set(parsed.elements)}")
            return parsed.elements

    # ------------------------------------------------------------------
    # Entry point and main menu
    # ------------------------------------------------------------------

    def run(self) -> None:
        self.say(LINE)
        self.say("  DISCRETE SET & FUNCTION TOOLKIT")
        self.say("  CSE173 - Discrete Mathematics")
        self.say(LINE)
        try:
            self.main_menu()
        except (EOFError, KeyboardInterrupt):
            # Ctrl+D / Ctrl+C / end of scripted input: leave politely.
            self.say()
        self.say("Goodbye!")

    def main_menu(self) -> None:
        options = [
            ("1", "Set operations"),
            ("2", "Function classification"),
            ("3", "Example demonstrations"),
            ("0", "Exit"),
        ]
        while True:
            choice = self.choose("MAIN MENU", options)
            if choice == "1":
                self.set_menu()
            elif choice == "2":
                self.function_menu()
            elif choice == "3":
                self.examples_menu()
            else:
                return

    # ------------------------------------------------------------------
    # Set operations
    # ------------------------------------------------------------------

    def set_menu(self) -> None:
        if self.set_a is None:
            self.say()
            self.say("First, enter the two sets A and B.")
            if not self.enter_sets():
                self.say("Cancelled. Returning to the main menu.")
                return

        options = [(key, f"{name}  ({notation})")
                   for key, (name, notation, _, _)
                   in {**SET_BUILDING_OPERATIONS, **SET_RELATIONS}.items()]
        options += [
            ("11", "Cartesian product  (A × B)"),
            ("12", "Power set  (P(A) or P(B))"),
            ("13", "Enter new sets A and B"),
            ("0", "Back to main menu"),
        ]
        while True:
            title = (f"SET OPERATIONS    A = {format_set(self.set_a)}    "
                     f"B = {format_set(self.set_b)}")
            choice = self.choose(title, options)
            if choice == "0":
                return
            if choice == "13":
                if not self.enter_sets():
                    self.say("Cancelled. A and B are unchanged.")
            elif choice == "12":
                name = self.ask_a_or_b()
                chosen = self.set_a if name == "A" else self.set_b
                self.show_lines(self.power_set_lines(name, chosen))
            else:
                self.show_lines(
                    self.set_operation_lines(choice, self.set_a, self.set_b)
                )

    def enter_sets(self) -> bool:
        """Ask for A and B. Returns False (sets unchanged) if cancelled.

        Both sets are stored only after both were entered, so cancelling
        halfway never leaves a new A paired with the old B.
        """
        try:
            a = self.ask_set("A")
            b = self.ask_set("B")
        except _Cancelled:
            return False
        self.set_a, self.set_b = a, b
        return True

    def ask_a_or_b(self) -> str:
        while True:
            answer = self.ask("Power set of which set? Enter A or B: ").upper()
            if answer in ("A", "B"):
                return answer
            self.say("Please enter A or B.")

    def show_lines(self, lines: List[str]) -> None:
        self.say(THIN)
        for line in lines:
            self.say(line)

    @staticmethod
    def set_operation_lines(key: str, a: frozenset, b: frozenset) -> List[str]:
        """Result lines for operations 1-11 (everything except power set)."""
        if key in SET_BUILDING_OPERATIONS:
            name, notation, definition, operation = SET_BUILDING_OPERATIONS[key]
            return [f"{name}: {notation} = {definition}",
                    f"Result: {notation} = {format_set(operation(a, b))}"]
        if key in SET_RELATIONS:
            name, notation, definition, relation = SET_RELATIONS[key]
            return [f"{name}: {notation}  means  {definition}",
                    f"Result: {format_bool(relation(a, b))}"]
        if key == "11":
            product = cartesian_product(a, b)
            size = len(product)
            lines = ["Cartesian product: A × B = {(a, b) | a ∈ A and b ∈ B}"]
            if size > CARTESIAN_DISPLAY_LIMIT:
                lines += [f"Result: A × B has {size} ordered pairs; showing "
                          f"the first {CARTESIAN_DISPLAY_LIMIT} in sorted order:",
                          format_set_preview(product, CARTESIAN_DISPLAY_LIMIT)]
            else:
                lines.append(f"Result: A × B = {format_set(product)}")
            lines.append(f"|A × B| = |A| · |B| = {len(a)} · {len(b)} = {size}")
            return lines
        raise ValueError(f"unknown set operation key: {key}")

    @staticmethod
    def power_set_lines(name: str, s: frozenset) -> List[str]:
        n = len(s)
        header = f"Power set: P({name}) = {{S | S ⊆ {name}}}"
        if n > POWER_SET_DISPLAY_LIMIT:
            return [header,
                    f"{name} has {n} elements, so P({name}) has 2^{n} = "
                    f"{2 ** n} subsets.",
                    f"Display is limited to sets with at most "
                    f"{POWER_SET_DISPLAY_LIMIT} elements."]
        subsets = format_power_set(power_set(s))
        noun = "subset" if len(subsets) == 1 else "subsets"
        return ([header, f"|P({name})| = 2^{n} = {len(subsets)} {noun}:"]
                + [f"  {line}" for line in subsets])

    # ------------------------------------------------------------------
    # Function classification
    # ------------------------------------------------------------------

    def function_menu(self) -> None:
        options = [
            ("1", "Enter a function f: A → B"),
            ("2", "Check injective (one-to-one)"),
            ("3", "Check surjective (onto)"),
            ("4", "Check bijective"),
            ("5", "Full classification (all three)"),
            ("0", "Back to main menu"),
        ]
        while True:
            choice = self.choose("FUNCTION CLASSIFICATION", options)
            if choice == "0":
                return
            if choice == "1":
                self.enter_function()
                continue
            if self.function is None:
                self.say("No function entered yet. Choose option 1 first.")
                continue
            f = self.function
            # Compute only what was asked for.
            if choice == "2":
                results = [f.is_injective()]
            elif choice == "3":
                results = [f.is_surjective()]
            elif choice == "4":
                results = [f.is_bijective()]
            else:
                results = list(f.classify())
            self.show_lines(self.classification_lines(f, results))

    def enter_function(self) -> None:
        """Ask for A, B and a mapping.

        The stored function is replaced only by a VALID new function.
        Cancelling, or entering an invalid mapping, keeps the old one.
        """
        try:
            domain = self.ask_set("A", role="the domain")
            codomain = self.ask_set("B", role="the codomain")
            while True:
                text = self.ask_input(f"Enter the mapping (e.g. 1->a, 2->b, "
                                      f"or '{CANCEL_WORD}' to cancel): ")
                try:
                    pairs = parse_mapping(text)
                    break
                except ToolkitError as error:
                    self.say(f"Input error: {error}. Please try again.")
        except _Cancelled:
            self.say("Cancelled. " + self._kept_function_note())
            return

        lines, f = self.build_function_lines(domain, codomain, pairs)
        self.show_lines(lines)
        if f is not None:
            self.function = f
        elif self.function is not None:
            self.say(self._kept_function_note())

    def _kept_function_note(self) -> str:
        if self.function is None:
            return "No function is stored yet."
        description = (", ".join(format_mapping(self.function))
                       or "the empty function")
        return f"The previously entered function is still in use: {description}."

    @staticmethod
    def build_function_lines(domain, codomain, pairs):
        """Try to build f; return (lines to display, Function or None)."""
        try:
            f = Function(domain, codomain, pairs)
        except InvalidFunctionError as error:
            lines = ["This mapping is NOT a valid function f: A → B:"]
            lines += [f"  - {problem}" for problem in error.problems]
            lines.append("Definition: every element of A must be mapped to "
                         "exactly one element of B.")
            return lines, None
        lines = ["Valid function f: A → B",
                 f"  A = {format_set(f.domain)}",
                 f"  B = {format_set(f.codomain)}"]
        mapping = format_mapping(f)
        lines += [f"  {line}" for line in mapping] or ["  (no pairs)"]
        return lines, f

    @staticmethod
    def classification_lines(f: Function, results) -> List[str]:
        lines: List[str] = []
        for result in results:
            verdict = "YES" if result.holds else "NO"
            lines.append(f"{result.property_name.capitalize()}? {verdict}")
            lines += explain(f, result)
            lines.append("")
        return lines[:-1]

    # ------------------------------------------------------------------
    # Example demonstrations
    # ------------------------------------------------------------------

    def examples_menu(self) -> None:
        options = [
            ("1", "All 12 set operations on sample sets"),
            ("2", "The four kinds of functions (with edge cases)"),
            ("3", "Invalid mappings (why they are not functions)"),
            ("0", "Back to main menu"),
        ]
        while True:
            choice = self.choose("EXAMPLE DEMONSTRATIONS", options)
            if choice == "0":
                return
            if choice == "1":
                for ex in examples.SET_EXAMPLES:
                    self.show_lines(self.set_example_lines(ex))
            elif choice == "2":
                for ex in examples.FUNCTION_EXAMPLES:
                    self.show_lines(self.function_example_lines(ex))
            else:
                for ex in examples.INVALID_FUNCTION_EXAMPLES:
                    self.show_lines(self.function_example_lines(ex))

    def set_example_lines(self, ex: examples.SetExample) -> List[str]:
        a = parse_set(ex.a).elements
        b = parse_set(ex.b).elements
        lines = [f"EXAMPLE: {ex.title}",
                 f"A = {format_set(a)}    B = {format_set(b)}", ""]
        for key in [str(k) for k in range(1, 12)]:
            lines += self.set_operation_lines(key, a, b)
        lines += self.power_set_lines("A", a)
        return lines

    def function_example_lines(self, ex: examples.FunctionExample) -> List[str]:
        domain = parse_set(ex.domain).elements
        codomain = parse_set(ex.codomain).elements
        pairs = parse_mapping(ex.mapping)
        lines = [f"EXAMPLE: {ex.title}", f"({ex.note})",
                 f"A = {format_set(domain)}    B = {format_set(codomain)}",
                 f"Mapping typed: {ex.mapping or '(none)'}"]
        built, f = self.build_function_lines(domain, codomain, pairs)
        lines += built
        if f is not None:
            lines.append("")
            lines += self.classification_lines(f, f.classify())
        return lines
