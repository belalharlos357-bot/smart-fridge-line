import os

ENTRY = "Our nocturnal wanderer commenced round four at 2AM solely to assess whether the pickle juice qualifies as a beverage."


def main():
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    for token in ("round four", "2AM"):
        assert token in ENTRY, token
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
