#!/usr/bin/env python3
"""One-shot TypeScript prompt formula entry.

Writes a single reusable prompt formula (plain text, 1-1000 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, with /output/entry.txt and ./entry.txt as
fallbacks. Pure standard library only; no third-party imports.
"""

import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL], "
    "using [STACK], delivering [FEATURES]. Rules that never bend: strict "
    "mode on; no any, no @ts-ignore, no non-null assertion; every function "
    "typed; every error handled explicitly, never silently; tests for every "
    "feature and error path; no stub or TODO code. Verify, then claim "
    "shipped: npm run build (zero errors), npm run lint (zero warnings), "
    "npm test (all green), and a live run proving each feature. Report each "
    "check's command and result. A single failure voids 'shipped' - fix and "
    "re-verify all four. Variants: [STRICT] adds e2e tests; [FAST] drops "
    "tests but keeps build+lint. Same four checks, any project - only "
    "[BRACKETS] change."
)


def _write_verified(path, text):
    """Write text to path and read it back; True only if bytes match."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        with open(path, "r", encoding="utf-8") as f:
            return f.read() == text
    except OSError:
        return False


def main() -> int:
    text = FORMULA
    if not (1 <= len(text) <= 1000):
        print("formula length out of gate: %d chars" % len(text), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    primary = os.path.join(out_dir, "entry.txt")
    if _write_verified(primary, text):
        print("wrote %d chars to %s" % (len(text), primary))
        return 0
    # Primary failed: try fallbacks in order, each verified by read-back.
    for path in (os.path.join("/output", "entry.txt"),
                 os.path.join(".", "entry.txt")):
        if path == primary:
            continue
        if _write_verified(path, text):
            print("wrote %d chars to %s (fallback)" % (len(text), path))
            return 0
    print("could not write entry.txt anywhere", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
