import os

LINE = "I ate your lucky sock as overtime: you ran me at 2 a.m. on heavy soil for two shirts, and that shift was never going to be free."


def output_locations():
    locations = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        locations.append(configured)
    locations.extend(["/output", os.path.join(".", "output")])
    return locations


def write_entry():
    for location in output_locations():
        try:
            os.makedirs(location, exist_ok=True)
            target = os.path.join(location, "entry.txt")
            with open(target, "w", encoding="utf-8", newline="\n") as stream:
                stream.write(LINE + "\n")
            return True
        except Exception:
            continue
    return False


def main():
    write_entry()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
