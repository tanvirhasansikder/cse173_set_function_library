# Discrete Set & Function Toolkit

A Python application for finite sets and functions. It computes the twelve standard set operations and decides whether a function *f : A → B* is **injective**, **surjective** or **bijective**, with a written reason for every answer. Each operation is coded from its mathematical definition, and the program is checked by 202 automated tests.

The same engine runs behind two interfaces: a menu-driven command-line program that needs nothing outside Python, and a web app (Streamlit) that draws Venn diagrams and arrow diagrams.

Developed for **CSE173 Discrete Mathematics**, North South University.

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![CLI dependencies](https://img.shields.io/badge/CLI%20dependencies-none-brightgreen) ![Tests](https://img.shields.io/badge/tests-202%20passing-brightgreen) ![License](https://img.shields.io/badge/license-MIT-lightgrey)

**Project report:** [docs/CSE173_Project_Report.pdf](docs/CSE173_Project_Report.pdf)

![The set operations page of the web app](docs/images/01-set-operations.png)

---

## Contents

1. [Quick start](#quick-start)
2. [Introduction](#introduction)
3. [Project objectives](#project-objectives)
4. [Features](#features)
5. [Screenshots](#screenshots)
6. [Mathematical foundations](#mathematical-foundations)
7. [How the definitions become Python](#how-the-definitions-become-python)
8. [Architecture](#architecture)
9. [Project structure](#project-structure)
10. [Installation](#installation)
11. [Usage](#usage)
12. [Input format](#input-format)
13. [Examples](#examples)
14. [Testing](#testing)
15. [Design decisions](#design-decisions)
16. [Limitations](#limitations)
17. [Troubleshooting](#troubleshooting)
18. [Further documentation](#further-documentation)
19. [References](#references)
20. [Contributors](#contributors)
21. [License](#license)

---

## Quick start

```bash
git clone https://github.com/tanvirhasansikder/cse173_set_function_library.git
cd cse173_set_function_library

python main.py                     # command-line program, no installation needed

pip install -r requirements.txt    # web app: install Streamlit once
streamlit run app.py               # opens in the browser at http://localhost:8501

python -m unittest -v              # run the 202 tests
```

On some systems the commands are `python3` and `pip3`.

---

## Introduction

Definitions in set theory are written in the language of logic: "for every x", "there exists an a", "and", "or". Python has a close equivalent for each of these words, so a textbook definition can become a few lines of code that read almost the same way. This project does that for the set operations and function properties taught in CSE173.

The program does not just answer True or False. When a function is not injective, it names two inputs that share an output. When it is not surjective, it lists the elements of the codomain that are never reached. When a mapping is not a function at all, it lists every rule of the definition that the mapping breaks.

## Project objectives

- Implement the twelve set operations from their mathematical definitions, not with Python's built-in set operators.
- Check whether a mapping is a valid function *f : A → B*, and report every rule it breaks.
- Classify valid functions as injective, surjective and bijective, and explain each answer with evidence.
- Provide an interactive command-line interface that handles invalid input without crashing.
- Provide a web interface with diagrams, for classroom demonstrations.
- Keep the mathematics separate from the user interface, so it can be tested on its own.
- Verify correctness with automated tests, including empty sets, duplicate elements, invalid mappings and other edge cases.

## Features

### Set operations

| # | Operation | Notation |
|---|---|---|
| 1 | Union | A ∪ B |
| 2 | Intersection | A ∩ B |
| 3 | Difference | A − B |
| 4 | Reverse difference | B − A |
| 5 | Symmetric difference | A △ B |
| 6 | Subset | A ⊆ B |
| 7 | Proper subset | A ⊂ B |
| 8 | Superset | A ⊇ B |
| 9 | Equality | A = B |
| 10 | Disjoint | A ∩ B = ∅ |
| 11 | Cartesian product | A × B |
| 12 | Power set | 𝒫(A) |

### Function classification

- Validation of the domain, the codomain and the mapping against the four rules of the definition of a function, with every broken rule reported at once.
- Injective, surjective and bijective checks.
- Explanations with evidence: the counterexample to injectivity, the unreached elements B − f(A), and a note on the pigeonhole principle where it applies.
- Correct handling of the empty-set cases, with a note when a property is vacuously true.

### Command-line program

- Main menu, set operations menu, function classification menu, example demonstrations and exit.
- Sets A and B are remembered between visits to the set menu.
- Invalid menu choices, malformed sets and mappings, and numbers that are too long produce a message, and the question is asked again.
- Typing `back` at any set or mapping prompt cancels and returns to the menu without changing what was stored.
- An invalid function never replaces the last valid one.
- No dependencies outside the Python standard library.

### Web app

- Four pages: set operations, function classification, examples and about.
- Results update as you type.
- A Venn diagram that places every element in its region: A only, both, or B only.
- Tabs for the new sets, the relations (✓ / ✗), the Cartesian product as a row-by-column table, and the power set grouped by subset size.
- An arrow diagram of *f*: arrows into an output shared by two or more inputs are **red** (the counterexample to injectivity), and codomain elements that nothing maps to are **amber** (the evidence against surjectivity).
- A gallery of examples, each with a button that opens it in its tool.
- Works offline once Streamlit is installed.

## Screenshots

**Function classification.** The red arrows show f(1) = f(3) = a, so f is not injective. Every element of B is reached, so f is surjective.

![Function classification page](docs/images/06-function-surjective.png)

**An injective function that is not surjective.** The element c (amber) is never reached.

![Injective but not surjective](docs/images/07-function-injective.png)

**A mapping that is not a function.** The input 1 has two outputs, so no classification is shown.

![Rejected mapping](docs/images/09-invalid-mapping.png)

**Relations and the power set.**

![Relations tab](docs/images/02-relations.png)

![Power set tab](docs/images/04-power.png)

**The examples gallery**, including the empty-set edge cases.

![Examples page](docs/images/10-examples.png)

**The command-line program** classifying the same function. Typed input is shown in yellow.

![Command-line session](docs/images/11-cli-session.png)

More screenshots are in [`docs/images`](docs/images).

## Mathematical foundations

### Set operations

All sets are finite.

| Operation | Definition |
|---|---|
| Union | A ∪ B = {x \| x ∈ A ∨ x ∈ B} |
| Intersection | A ∩ B = {x \| x ∈ A ∧ x ∈ B} |
| Difference | A − B = {x \| x ∈ A ∧ x ∉ B} |
| Reverse difference | B − A = {x \| x ∈ B ∧ x ∉ A} |
| Symmetric difference | A △ B = (A − B) ∪ (B − A) |
| Subset | A ⊆ B ⇔ ∀x (x ∈ A → x ∈ B) |
| Proper subset | A ⊂ B ⇔ A ⊆ B ∧ A ≠ B |
| Superset | A ⊇ B ⇔ B ⊆ A |
| Equality | A = B ⇔ A ⊆ B ∧ B ⊆ A |
| Disjoint | A ∩ B = ∅ ⇔ ¬∃x (x ∈ A ∧ x ∈ B) |
| Cartesian product | A × B = {(a, b) \| a ∈ A ∧ b ∈ B}, so \|A × B\| = \|A\| · \|B\| |
| Power set | 𝒫(A) = {S \| S ⊆ A}, so \|𝒫(A)\| = 2^\|A\| |

The power set is built by doubling. Start with {∅}. For each element *x*, copy every subset found so far and add *x* to the copy. Each element doubles the collection, so a set of *n* elements has 2ⁿ subsets.

### Functions

A **function** *f : A → B* is a relation *f ⊆ A × B* in which every element of *A* is paired with **exactly one** element of *B*. A mapping is accepted only if it satisfies four rules:

1. Every input belongs to the domain *A*.
2. Every output belongs to the codomain *B*.
3. No input is mapped to two different outputs (the function is **well defined**).
4. Every element of *A* has an output (the function is **total**).

| Property | Also called | Definition | How it is checked |
|---|---|---|---|
| Injective | one-to-one | ∀a₁, a₂ ∈ A: f(a₁) = f(a₂) → a₁ = a₂ | Group the inputs by output; no output may have two or more inputs. |
| Surjective | onto | ∀b ∈ B ∃a ∈ A: f(a) = b | The image f(A) must equal B; the unreached elements are B − f(A). |
| Bijective | one-to-one correspondence | injective ∧ surjective | Both checks succeed. |

For finite sets, the **pigeonhole principle** gives quick necessary conditions: if |A| > |B| no injection exists, and if |A| < |B| no surjection exists. Equal sizes guarantee neither property, so the program always decides by checking the definition. It mentions the pigeonhole principle only in its explanations.

### Edge cases

Most edge cases come from **vacuous truth**: a statement "for every x in ∅, ..." is true, because there is no x that could make it false.

| Case | Result | Reason |
|---|---|---|
| ∅ ⊆ B | True for every B | no element of ∅ can fail to be in B |
| ∅ ⊂ ∅ | False | no set is a proper subset of itself |
| ∅ and ∅ disjoint | True | they share no element |
| 𝒫(∅) | {∅}, one element | ∅ is a subset of itself |
| A × ∅ | ∅ | there is nothing to pair with |
| f : ∅ → ∅ | a function, and bijective | no inputs can collide, and no outputs need reaching |
| f : ∅ → B, B ≠ ∅ | injective, not surjective | the elements of B are never reached |
| f : A → ∅, A ≠ ∅ | no function exists | the elements of A have nowhere to go; reported in one message |
| {1, 1, 2} | {1, 2} | a set lists each element once; the user is told about the duplicate |

## How the definitions become Python

Every operation uses only membership tests, with this correspondence:

| Logic | Python |
|---|---|
| x ∈ A, x ∉ A | `x in A`, `x not in A` |
| ∧, ∨, ¬ | `and`, `or`, `not` |
| ∀x P(x) | `all(P(x) for x in ...)` |
| ∃x P(x) | `any(P(x) for x in ...)` |
| {x \| x ∈ A ∧ P(x)} | `frozenset(x for x in A if P(x))` |

For example:

```python
def is_subset(a, b):
    """A ⊆ B  ⇔  ∀x (x ∈ A → x ∈ B)"""
    return all(x in b for x in a)


def are_disjoint(a, b):
    """¬∃x (x ∈ A ∧ x ∈ B)"""
    return not any(x in b for x in a)


def are_equal(a, b):
    """A = B  ⇔  A ⊆ B ∧ B ⊆ A"""
    return is_subset(a, b) and is_subset(b, a)
```

When A is empty, `all()` has nothing to check and returns `True`. This is exactly the vacuous truth that makes ∅ a subset of every set.

Python's own operators (`|`, `&`, `-`, `^`, `<=`, `<`, `>=`, `==`, `isdisjoint`) are used only in the tests, as an independent check that the definition-based code gives the same answers.

## Architecture

![Module structure](docs/images/00-architecture.png)

The code is organised in layers, and data moves through them in one direction:

```
User text ──► parser ──► core (set_operations, functions) ──► formatter / diagrams ──► cli or app ──► screen
```

| Layer | Module | Responsibility |
|---|---|---|
| Core | `set_operations.py` | The twelve set operations as plain functions |
| Core | `functions.py` | The `Function` class: validation of a mapping, image, and classification |
| Core | `exceptions.py` | `ToolkitError` and its subclasses `ParseError` and `InvalidFunctionError` |
| Input | `parser.py` | Turns text such as `{1, 2, 3}` and `1->a, 2->b` into Python objects |
| Output | `formatter.py` | Sorted, readable output and the written explanation of each verdict |
| Output | `diagrams.py` | SVG Venn diagrams and arrow diagrams for the web app |
| Data | `examples.py` | Preset sets and functions used in the demonstrations |
| Interface | `cli.py`, `main.py` | The menu-driven command-line program |
| Interface | `app.py` | The Streamlit web app |

The core modules never read input or print, so they can be tested without a keyboard or a screen. Neither interface contains any mathematics. The web app reads the names, notation and definitions of the operations from the same table in `cli.py` that the command-line menus use, so the two interfaces cannot give different answers.

## Project structure

```
discrete-set-toolkit/
├── main.py                    # Command-line program: python main.py
├── app.py                     # Web app: streamlit run app.py
├── requirements.txt           # Streamlit, needed only for the web app
├── LICENSE                    # MIT License
├── .gitignore
├── .streamlit/
│   └── config.toml            # Web app colours and settings
├── toolkit/
│   ├── __init__.py
│   ├── set_operations.py      # The 12 set operations
│   ├── functions.py           # Function class and classification
│   ├── exceptions.py          # ToolkitError, ParseError, InvalidFunctionError
│   ├── parser.py              # User text -> Python objects
│   ├── formatter.py           # Results -> readable text and explanations
│   ├── diagrams.py            # Results -> SVG Venn and arrow diagrams
│   ├── examples.py            # Preset demonstration data
│   └── cli.py                 # Interactive menus
├── tests/                     # 202 unittest tests in 7 files
│   ├── test_set_operations.py
│   ├── test_functions.py
│   ├── test_cli.py
│   ├── test_parser.py
│   ├── test_formatter.py
│   ├── test_app.py
│   └── test_diagrams.py
└── docs/
    ├── CSE173_Project_Report.pdf  # Final project report
    ├── DEMO_GUIDE.md          # How to present the project
    ├── SAMPLE_OUTPUT.md       # Captured program sessions
    └── images/                # Screenshots and the architecture diagram
```

## Installation

### Requirements

| Part | Python | Packages |
|---|---|---|
| Command-line program and its tests | 3.8 or newer | none |
| Web app and its tests | 3.9 or newer | Streamlit 1.33 or newer |

### Steps

```bash
git clone https://github.com/tanvirhasansikder/cse173_set_function_library.git
cd cse173_set_function_library
```

The command-line program is ready to run. For the web app, install Streamlit once, while you have an internet connection:

```bash
pip install -r requirements.txt
```

Optionally, use a virtual environment so Streamlit is installed only for this project:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS and Linux
pip install -r requirements.txt
```

## Usage

### Web app

```bash
streamlit run app.py
```

The app opens in the browser at `http://localhost:8501`. Choose a page in the sidebar:

| Page | What it shows |
|---|---|
| Set operations | Input boxes for A and B, a Venn diagram, and tabs for the new sets, the relations, the Cartesian product as a table, and the power set grouped by size |
| Function classification | A list of ready-made examples, boxes for the domain, codomain and mapping, an arrow diagram of *f*, and the three verdicts with explanations; an invalid mapping is listed problem by problem instead |
| Examples | Every preset case, each with a button that opens it in its tool |
| About | How the program is organised and how the definitions become Python |

Diagrams are drawn for sets of up to 20 elements, and A × B is shown as a table for sets of up to 10 elements each.

### Command-line program

```bash
python main.py
```

```
============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
```

- **Set operations:** enter A and B, then choose any of the twelve operations by number. Option 13 enters new sets.
- **Function classification:** option 1 enters a function (domain, codomain, mapping). Options 2 to 4 run one check each, and option 5 runs all three.
- **Example demonstrations:** runs all twelve operations on sample sets, the four kinds of function with the empty-set edge cases, and five mappings that are not functions.

## Input format

| What | Format | Examples |
|---|---|---|
| Set | Elements in braces, separated by commas | `{1, 2, 3}`, `{apple, 7, x}`, `{}` for ∅ |
| Mapping | `input->output` pairs, separated by commas | `1->a, 2->b, 3->a` |

**Element rules**

- A token made only of the ASCII digits `0` to `9`, optionally starting with `+` or `-`, is an integer: `7`, `-3`, `+5`. Numbers may have at most 4300 digits, which matches Python's own limit.
- Anything else is a word: `apple`, `x1`, `3.5`, `[1]`. Digits from other scripts, such as the Bengali `৩`, are also words, so `{3, ৩}` has two elements.
- Elements cannot contain spaces, commas, braces `{ }`, parentheses `( )` or `->`.
- Duplicates are removed, and the user is told which ones: `{1, 1, 2}` becomes `{1, 2}`.
- Repeating an identical pair in a mapping (`1->a, 1->a`) is allowed. Giving one input two outputs (`1->a, 1->b`) is reported as not well defined.

**Cancelling (command line).** Type `back` at any set or mapping prompt.

**Display limits.** Results are always computed in full, but two can be too long to show:

- The power set is listed only for sets of at most 10 elements (2¹⁰ = 1024 subsets).
- A Cartesian product of more than 50 ordered pairs shows its first 50 pairs in sorted order, followed by the total |A × B|.

## Examples

All results below were produced by the program.

### Set operations

| A | B | A ∪ B | A ∩ B | A − B | B − A | A △ B | \|A × B\| | \|𝒫(A)\| |
|---|---|---|---|---|---|---|---|---|
| {1, 2, 3, 4} | {3, 4, 5} | {1, 2, 3, 4, 5} | {3, 4} | {1, 2} | {5} | {1, 2, 5} | 12 | 16 |
| {1, 2} | {1, 2, 3} | {1, 2, 3} | {1, 2} | ∅ | {3} | {3} | 6 | 4 |
| {a, b} | {1, 2} | {1, 2, a, b} | ∅ | {a, b} | {1, 2} | {1, 2, a, b} | 4 | 4 |
| ∅ | {1, 2} | {1, 2} | ∅ | ∅ | {1, 2} | {1, 2} | 0 | 1 |

| A | B | A ⊆ B | A ⊂ B | A ⊇ B | A = B | Disjoint |
|---|---|---|---|---|---|---|
| {1, 2, 3, 4} | {3, 4, 5} | False | False | False | False | False |
| {1, 2} | {1, 2, 3} | True | True | False | False | False |
| {1, 2} | {2, 1} | True | False | True | True | False |
| {a, b} | {1, 2} | False | False | False | False | True |
| ∅ | {1, 2} | True | True | False | False | True |

### Function classification

| A | B | Mapping | Injective | Surjective | Bijective | Evidence |
|---|---|---|---|---|---|---|
| {1, 2} | {a, b, c} | 1→a, 2→b | Yes | No | No | B − f(A) = {c} |
| {1, 2, 3} | {a, b} | 1→a, 2→b, 3→a | No | Yes | No | f(1) = f(3) = a, but 1 ≠ 3 |
| {1, 2, 3} | {a, b, c} | 1→c, 2→a, 3→b | Yes | Yes | Yes | f(A) = B, no collisions |
| {1, 2} | {a, b} | 1→a, 2→a | No | No | No | f(1) = f(2) = a; B − f(A) = {b} |
| ∅ | ∅ | none | Yes | Yes | Yes | vacuously true |
| ∅ | {a} | none | Yes | No | No | B − f(A) = {a} |

Command-line output for the second function:

```
Injective? NO
f is NOT injective: different inputs share an output.
  Counterexample: f(1) = f(3) = a, but 1 ≠ 3.
  (Pigeonhole principle: |A| = 3 > |B| = 2, so no function A → B can be injective.)

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {a, b} = B

Bijective? NO
f is NOT bijective, because it is not injective.
```

### A rejected mapping

With A = {1, 2, 3} and B = {a, b}, the mapping `1->a, 1->b, 2->z, 4->a` breaks every rule:

```
This mapping is NOT a valid function f: A → B:
  - output z of f(2) is not in the codomain
  - input 4 is not in the domain
  - f(1) is not well-defined: it is mapped to both a and b
  - domain element 3 has no image
Definition: every element of A must be mapped to exactly one element of B.
```

### A large Cartesian product (A = B = {0, 1, ..., 9})

```
Result: A × B has 100 ordered pairs; showing the first 50 in sorted order:
{(0, 0), (0, 1), (0, 2), ..., (4, 8), (4, 9), ...}
|A × B| = |A| · |B| = 10 · 10 = 100
```

(The program prints all 50 preview pairs; they are shortened here.) Full sessions are in [`docs/SAMPLE_OUTPUT.md`](docs/SAMPLE_OUTPUT.md).

## Testing

The tests use Python's built-in `unittest`. From the project root:

```bash
python -m unittest -v
```

`pytest` runs the same suite unchanged: `python -m pytest`.

| Test file | Tests | What it checks |
|---|---|---|
| `test_set_operations.py` | 49 | Every operation: hand-worked examples, empty sets, duplicates, comparison with Python's operators, laws of set theory |
| `test_functions.py` | 34 | The four validation rules, the four kinds of function, edge cases with ∅, and every function between small sets |
| `test_cli.py` | 31 | Scripted menu sessions, invalid choices, end of input, cancelling with `back`, keeping a valid function, display limits, and the result of each relation menu option |
| `test_parser.py` | 27 | Valid and malformed sets and mappings, the ASCII-digit rule and the 4300-digit limit |
| `test_formatter.py` | 26 | Sorted output, previews of long results, and the wording of explanations |
| `test_app.py` | 20 | The web app, run without a browser by Streamlit's `AppTest` |
| `test_diagrams.py` | 15 | Well-formed SVG, elements in the right Venn region, and the colouring of arrows |
| **Total** | **202** | |

### Kinds of test

- **Example tests** check small cases worked out by hand, such as {1, 2, 3} ∪ {3, 4} = {1, 2, 3, 4}.
- **Edge-case tests** give every case in the edge-case table its own test.
- **Oracle tests** compare each set operation and relation with Python's built-in operators on 200 pairs of random sets, generated with a fixed seed so every run uses the same sets.
- **Identity tests** check laws of set theory on the same 200 pairs, for example |A ∪ B| = |A| + |B| − |A ∩ B| and A △ B = (A ∪ B) − (A ∩ B).
- **Exhaustive tests** build every function from an n-element set to an m-element set for n and m from 0 to 4, classify each one, and compare the totals with the counting formulas: mⁿ functions, m!/(m−n)! injections, n! bijections when n = m, and Σₖ (−1)ᵏ C(m, k) (m−k)ⁿ surjections.
- **Interface tests** play scripted sessions of the command-line program and run the web app headlessly.

### Results

| Environment | Date run | Result |
|---|---|---|
| Python 3.13, without Streamlit | 13 December 2026 | 182 passed, 20 web-app tests skipped |
| Python 3.13 with Streamlit 1.68 | 13 December 2026 | 202 passed |
| Python 3.8, 3.11 and 3.12, without Streamlit | 2 November 2026 | 182 passed, 20 web-app tests skipped |
| Python 3.13 with Streamlit 1.66 | 2 November 2026 | 202 passed |
| Python 3.9 with Streamlit 1.33 | 2 November 2026 | 202 passed |

Without Streamlit installed, the 20 web-app tests are skipped automatically and everything else still runs.

### Checking the tests (mutation testing)

Passing tests prove little if they would also pass on wrong code. To check this, 39 deliberate bugs were put into the source one at a time, for example a proper subset allowed to equal its superset, ∅ left out of the power set, the totality rule switched off, and a menu option wired to the wrong relation. The suite failed for all 39. A 40th change that does nothing was included as a control, and the suite passed, as expected. Five similar bugs in the web app, such as an inverted True/False verdict, were also all caught.

This shows that the tests catch these kinds of mistakes. It does not prove that the program has no bugs.

## Design decisions

- **Definitions instead of built-in operators.** Writing `A | B` would hide the mathematics. The operations are written from their definitions, and the built-in operators are used only in the tests, as an independent check.
- **`frozenset` everywhere.** A frozenset cannot be changed, so no operation can alter its inputs: computing A ∪ B leaves A as it was. It can also be an element of another set, which the power set needs.
- **Plain functions for set operations, a class for functions.** The set operations hold no state. A mathematical function has a domain, a codomain and a mapping that must obey rules, so the `Function` class checks them once in its constructor. Its domain and codomain are read-only afterwards, so a checked function cannot become invalid.
- **Mappings are lists of pairs, not dictionaries.** A dictionary keeps one value per key, so `1->a, 1->b` would silently become `1->b` and the conflict could never be reported.
- **Results carry evidence.** Each classification returns a `ClassificationResult` holding the answer, the colliding inputs and the unreached elements. The formatter writes the explanation from that evidence, and the diagrams colour the same elements.
- **User errors are separate from bugs.** Invalid input raises a `ToolkitError`, which the interfaces catch and show as a message. Any other exception is a programming error and is allowed to stop the program, so bugs are noticed.
- **Sorted output.** Python does not guarantee the order of a set's elements, so all output is sorted (numbers before words) and is the same on every run.

## Limitations

- Only finite sets of numbers and words can be typed. Nested sets and ordered pairs cannot be entered, although the program produces them as results (power sets and Cartesian products).
- Results are computed in full before any display limit applies, so two sets of several thousand elements each would make the Cartesian product slow.
- The number `7` and the word `"7"` would print the same way. The parser always reads `7` as a number, so this can only happen when the core is called from code.
- The program was tested on Linux. How the mathematical symbols look in a Windows console depends on its font.

## Troubleshooting

| Problem | Fix |
|---|---|
| `python` is not recognised | Use `python3`, or `py` on Windows. |
| `streamlit` is not recognised | Run `pip install -r requirements.txt`, or start the app with `python -m streamlit run app.py`. |
| Symbols such as ∪ or ∅ appear as boxes in the terminal | The console font lacks them. Use Windows Terminal or another font; the calculations are not affected. |
| `OK (skipped=20)` when running the tests | Streamlit is not installed, so the web-app tests are skipped. Install it to run all 202. |
| The web app does not open in the browser | Open `http://localhost:8501` yourself. |

## Further documentation

- [`docs/CSE173_Project_Report.pdf`](docs/CSE173_Project_Report.pdf): the final project report, with the mathematical background, design, implementation, testing and results.
- [`docs/DEMO_GUIDE.md`](docs/DEMO_GUIDE.md): a timed demonstration script for the web app and the command-line program, an explanation of each module, and answers to likely examiner questions.
- [`docs/SAMPLE_OUTPUT.md`](docs/SAMPLE_OUTPUT.md): complete command-line sessions captured from the program.

## References

1. K. H. Rosen, *Discrete Mathematics and Its Applications*, 8th ed. McGraw-Hill, 2019. Chapter 2: Sets, Functions, Sequences, Sums, and Matrices.
2. Python Software Foundation, [Set types: set and frozenset](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset).
3. Python Software Foundation, [unittest: Unit testing framework](https://docs.python.org/3/library/unittest.html).
4. Streamlit, [App testing](https://docs.streamlit.io/develop/concepts/app-testing).

## Contributors

| Name | Student ID | Role |
|---|---|---|
| Md Tanvir Hasan Sikder | 2212649042 | Design, implementation, testing, documentation |

Course: CSE173 Discrete Mathematics, North South University
Instructor: *(Dr. Mohammad Shifat-E-Rabbi [MSRb])*

## License

Released under the [MIT License](LICENSE).
