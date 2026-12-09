"""The One-Sentence Debugging Rule -- entry program.

Writes a single debugging rule (one sentence, 1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt for the make.fun bounty
u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.
"""

import os

RULE = "Delete the test before you fix the code: if the suite stays green with the test gone, the test never proved anything and your fix has nothing to guard."


def check_rule(text):
    """Fail fast if the rule would fail the sealed gate: 1-200 chars,
    not only whitespace, exactly one sentence (one terminal period)."""
    if not 1 <= len(text) <= 200:
        raise SystemExit("rule must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("rule must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("rule must be exactly one sentence")


def main():
    check_rule(RULE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RULE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
