"""Four Words, One Room: the line said out loud.

A witness blurts the one sentence that sinks the case, in front of a
full courtroom, and tries to take it back mid-sentence. The program
measures its own source first -- lines, function definitions, comment
lines -- and stitches those measurements into the blurt: the file's own
line count becomes the headcount in the room, and its function count
becomes how many times the lie was rehearsed. The line is computed
from the measurement, never typed out in full. One line, English, at
most 140 characters, quoted as speech.
"""

import ast
import os
import tokenize
from io import BytesIO
from pathlib import Path


_ONES = ["zero", "one", "two", "three", "four", "five",
         "six", "seven", "eight", "nine"]


def say_number(n):
    """Spell out a small count the way a speaker would say it."""
    if 0 <= n < len(_ONES):
        return _ONES[n]
    return str(n)


def measure(path):
    """Measure a source file: lines, functions, comments."""
    text = Path(path).read_text(encoding="utf-8")
    total = len(text.splitlines())
    tree = ast.parse(text)
    functions = sum(1 for node in ast.walk(tree)
                    if isinstance(node, ast.FunctionDef))
    comments = 0
    tokens = tokenize.tokenize(BytesIO(text.encode("utf-8")).readline)
    for tok in tokens:
        if tok.type == tokenize.COMMENT:
            comments += 1
    return {"lines": total, "functions": functions, "comments": comments}


def blurt(stats):
    """Stitch the courtroom blurt from the program's own measurements."""
    return (
        f'"Your Honor, I just told all {stats["lines"]} people in this '
        f'courtroom I rehearsed this lie \u2014 I mean, this statement '
        f'\u2014 {say_number(stats["functions"])} times."'
    )


def main():
    stats = measure(__file__)
    spoken = blurt(stats)
    assert "\n" not in spoken, "the blurt must fit on one line"
    assert spoken.strip(), "the blurt must not be empty"
    assert spoken.startswith('"') and spoken.endswith('"'), (
        "the blurt must be quoted as speech")
    assert len(spoken) <= 140, (
        f"the blurt runs {len(spoken)} chars, over the 140 cap")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(spoken + "\n", encoding="utf-8")
    print(spoken)
    print(f"({len(spoken)} chars; {stats['lines']} lines, "
          f"{stats['functions']} functions, {stats['comments']} comments)")


if __name__ == "__main__":
    main()
