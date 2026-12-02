"""Check query strings before I paste them into the portal.

A query must have the right number of inputs for its function, and each input
must be written as 0.xxxxxx (six decimals, starting with 0).

Usage, from the repository folder:
    python scripts/check_query.py 9                    checks every Week 9 input in data/submissions.json
    python scripts/check_query.py F1 0.689353-0.670647  checks one string
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from common import DIMS, FUNCTIONS, format_query, load_submissions  # noqa: E402

PART = re.compile(r"^0\.\d{6}$")


def check(key, text):
    """Return a list of problems with one query string (empty if it is fine)."""
    problems = []
    parts = text.strip().split("-")
    if len(parts) != DIMS[key]:
        problems.append(f"has {len(parts)} inputs, but {key} needs {DIMS[key]}")
    for j, p in enumerate(parts, 1):
        if not PART.match(p):
            problems.append(f"x{j} = '{p}' is not written as 0.xxxxxx")
    return problems


def main(args):
    if len(args) == 2 and args[0].upper() in DIMS:
        queries = {args[0].upper(): args[1]}
    elif len(args) == 1 and args[0].isdigit():
        sub = load_submissions()
        queries = {}
        for k in FUNCTIONS:
            wk = sub["functions"][k]["weeks"].get(args[0])
            if wk is None:
                print(f"{k}: no input saved for week {args[0]}")
                continue
            queries[k] = format_query(wk["input"])
    else:
        print(__doc__)
        return 2
    bad = 0
    for k, q in queries.items():
        problems = check(k, q)
        bad += bool(problems)
        print(f"{k}: {q}  {'OK' if not problems else 'PROBLEM: ' + '; '.join(problems)}")
    print("All queries are ready for the portal." if bad == 0 else f"{bad} query(ies) need fixing.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
