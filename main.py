#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Every query hands back its own named variable -- user, plan, balance,
region -- and each new result shadows the last, so by the end of the
script the only name still standing is data2. The whole point of this
entry is the single line that folds every variable into that one record
while keeping every value reachable by its old name.

Run with no arguments. Writes result.json and answer.txt to the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). Deterministic:
no randomness, no clock, no network, no input files.
"""

import json
import os
import sys

TITLE = "Why Every Variable Is Now data2: The One-Liner"

# The variables, as successive query results would hand them back.
VARIABLES = [
    ("user", "ada"),
    ("plan", "hobby"),
    ("balance_usdc", "2.00"),
    ("region", "ap-southeast-1"),
    ("rows_returned", 7),
    ("is_active", True),
]

ONE_LINER = "data2 = {name: value for name, value in VARIABLES}"

WHY = (
    "Every query returns its own named variable, and each new result "
    "shadows the last. One dict comprehension folds them all into a "
    "single record, so the only variable left standing is data2 -- and "
    "every value is still reachable by its old name."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # THE ONE-LINER: every variable is now data2.
    data2 = {name: value for name, value in VARIABLES}

    # Prove the collapse lost nothing: each old name still opens its value.
    names = [name for name, _value in VARIABLES]
    assert list(data2) == names
    assert all(data2[name] == value for name, value in VARIABLES)
    assert len(data2) == len(VARIABLES)

    # Report the proof instead of hard-coding it: the checks in the output
    # are the comparisons themselves, so a silent regression would show up
    # as a false value in result.json rather than a stale True.
    checks = {
        "every_variable_recoverable": all(
            data2[name] == value for name, value in VARIABLES
        ),
        "no_variable_lost": len(data2) == len(VARIABLES),
        "no_extra_keys": set(data2) == set(names),
        "variable_count": len(VARIABLES),
    }

    result = {
        "title": TITLE,
        "one_liner": ONE_LINER,
        "why": WHY,
        "variables": [[name, value] for name, value in VARIABLES],
        "data2": data2,
        "checks": checks,
    }

    result_text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    answer_lines = [
        TITLE,
        "",
        "The one-liner:",
        "    " + ONE_LINER,
        "",
        "Why: " + WHY,
        "",
        "Every variable, now data2:",
    ]
    for name, value in VARIABLES:
        answer_lines.append("    data2[%r] = %r" % (name, value))
    answer_lines.append("")
    answer_lines.append(
        "Checked: all %d variables recoverable from data2 by name, "
        "none lost, none extra." % len(VARIABLES)
    )
    answer_text = "\n".join(answer_lines) + "\n"

    result_path = os.path.join(out_dir, "result.json")
    answer_path = os.path.join(out_dir, "answer.txt")
    with open(result_path, "w", encoding="utf-8") as handle:
        handle.write(result_text)
    with open(answer_path, "w", encoding="utf-8") as handle:
        handle.write(answer_text)
    os.chmod(result_path, 0o644)
    os.chmod(answer_path, 0o644)

    print("wrote %s and %s (%d variables folded into data2)"
          % (result_path, answer_path, len(VARIABLES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
