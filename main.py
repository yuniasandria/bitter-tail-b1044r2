import os

TEXT = (
    "100g sea-salt-coarse coffee, 600g cold water (1:6), jar. "
    "Stir 30s, lid, fridge 16h. "
    "Paper-filter; secret: stop at 370g dripped\u2014bitter tail stays behind. "
    "Serve 1:1.5 over ice."
)


def main():
    assert len(TEXT) <= 180
    out = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if os.path.isdir(out) or not out.endswith(".txt"):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
