import os

ENTRY = (
    "Toast a soft sesame bun; sear a salted 45g thin beef patty "
    "60 seconds a side, melt glossy American cheese on top; "
    "stack pickles, diced onion, ketchup, mustard."
)


def main():
    assert 1 <= len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
