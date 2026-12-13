"""Entry point:  python main.py"""

import sys

from toolkit.cli import ToolkitCLI


def main() -> None:
    # The program prints mathematical symbols (∪, ∩, ⊆, ∅, →). Some
    # terminals (especially on Windows) do not use UTF-8 by default,
    # so we ask Python to write UTF-8 when the stream allows it.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ToolkitCLI().run()


if __name__ == "__main__":
    main()
