# Individual contribution: Md Tanvir Hasan Sikder

**Student ID:** 2212649042
**Course:** CSE173 Discrete Mathematics, North South University
**Project:** Discrete Set & Function Toolkit
**My part:** integration, web user interface, command-line interface, and the final project

This branch contains only the files I wrote for the group project. The complete, runnable program is on the [`main` branch](https://github.com/tanvirhasansikder/cse173_set_function_library/tree/main).

---

## What I built

My part connects the mathematical modules written by my teammates to the user. I built both ways of using the program, the command-line menus and the web app, and I assembled the modules into the final project.

![Function classification page of the web app](https://raw.githubusercontent.com/tanvirhasansikder/cse173_set_function_library/main/docs/images/06-function-surjective.png)

## My files

| File | Lines | What it does |
|---|---|---|
| `app.py` | 508 | The Streamlit web app: four pages (set operations, function classification, examples, about), a Venn diagram, an arrow diagram of *f*, and results that update as the user types |
| `toolkit/cli.py` | 442 | The interactive command-line program: main menu, set operations menu, function classification menu, example demonstrations and exit |
| `toolkit/formatter.py` | 182 | Turns results into readable, sorted output and writes the explanation of each verdict, such as "f(1) = f(3) = a, but 1 ≠ 3" |
| `toolkit/examples.py` | 94 | Preset sets and functions used in the demonstrations, including the empty-set edge cases and five mappings that are not functions |
| `main.py` | 21 | Starts the command-line program |
| `requirements.txt` | | Streamlit, needed only for the web app |
| `.streamlit/config.toml` | | The web app's colours and settings |

### Tests

| File | Lines | Tests | What it checks |
|---|---|---|---|
| `tests/test_cli.py` | 303 | 31 | Scripted menu sessions, invalid menu choices, cancelling with `back`, keeping a valid function after an invalid entry, display limits, and the result of every relation menu option |
| `tests/test_formatter.py` | 161 | 26 | Sorted output, previews of long results, and the wording of every explanation, including the empty-set cases |
| `tests/test_app.py` | 207 | 20 | The web app, run without a browser using Streamlit's `AppTest`: every page renders, results follow the input, errors are shown instead of crashing, and the examples load |

My 77 tests are part of the project's 202, which all pass on the `main` branch.

### Documentation

| File | What it contains |
|---|---|
| `docs/DEMO_GUIDE.md` | A timed demonstration script for the web app and the command-line program, and answers to likely examiner questions |
| `docs/SAMPLE_OUTPUT.md` | Complete command-line sessions captured from the program |

## Features I implemented

**Command-line program**

- Menus for all twelve set operations and the three function checks.
- Sets A and B are remembered between visits to the set menu.
- Invalid menu choices, badly typed sets and mappings, and numbers that are too long show a message, and the question is asked again. The program never crashes on user input.
- Typing `back` at any input prompt cancels without changing what was stored.
- An invalid function never replaces the last valid one.
- Long results are limited: the power set is listed for sets of up to 10 elements, and a Cartesian product of more than 50 pairs shows its first 50 and the total.

**Web app**

- A Venn diagram that places each element in its region.
- Tabs for the new sets, the relations (✓ / ✗), the Cartesian product as a table, and the power set grouped by subset size.
- An arrow diagram of *f* in which arrows into a shared output are red (the counterexample to injectivity) and unreached elements of B are amber (the evidence against surjectivity).
- A gallery of examples, each with a button that opens it in its tool.

**Explanations (formatter)**

Every verdict comes with its reason: the counterexample to injectivity, the unreached elements B − f(A), a note on the pigeonhole principle where it applies, and a "vacuously true" note for the empty-set cases.

![Command-line session](https://raw.githubusercontent.com/tanvirhasansikder/cse173_set_function_library/main/docs/images/11-cli-session.png)

## How my part fits with the rest

```
User text ──► parser ──► set_operations, functions ──► formatter / diagrams ──► cli or app ──► screen
                                                        (mine)                  (mine)
```

My interface files contain no mathematics. They call the modules written by my teammates:

| Module (teammates) | Used by my code for |
|---|---|
| `toolkit/parser.py` | Reading sets and mappings typed by the user |
| `toolkit/set_operations.py` | The twelve set operations |
| `toolkit/functions.py` | Checking that a mapping is a function and classifying it |
| `toolkit/diagrams.py` | Drawing the Venn and arrow diagrams |
| `toolkit/exceptions.py` | Telling user mistakes apart from programming errors |

Because the web app and the command-line program use the same modules, and the web app reads its operation names and definitions from the same table in `cli.py`, the two interfaces always give the same answers.

## How to run

The files on this branch need my teammates' modules to run, so use the `main` branch:

```bash
git clone https://github.com/tanvirhasansikder/cse173_set_function_library.git
cd cse173_set_function_library

python main.py                     # command-line program

pip install -r requirements.txt    # web app
streamlit run app.py

python -m unittest -v              # all 202 tests
```
