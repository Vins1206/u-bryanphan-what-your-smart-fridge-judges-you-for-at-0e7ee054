import os

ENTRY = (
    "Family update: fourth 2 AM opening, bare feet on cold tile, staring "
    "into my glow — the pickles have started taking attendance."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
