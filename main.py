"""Explain Your Job to Grandma in One Line — make.fun entry writer."""

import os

ENTRY = (
    "Grandma, I'm a cloud engineer: I rent other people's computers, "
    "and when they break at 3 a.m., everyone calls me like I own the sky."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.endswith("sky."), "sting stays last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(len(ENTRY), len(ENTRY.split()))


if __name__ == "__main__":
    main()
