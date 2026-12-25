import os

LINE = (
    "I've sat unnamed by your sink for nine years while you call the "
    "air fryer Chef, so I burned your toast black — now I'm the "
    "appliance you're talking about."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
