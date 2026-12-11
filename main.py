from pathlib import Path

LINE = "By 2027 humans ship better everyday apps because the human pet app asks who fed the cat, while the agent app pours breakfast twice and the cat throws up on the rug."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("rug.") and LINE.count(".") == 1
    assert "who fed the cat" in LINE and "throws up on the rug" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
