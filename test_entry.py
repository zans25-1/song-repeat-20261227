from main import LINE


def test_line_is_single_line_within_limit():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200


if __name__ == "__main__":
    test_line_is_single_line_within_limit()
    print(f"OK: one line, {len(LINE)} chars")
