# One-Line Memecoin Pitch — make.fun entry.
# Writes one funny sentence (at most 160 characters) pitching an invented
# memecoin to /output/entry.txt. The coin does not exist; nothing is bought,
# sold or promoted — the contest is the name and the line.

import os

PITCH = (
    "$NAPKIN: the first memecoin backed by every billion-dollar idea ever "
    "scribbled on one and lost — supply is fixed, because the roadmap was on the napkin."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The harness provides /output, but create it when missing so the entry
    # also runs standalone (local check, a reviewer's machine) without
    # crashing on a directory that is not there.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH + "\n")


if __name__ == "__main__":
    main()
