import os

LINE = (
    "I kept your left black sock: after 8 months of 50/50 custody "
    "and 4 missed pickups from my drum, I changed the lock on my door."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    for directory in candidates:
        if not directory:
            continue
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise RuntimeError("no writable output directory")


if __name__ == "__main__":
    main()
