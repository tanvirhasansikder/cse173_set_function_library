# Demonstration Guide

A plan for presenting the project in about 10–12 minutes, followed by explanations of every module and answers to questions an examiner is likely to ask.

There are two ways to present. **The web app** (`streamlit run app.py`) is the most visual and is described first. **The command-line program** (`python main.py`) has the same features. Showing it briefly at the end proves that both interfaces use the same engine. The CLI demo script further down still works if you prefer it, or if the web app can't be installed.

---

## Before the demo

- [ ] On the presentation laptop, run `pip install -r requirements.txt` **while you have internet**. After that, the app needs no connection.
- [ ] Start the app once with `streamlit run app.py` and check that it opens in the browser. Use full screen and zoom the browser (Ctrl + plus) so people at the back can read the diagrams.
- [ ] Run `python -m unittest -v` once. With Streamlit installed it should end with `Ran 202 tests ... OK`; without it, `OK (skipped=20)`.
- [ ] Open a terminal in the project folder, with a large font.
- [ ] On Windows, use **Windows Terminal** or PowerShell. The program prints symbols such as ∪ ∩ ⊆ ∅. **Check this on your own laptop before the demo:** the project was tested on Linux only, so the symbols' appearance on Windows has not been verified. If a symbol shows as a box, the console font lacks it; that affects only how the symbol looks, not any calculation.
- [ ] Have `toolkit/set_operations.py` and `toolkit/functions.py` open in an editor to show code.

---

## Web app demo script (about 10 minutes)

### 1. Introduction (1 min)

Open the app on the **Set operations** page.

> "This toolkit implements the twelve set operations and classifies functions as injective, surjective or bijective. Every result on this page comes from Python functions written directly from the mathematical definitions."

### 2. Set operations (3 min)

1. Point at the Venn diagram: *"Each element is drawn in its region: A only, both, or B only."*
2. Type `{1, 1, 2}` into A. Show the duplicate notice: *"A set lists each element once."*
3. Type `1, 2` (no braces). Show the error message: *"Bad input gives a message, never a crash."* Then type `{1, 2}`.
4. Set B to `{1, 2, 3}`. Open the **Relations** tab: subset and proper subset are ✓, superset and equality ✗. Change B to `{2, 1}`: now equality is ✓ and proper subset is ✗. *"A set is never a proper subset of itself."*
5. **Cartesian product** tab: *"Each row is an element of A, each column an element of B, and the size is |A| · |B|."*
6. **Power set** tab: *"Subsets are grouped by size. Adding up C(n, k) over all sizes gives 2ⁿ."*
7. Set A to `{}`: *"The empty set is a subset of every set, by vacuous truth."*

### 3. Function classification (3 min)

Go to **Function classification**. The example *Surjective but not injective* is loaded.

> "The red arrows are the counterexample to injectivity: 1 and 3 both go to a. Every element of B is reached, so f is surjective."

Choose **Injective but not surjective** from the example list: *"Now c is drawn in amber because nothing maps to it."* Then choose **Bijective**: *"No red, no amber. Every element of B is hit exactly once, so f has an inverse."*

Type an invalid mapping such as `1->a, 1->b` into the mapping box:

> "This is not a function at all: 1 is sent to two places and 2 and 3 are sent nowhere. The program checks the definition of a function before it classifies anything."

### 4. Edge cases and examples (1 min)

Open **Examples**. Show *the empty function f: ∅ → ∅* (bijective, vacuously) and the five mappings that are not functions. Click **Open in function classification** on one of them to show that it loads into the tool.

### 5. Same engine, tested (2 min)

In the terminal, run `python main.py`, do one set operation, then exit. *"The web page and this command-line program call the same modules, so they always agree."* Then run `python -m unittest` and use the talking points in step 6 of the CLI script below.

---

## Command-line demo script

### 1. Introduction (1 min)

> "This toolkit implements the twelve set operations and classifies functions as injective, surjective or bijective. Every operation is written directly from its mathematical definition, and every classification is explained with evidence."

### 2. Architecture (2 min)

Show the folder structure and explain the three layers:

```
User text ──► parser ──► core (set_operations, functions) ──► formatter / diagrams ──► cli or app
```

Key sentence:

> "The mathematics never prints or reads anything. That separation is what makes it possible to test the core automatically."

### 3. Set operations, live (3 min)

Run `python main.py` → **1** (Set operations).

1. Type `1, 2, 3` (no braces) to show that bad input is rejected politely.
2. Type `{1, 2, 3, 3}` to show the duplicate notice. Say: *"A set records membership, not multiplicity, so {1, 2, 3, 3} = {1, 2, 3}."*
3. For B, type `{3, 4, 5}`.
4. Run **1** (union), **5** (symmetric difference), **11** (Cartesian product, point out |A × B| = 3 · 3 = 9), **12** → `A` (power set, point out 2³ = 8).
5. Choose **13**, enter A = `{}` and B = `{1, 2}`, then run **6** (subset → True). Say: *"The empty set is a subset of every set. This is vacuous truth: there is no element of ∅ that could fail the test."*

Then show this code in `set_operations.py`:

```python
def is_subset(a, b):
    """A ⊆ B  ⇔  ∀x (x ∈ A → x ∈ B)"""
    return all(x in b for x in a)
```

> "The universal quantifier ∀ becomes `all()`. When A is empty, `all()` of nothing is True, exactly like vacuous truth in logic."

### 4. Function classification, live (3 min)

Main menu → **2** → **1**:

- A = `{1, 2, 3}`, B = `{a, b}`, mapping `1->a, 2->b, 3->a` → **5**.
- Explain the output: the counterexample f(1) = f(3) = a breaks injectivity, and f(A) = B makes it surjective.

Then show validation with an invalid mapping: **1**, A = `{1, 2, 3}`, B = `{a, b}`, mapping `1->a, 1->b, 2->z, 4->a`. The program lists four separate problems, then says the earlier function is still in use. Say:

> "A function must assign every element of A to exactly one element of B. This mapping breaks every part of that definition, and the program reports each violation. Because it is not a function, the program keeps the last valid one."

Optional: start option **1** again and type `back` at any prompt to show that an entry can be cancelled.

### 5. Examples menu (1 min)

Main menu → **3** → **2**. Scroll to the two edge cases: f : ∅ → ∅ is bijective, and f : ∅ → {a} is injective but not surjective.

### 6. Testing (2 min)

Run:

```bash
python -m unittest -v
```

It should end with `Ran 202 tests ... OK` (or `OK (skipped=20)` if Streamlit is not installed: those 20 tests are for the web app). Talk about these points:

1. **Oracle tests:** "Each set operation is compared against Python's built-in operators on 200 random pairs of sets."
2. **Exhaustive tests:** "The program classifies *every* possible function between sets of size 0 to 4, and the totals match the counting formulas: m!/(m−n)! injections, n! bijections, and the inclusion–exclusion formula for surjections."
3. **Laws of set theory:** "The tests check identities such as |A ∪ B| = |A| + |B| − |A ∩ B|."
4. **Choosing good test data:** "To check that each menu option calls the right relation, we test on sets like A = {1}, B = {1, 2}, where subset is True but superset and equality are False. Our first version tested only sets where every relation was False, so a wrong menu wiring would have gone unnoticed. An audit found that, and we fixed it."

---

## What each module does

| Module | Purpose | Why it is needed |
|---|---|---|
| `exceptions.py` | Defines `ToolkitError`, `ParseError`, `InvalidFunctionError` | Separates user mistakes (shown politely) from programming bugs (should crash) |
| `set_operations.py` | The 12 set operations as pure functions | The mathematical core of Feature A |
| `functions.py` | `Function` class, validation, classification | The mathematical core of Feature B |
| `parser.py` | Converts text like `{1, 2}` and `1->a` into Python objects | Users type text; the core works with sets and pairs |
| `formatter.py` | Converts results into readable text, sorted consistently | Python does not guarantee set order; sorting keeps output stable |
| `examples.py` | Preset demonstration data | Lets the demo show every case without typing |
| `diagrams.py` | Draws the Venn and arrow diagrams as SVG | Gives the web app pictures; it only draws results computed by the core |
| `cli.py` | Menus and the input/output loop | Feature C; contains no mathematics |
| `app.py` | The web app's pages and layout | A second interface for demonstrations; contains no mathematics |
| `main.py` | Starts the program | Keeps the package importable by tests without launching menus |

## How the program works internally

1. `main.py` creates a `ToolkitCLI` and calls `run()`.
2. The CLI shows a menu and reads a choice. Invalid choices are rejected and asked again.
3. When the user types a set, `parse_set` checks the braces, splits on commas, converts ASCII-digit numbers to `int`, and records duplicates. Any problem becomes a `ParseError`, which the CLI shows as a message before asking again. Typing `back` cancels the entry.
4. The CLI calls a core function, for example `union(A, B)`, which returns a new `frozenset`.
5. `format_set` sorts the elements and builds the display string. The CLI prints it.
6. For functions, `parse_mapping` produces a list of pairs. The `Function` constructor checks the four rules and either raises `InvalidFunctionError` with all the problems (one message per problem) or stores the mapping. The domain and codomain are read-only afterwards, so a validated function stays valid.
7. `is_injective()` groups inputs by output (`preimages`); any output with two or more inputs is a collision. `is_surjective()` computes B − f(A). Each returns a `ClassificationResult`.
8. `explain()` in the formatter turns that result into the sentences the user reads.

---

## Questions an examiner may ask

**Why didn't you just use Python's `|` and `&` operators?**
Because the goal is to show how each definition becomes code. The built-in operators are used in the tests as an independent check that the implementation is correct.

**Why `frozenset` instead of `set`?**
A `frozenset` is immutable, so operations cannot change their inputs, matching mathematics. It is also hashable, so a set can contain sets, which the power set needs.

**Why is the set operations module not a class?**
The operations have no state. A class would add structure without adding meaning. `Function` is a class because it has state (domain, codomain, mapping) and rules that state must satisfy.

**Why does the parser return a list of pairs instead of a dictionary?**
A dictionary keeps only one value per key. `{1: 'a', 1: 'b'}` becomes `{1: 'b'}` before anyone can notice the conflict, so a mapping that is not well-defined would be accepted.

**How does the power set algorithm work, and why does it give 2ⁿ subsets?**
Start with {∅}. For each element x, copy every subset found so far and add x to the copy. Each element doubles the count, so n elements give 2ⁿ subsets.

**Is f : ∅ → ∅ really a function? Is it bijective?**
Yes. The empty relation assigns every element of ∅ (there are none) to exactly one output, so it is a function. There are no two inputs to collide (injective) and no codomain elements to reach (surjective), so it is bijective.

**Why is the empty set a subset of every set?**
A ⊆ B means "for all x, if x ∈ A then x ∈ B". When A = ∅ there is no x that could make the statement false, so it is vacuously true.

**If |A| = |B|, is every function A → B a bijection?**
No. f : {1, 2} → {a, b} with 1→a, 2→a has |A| = |B| but is neither injective nor surjective. For finite sets with |A| = |B|, however, injective, surjective and bijective are all equivalent, which the exhaustive tests confirm.

**How do you know the tests actually catch mistakes?**
By mutation testing: 39 deliberate bugs were put into the code one at a time (for example, allowing a proper subset to equal its superset, leaving ∅ out of the power set, or wiring a menu option to the wrong relation), and the test suite failed for every one. A first round of this found three bugs the tests missed, all in the menu layer, so new tests were added. This shows the tests catch these kinds of mistakes; it does not prove the program is bug-free.

**What happens with very large sets?**
All operations are computed in full, but two displays are limited. The power set is listed only for sets with at most 10 elements, because 2¹¹ = 2048 lines is no longer readable. A Cartesian product with more than 50 pairs shows its first 50 pairs and the total |A × B|. Numbers longer than 4300 digits are rejected with a message, matching Python's own limit.

**Why is there a web app, and does it duplicate the mathematics?**
It does not. `app.py` only arranges the page: every result comes from the same `set_operations`, `functions`, `parser` and `formatter` modules the CLI uses, and the operation names and definitions come from the same table in `cli.py`. The web app's own tests check that each relation row shows the right verdict. Streamlit is needed only for the web app; the command-line program still needs nothing outside Python.

**How are the red arrows chosen?**
The diagram asks the `Function` object for its injectivity result, whose evidence is the set of outputs reached by two or more inputs. Every arrow into one of those outputs is drawn in red. The amber elements are the surjectivity evidence, B − f(A). The picture is drawn from the same evidence the text explanation uses.

**Why is the Bengali digit ৩ not treated as 3?**
Only the ASCII digits 0–9 make numbers. This keeps the rule simple and predictable: `{3, ৩}` has two elements. Recognising other digit systems would be a separate feature.

**What are the limitations?**
Only finite sets of numbers and words can be typed. Nested sets cannot be entered, although the program produces them internally (power sets). Infinite sets cannot be represented in a computer this way. The number `7` and the word `"7"` would display identically, but the parser always reads `7` as a number, so this cannot happen from the keyboard.
