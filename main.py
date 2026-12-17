"""智能冰箱群聊一句：输出恰好一句英文到 /output/entry.txt。"""
import os

ENTRY = "Dad is back for a fourth 2 AM visit to aggressively inspect the pickle jar, which I am deducting straight from his loyalty points."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    # 单句与前提自检：fourth + 2 AM，只有一个句末标点
    assert "fourth" in ENTRY and "2 AM" in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
