import os
import sys


def run():
    # Read the single joke line from the entry file next to this script
    # and write it unchanged to the output path the gate reads, so the
    # sealed scorer sees exactly one line of 1-280 characters.
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.txt")
    with open(source, "rb") as handle:
        payload = handle.read()
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "wb") as handle:
        handle.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(run())
