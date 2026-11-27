#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary.

One word, one reason. Run it and it tells you which word goes
and why the dictionary is better off without it.
"""

WORD = "irregardless"

REASON = (
    "It is not a word at all -- it is just \"regardless\" "
    "wearing a fake moustache, and the dictionary fell for it."
)


def main() -> None:
    print(f"Word to delete: {WORD}")
    print(f"Why: {REASON}")


if __name__ == "__main__":
    main()
