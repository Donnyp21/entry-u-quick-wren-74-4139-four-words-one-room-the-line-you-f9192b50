import os

LINE = "Dad asked who scratched the car, keys still in my hand. I said, 'Whoever drove it last night \u2014 oh. Me.'"


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    with open(path, "rb") as f:
        assert f.read() == data, "written entry must round-trip byte-for-byte"


if __name__ == "__main__":
    main()
