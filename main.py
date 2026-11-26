"""Entry for make.fun: The Worst App Idea Ever Pitched.

NapTrap, the proud subscription alarm that only rings in your dreams.
"""
import os

LINE = "Introducing NapTrap: an alarm app that only rings inside your dreams, requires a subscription to wake up, and proudly syncs your panic to the cloud."
MAX_CHARS = 240


def write_entry(out_dir):
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds the character limit"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))


if __name__ == "__main__":
    main()
