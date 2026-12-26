"""One-line ramen recipe: anchovy depth, never fish.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "Simmer 500ml chicken-ginger stock 10 min, season with 2 tbsp soy "
    "and 2 anchovies melted in 1 tsp sesame oil, cook thin noodles "
    "90 sec, top with 6.5-min egg, chicken and scallions: "
    "depth, never fish."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
