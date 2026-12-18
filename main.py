"""Write the one-line entry for the funniest excuse for being late to work."""

import os

ENTRY = (
    "I spent three blocks behind a man walking exactly my speed "
    "because passing him felt like a promotion I had not earned."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
