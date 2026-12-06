import os


def main():
    # The line lives in entry.txt next to this file; copy it byte for byte
    # to /output/entry.txt so the gate sees exactly one line (1-280 chars).
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
