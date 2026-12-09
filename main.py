#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Debugging Rule."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RULE = (
    "When a step exits 0 or returns 200 OK yet the result is wrong, "
    "verify the actual side effect—database row, written bytes, or wire payload—"
    "before debugging downstream."
)


def validate_rule(rule: str) -> None:
    if not rule or not rule.strip():
        raise ValueError("Rule must not be empty or whitespace-only.")
    if not (1 <= len(rule) <= 200):
        raise ValueError(f"Rule length {len(rule)} is outside 1..200 characters.")
    if "\n" in rule or "\r" in rule:
        raise ValueError("Rule must be a single line.")
    if not rule.endswith(".") or rule.count(".") != 1:
        raise ValueError("Rule must be exactly one sentence.")


def main() -> None:
    validate_rule(RULE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RULE, encoding="utf-8")
    print(RULE)
    print(f"Characters: {len(RULE)}")


if __name__ == "__main__":
    main()
