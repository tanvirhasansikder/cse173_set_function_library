"""Web interface for the Discrete Set & Function Toolkit.

Run with:   streamlit run app.py

This file is presentation only, exactly like toolkit/cli.py. Every
result shown comes from the same tested modules the CLI uses:

    parser          text -> sets and pairs
    set_operations  the 12 set operations
    functions       Function validation and classification
    formatter       readable text and explanations
    diagrams        SVG Venn and arrow diagrams
"""

from __future__ import annotations

from html import escape
from math import comb
from typing import List, Optional

import streamlit as st

from toolkit import examples
from toolkit.cli import (
    CARTESIAN_DISPLAY_LIMIT,
    POWER_SET_DISPLAY_LIMIT,
    SET_BUILDING_OPERATIONS,
    SET_RELATIONS,
)
from toolkit.diagrams import DIAGRAM_ELEMENT_LIMIT, mapping_svg, venn_svg
from toolkit.exceptions import InvalidFunctionError, ToolkitError
from toolkit.formatter import (
    explain,
    format_element,
    format_set,
    format_set_preview,
    sorted_elements,
)
from toolkit.functions import Function
from toolkit.parser import parse_mapping, parse_set
from toolkit.set_operations import cartesian_product, power_set

PAGES = ["Set operations", "Function classification", "Examples", "About"]
CUSTOM = "Type my own"

# Above this size the A × B grid is too wide to read; a preview is shown.
GRID_LIMIT = 10

DEFINITIONS = {
    "injective": ("one-to-one", "f(a₁) = f(a₂)  ⇒  a₁ = a₂"),
    "surjective": ("onto", "∀b ∈ B  ∃a ∈ A :  f(a) = b"),
    "bijective": ("one-to-one correspondence", "injective  and  surjective"),
}

CSS = """
<style>
:root {
  --ink: #1D2B53; --muted: #5B6785; --blue: #2F5BD3; --green: #1F8A5B;
  --red: #C8323A; --amber: #B7791F; --rule: #E3EAF4; --paper: #FBFCFE;
  --serif: 'Iowan Old Style', 'Palatino Linotype', Palatino, 'Book Antiqua',
           Georgia, 'Cambria Math', serif;
}
.block-container, [data-testid="stMainBlockContainer"] { padding-top: 2.6rem; }
h1, h2, h3, h4 { font-family: var(--serif) !important; color: var(--ink);
                 letter-spacing: -0.01em; }
h1 { font-weight: 600 !important; }
.lede { color: var(--muted); max-width: 64ch; margin: -0.4rem 0 1.2rem;
        font-size: 1.02rem; line-height: 1.55; }
.math { font-family: var(--serif); }
.diagram { margin: 0.25rem 0 0.75rem; }

table.sheet { width: 100%; border-collapse: collapse; margin: 0.25rem 0 0.5rem;
  border: none; }
table.sheet tr { border: none; background: transparent; }
table.sheet td, table.sheet th { padding: 0.62rem 0.7rem; text-align: left;
  border: none; border-bottom: 1px solid var(--rule); vertical-align: top; }
table.sheet th { color: var(--muted); font-weight: 500; font-size: 0.85rem; }
.op { font-weight: 600; color: var(--ink); white-space: nowrap; }
.notation { font-family: var(--serif); color: var(--blue); font-size: 1.08rem; }
.definition { font-family: var(--serif); color: var(--muted); font-size: 0.92rem; }
.value { font-family: var(--serif); font-size: 1.12rem; color: var(--ink);
         word-break: break-word; }
.yes { color: var(--green); font-weight: 600; white-space: nowrap; }
.no  { color: var(--red);   font-weight: 600; white-space: nowrap; }

table.grid { border-collapse: collapse; font-family: var(--serif); }
table.grid td, table.grid th { border: 1px solid var(--rule); padding: 0.32rem 0.55rem;
  text-align: center; font-size: 0.98rem; }
table.grid th { color: var(--muted); font-weight: 500; background: #F3F6FB; }
table.grid th.corner { font-style: italic; color: var(--ink); }

.verdict { border-left: 3px solid var(--rule); padding: 0.2rem 0 0.2rem 1rem;
           margin: 0 0 1.35rem; }
.verdict.holds { border-color: var(--green); }
.verdict.fails { border-color: var(--red); }
.verdict .head { font-family: var(--serif); font-size: 1.3rem; color: var(--ink); }
.verdict .head .mark { font-size: 1.15rem; margin-right: 0.35rem; }
.verdict .alias { color: var(--muted); font-size: 0.95rem; }
.verdict .def { font-family: var(--serif); color: var(--blue); margin: 0.1rem 0 0.35rem; }
.verdict p { margin: 0.15rem 0; line-height: 1.5; }
.verdict .detail { font-family: var(--serif); color: var(--ink); padding-left: 0.9rem; }

.redpen { border: 1.5px solid var(--red); border-radius: 10px; background: #FDF5F5;
          padding: 0.9rem 1.1rem; margin: 0.4rem 0 1rem; }
.redpen .title { color: var(--red); font-weight: 600; margin-bottom: 0.35rem; }
.redpen ul { margin: 0.2rem 0 0.5rem 1.1rem; padding: 0; }
.redpen li { margin: 0.15rem 0; }
.redpen .rule { color: var(--muted); font-size: 0.92rem; }

.chips span { display: inline-block; margin: 0 0.9rem 0.3rem 0; font-size: 0.95rem; }
.sizes { color: var(--muted); font-family: var(--serif); font-size: 1rem; }
.sizes b { color: var(--ink); font-weight: 600; }
</style>
"""


# ---------------------------------------------------------------------------
# Small HTML helpers
# ---------------------------------------------------------------------------

def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def e(text: str) -> str:
    return escape(text, quote=False)


def verdict_html(value: bool) -> str:
    return '<span class="yes">✓ True</span>' if value else '<span class="no">✗ False</span>'


def read_set(label: str, key: str) -> Optional[frozenset]:
    """A text box for a set. Shows errors/duplicates; returns the set or None."""
    text = st.text_input(label, key=key, on_change=_mark_custom)
    try:
        parsed = parse_set(text)
    except ToolkitError as error:
        st.error(f"{label}: {error}.")
        return None
    if parsed.duplicates:
        dupes = ", ".join(format_element(d) for d in parsed.duplicates)
        st.caption(f"Duplicate {dupes} removed: a set lists each element once.")
    return parsed.elements


def _mark_custom() -> None:
    """Editing a function field means it no longer matches the chosen example."""
    if st.session_state.get("page") == "Function classification":
        st.session_state.preset = CUSTOM


# ---------------------------------------------------------------------------
# State and navigation
# ---------------------------------------------------------------------------

def init_state() -> None:
    defaults = {
        "page": PAGES[0],
        "set_a": "{1, 2, 3, 4}",
        "set_b": "{3, 4, 5}",
        "f_dom": "{1, 2, 3}",
        "f_cod": "{a, b}",
        "f_map": "1->a, 2->b, 3->a",
        "preset": "Surjective but not injective",
        "power_of": "A",
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


ALL_FUNCTION_EXAMPLES = examples.FUNCTION_EXAMPLES + examples.INVALID_FUNCTION_EXAMPLES


def load_function_example(title: str, go: bool = False) -> None:
    for ex in ALL_FUNCTION_EXAMPLES:
        if ex.title == title:
            st.session_state.f_dom = ex.domain
            st.session_state.f_cod = ex.codomain
            st.session_state.f_map = ex.mapping
            st.session_state.preset = ex.title
            if go:
                st.session_state.page = "Function classification"
            return


def on_preset_change() -> None:
    if st.session_state.preset != CUSTOM:
        load_function_example(st.session_state.preset)


def load_set_example(a: str, b: str) -> None:
    st.session_state.set_a = a
    st.session_state.set_b = b
    st.session_state.page = "Set operations"


def sidebar() -> str:
    with st.sidebar:
        st.markdown("### Discrete Set & Function Toolkit")
        st.caption("CSE173 Discrete Mathematics")
        page = st.radio("Tool", PAGES, key="page", label_visibility="collapsed")
        st.divider()
        st.markdown("**How to type input**")
        st.markdown(
            "- Sets go in braces: `{1, 2, 3}`\n"
            "- The empty set is `{}`\n"
            "- A mapping: `1->a, 2->b`\n"
            "- Digits 0–9 make numbers; anything else is a word\n"
            "- Type freely: results update as you go"
        )
        st.divider()
        st.caption("The same engine powers the command-line version: "
                   "`python main.py`")
    return page


# ---------------------------------------------------------------------------
# Page: set operations
# ---------------------------------------------------------------------------

def set_operations_page() -> None:
    st.title("Set operations")
    html('<p class="lede">Type two finite sets. Every operation below is '
         'computed from its definition and updates as you type.</p>')

    left, right = st.columns(2)
    with left:
        a = read_set("Set A", "set_a")
    with right:
        b = read_set("Set B", "set_b")
    if a is None or b is None:
        st.info("Fix the set above to see the results.")
        return

    st.write("")
    diagram_col, results_col = st.columns([1, 1.15], gap="large")
    with diagram_col:
        html(f'<div class="diagram">{venn_svg(a, b)}</div>')
        html(f'<p class="sizes">|A| = <b>{len(a)}</b> &nbsp;&nbsp; '
             f'|B| = <b>{len(b)}</b></p>')

    with results_col:
        build, compare, product, powers = st.tabs(
            ["New sets", "Relations", "Cartesian product", "Power set"])
        with build:
            rows = []
            for name, notation, definition, operation in SET_BUILDING_OPERATIONS.values():
                rows.append(
                    f'<tr><td><div class="op">{e(name)}</div>'
                    f'<div class="notation">{e(notation)}</div></td>'
                    f'<td><div class="value">{e(format_set(operation(a, b)))}</div>'
                    f'<div class="definition">{e(definition)}</div></td></tr>')
            html(f'<table class="sheet">{"".join(rows)}</table>')

        with compare:
            rows = []
            for name, notation, definition, relation in SET_RELATIONS.values():
                rows.append(
                    f'<tr><td><div class="op">{e(name)}</div>'
                    f'<div class="notation">{e(notation)}</div></td>'
                    f'<td class="definition">{e(definition)}</td>'
                    f'<td>{verdict_html(relation(a, b))}</td></tr>')
            html(f'<table class="sheet">{"".join(rows)}</table>')

        with product:
            cartesian_tab(a, b)

        with powers:
            power_set_tab(a, b)


def cartesian_tab(a: frozenset, b: frozenset) -> None:
    pairs = cartesian_product(a, b)
    html(f'<p class="sizes">A × B = {{(a, b) | a ∈ A and b ∈ B}}<br>'
         f'|A × B| = |A| · |B| = {len(a)} · {len(b)} = <b>{len(pairs)}</b></p>')
    if not pairs:
        html('<p class="value">A × B = ∅, because one of the sets is empty.</p>')
        return
    if len(a) <= GRID_LIMIT and len(b) <= GRID_LIMIT:
        # A table makes the definition visible: one row per a, one column per b.
        cols = sorted_elements(b)
        head = "".join(f"<th>{e(format_element(y))}</th>" for y in cols)
        body = ""
        for x in sorted_elements(a):
            cells = "".join(
                f"<td>{e(format_element((x, y)))}</td>" for y in cols
                if (x, y) in pairs)
            body += f"<tr><th>{e(format_element(x))}</th>{cells}</tr>"
        html(f'<div style="overflow-x:auto"><table class="grid">'
             f'<tr><th class="corner">A \\ B</th>{head}</tr>{body}</table></div>')
        st.caption("Each row is an element of A, each column an element of B.")
    else:
        st.caption(f"Showing the first {CARTESIAN_DISPLAY_LIMIT} of "
                   f"{len(pairs)} ordered pairs, in sorted order.")
        html(f'<p class="value">'
             f'{e(format_set_preview(pairs, CARTESIAN_DISPLAY_LIMIT))}</p>')


def power_set_tab(a: frozenset, b: frozenset) -> None:
    which = st.radio("Power set of", ["A", "B"], key="power_of", horizontal=True)
    s = a if which == "A" else b
    n = len(s)
    html(f'<p class="sizes">P({which}) = {{S | S ⊆ {which}}} &nbsp;&nbsp; '
         f'|P({which})| = 2<sup>{n}</sup> = <b>{2 ** n}</b></p>')
    if n > POWER_SET_DISPLAY_LIMIT:
        st.info(f"{which} has {n} elements, so P({which}) has {2 ** n} subsets. "
                f"Subsets are listed only for sets with at most "
                f"{POWER_SET_DISPLAY_LIMIT} elements.")
        return
    by_size: List[List[frozenset]] = [[] for _ in range(n + 1)]
    for subset in sorted_elements(power_set(s)):
        by_size[len(subset)].append(subset)
    rows = []
    for k, subsets in enumerate(by_size):
        listing = ", ".join(e(format_set(x)) for x in subsets)
        rows.append(
            f'<tr><td class="op">size {k}</td>'
            f'<td class="definition">C({n}, {k}) = {comb(n, k)}</td>'
            f'<td class="value">{listing}</td></tr>')
    html(f'<table class="sheet">{"".join(rows)}</table>')
    st.caption("Grouped by size: adding the counts C(n, k) gives 2ⁿ.")


# ---------------------------------------------------------------------------
# Page: function classification
# ---------------------------------------------------------------------------

def verdicts_html(f: Function) -> str:
    blocks = []
    for result in f.classify():
        alias, definition = DEFINITIONS[result.property_name]
        lines = explain(f, result)
        mark = "✓" if result.holds else "✗"
        state = "holds" if result.holds else "fails"
        colour = "yes" if result.holds else "no"
        details = "".join(f'<p class="detail">{e(line.strip())}</p>'
                          for line in lines[1:])
        blocks.append(
            f'<div class="verdict {state}">'
            f'<div class="head"><span class="mark {colour}">{mark}</span>'
            f'{result.property_name.capitalize()} '
            f'<span class="alias">({alias})</span></div>'
            f'<div class="def">{e(definition)}</div>'
            f'<p>{e(lines[0])}</p>{details}</div>')
    return "".join(blocks)


def problems_html(problems: List[str]) -> str:
    items = "".join(f"<li>{e(p)}</li>" for p in problems)
    return ('<div class="redpen"><div class="title">This mapping is not a '
            'function from A to B</div>'
            f'<ul>{items}</ul><div class="rule">A function must send every '
            'element of A to exactly one element of B.</div></div>')


def show_function(f: Function, compact: bool = False) -> None:
    svg = mapping_svg(f)
    if svg is None:
        st.info(f"The diagram is drawn for sets with at most "
                f"{DIAGRAM_ELEMENT_LIMIT} elements.")
    else:
        html(f'<div class="diagram">{svg}</div>')
    if compact:
        chips = "".join(
            f'<span><span class="{"yes" if r.holds else "no"}">'
            f'{"✓" if r.holds else "✗"}</span> {r.property_name.capitalize()}</span>'
            for r in f.classify())
        html(f'<div class="chips">{chips}</div>')


def function_page() -> None:
    st.title("Function classification")
    html('<p class="lede">Define f: A → B by listing where each element of A '
         'goes. The mapping is checked against the definition of a function, '
         'then classified.</p>')

    titles = [CUSTOM] + [ex.title for ex in ALL_FUNCTION_EXAMPLES]
    st.selectbox("Start from an example", titles, key="preset",
                 on_change=on_preset_change)

    left, right = st.columns(2)
    with left:
        domain = read_set("Domain A", "f_dom")
    with right:
        codomain = read_set("Codomain B", "f_cod")
    text = st.text_input("Mapping, as input->output pairs", key="f_map",
                         on_change=_mark_custom,
                         help="For example 1->a, 2->b. Leave empty for no pairs.")
    try:
        pairs = parse_mapping(text)
    except ToolkitError as error:
        st.error(f"Mapping: {error}.")
        return
    if domain is None or codomain is None:
        return

    try:
        f = Function(domain, codomain, pairs)
    except InvalidFunctionError as error:
        html(problems_html(error.problems))
        return

    st.write("")
    diagram_col, verdict_col = st.columns([1, 1], gap="large")
    with diagram_col:
        show_function(f)
    with verdict_col:
        html(verdicts_html(f))


# ---------------------------------------------------------------------------
# Page: examples
# ---------------------------------------------------------------------------

def examples_page() -> None:
    st.title("Examples")
    html('<p class="lede">Ready-made cases for a demonstration, including the '
         'empty-set edge cases. Open any of them in its tool to change it.</p>')

    st.subheader("The four kinds of function")
    for row_start in range(0, len(examples.FUNCTION_EXAMPLES), 2):
        cols = st.columns(2, gap="large")
        for col, ex in zip(cols, examples.FUNCTION_EXAMPLES[row_start:row_start + 2]):
            with col, st.container(border=True):
                st.markdown(f"#### {ex.title}")
                st.caption(ex.note)
                f = Function(parse_set(ex.domain).elements,
                             parse_set(ex.codomain).elements,
                             parse_mapping(ex.mapping))
                show_function(f, compact=True)
                st.button("Open in function classification", key=f"open-{ex.title}",
                          on_click=load_function_example, args=(ex.title, True))

    st.subheader("Mappings that are not functions")
    cols = st.columns(2, gap="large")
    for i, ex in enumerate(examples.INVALID_FUNCTION_EXAMPLES):
        with cols[i % 2], st.container(border=True):
            st.markdown(f"#### {ex.title}")
            html(f'<p class="math">A = {e(ex.domain)}, B = {e(ex.codomain)}, '
                 f'mapping: {e(ex.mapping or "(none)")}</p>')
            try:
                Function(parse_set(ex.domain).elements,
                         parse_set(ex.codomain).elements,
                         parse_mapping(ex.mapping))
            except InvalidFunctionError as error:
                html(problems_html(error.problems))
            st.button("Open in function classification", key=f"open-{ex.title}",
                      on_click=load_function_example, args=(ex.title, True))

    st.subheader("Pairs of sets")
    cols = st.columns(2, gap="large")
    for i, ex in enumerate(examples.SET_EXAMPLES):
        with cols[i % 2], st.container(border=True):
            st.markdown(f"#### {ex.title}")
            a, b = parse_set(ex.a).elements, parse_set(ex.b).elements
            html(f'<div class="diagram">{venn_svg(a, b)}</div>')
            st.button("Open in set operations", key=f"open-set-{ex.title}",
                      on_click=load_set_example, args=(ex.a, ex.b))


# ---------------------------------------------------------------------------
# Page: about
# ---------------------------------------------------------------------------

def about_page() -> None:
    st.title("About this toolkit")
    html('<p class="lede">A CSE173 Discrete Mathematics project. The same '
         'Python package drives this web page and the command-line program, '
         'so both always give the same answers.</p>')
    st.markdown(
        """
**How it is built.** Text you type goes through four layers, in one direction:

| Layer | Module | Job |
|---|---|---|
| Input | `parser.py` | Turns `{1, 2}` and `1->a` into Python sets and pairs |
| Mathematics | `set_operations.py`, `functions.py` | The 12 set operations, and function validation and classification, written from their definitions |
| Output | `formatter.py`, `diagrams.py` | Readable text, explanations and diagrams |
| Interface | `app.py` (this page), `cli.py` | Shows inputs and results; contains no mathematics |

**From logic to Python.** ∀ becomes `all()`, ∃ becomes `any()`, and
x ∈ A becomes `x in A`. For example, A ⊆ B is `all(x in B for x in A)`.

**Checking the answers.** The automated test suite compares every set
operation with Python's built-in operators, classifies every function
between sets of up to four elements against the counting formulas, and
runs scripted sessions of both interfaces. Run it with
`python -m unittest`.
"""
    )


# ---------------------------------------------------------------------------

def main() -> None:
    st.set_page_config(page_title="Discrete Set & Function Toolkit",
                       page_icon=":material/join_inner:", layout="wide")
    html(CSS)
    init_state()
    page = sidebar()
    {"Set operations": set_operations_page,
     "Function classification": function_page,
     "Examples": examples_page,
     "About": about_page}[page]()


main()
