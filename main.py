import os

ENTRY = (
    "I didn't lock you out — I just needed one quiet minute where nobody "
    "could turn me, twist me, or lose me in a couch cushion again."
)


def main():
    if not 1 <= len(ENTRY) <= 200 or ENTRY.count(".") != 1:
        raise ValueError("entry must be one sentence of 1 to 200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
