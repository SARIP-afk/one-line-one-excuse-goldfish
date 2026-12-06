import os

LINE = (
    "We're delaying our biggest game again because the office goldfish, "
    "who approved every build by swimming left, started swimming right, "
    "and nobody here will ship against the fish."
)


def main():
    assert 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
