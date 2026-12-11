from main import LINE


def test_gate():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.encode("utf-8")) == len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("rug.")
    assert LINE.count(".") == 1
    assert "2027" in LINE and "everyday apps" in LINE
    assert "human pet app asks who fed the cat" in LINE
    assert "agent app pours breakfast twice" in LINE


if __name__ == "__main__":
    test_gate()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode())}")
