"""One-line excuse: the cat sat on the shoes."""
import os

TEXT = (
    "Running late: my cat is sitting on my shoes holding unbroken eye contact, and "
    "moving her now would violate several treaties I signed at 2 a.m."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
