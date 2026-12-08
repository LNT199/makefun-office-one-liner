"""Write the office one-liner entry to the output directory."""

import os

ENTRY_TEXT = (
    "I signed a leaving card for a colleague I'd never met — "
    "everyone signs. HR framed my signature as the model goodbye, "
    "so now I sign every leaving card in the building, including "
    "my own. HR has already scheduled it for March."
)


def output_path():
    """Resolve where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return os.path.join(base, "entry.txt")


def main():
    entry_path = output_path()
    os.makedirs(os.path.dirname(entry_path), exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(f"Characters: {len(ENTRY_TEXT)}")
    print(f"Wrote: {entry_path}")


if __name__ == "__main__":
    main()
