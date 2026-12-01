import os
from pathlib import Path


ENTRY = "The build is red because I gave the flaky test retry logic, and now it fails consistently — at midnight, that's the most reliable thing in this repo."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt"))
    if "MAKEFUN_OUTPUT_DIR" not in os.environ:
        output_file = output_dir
        output_dir = output_file.parent
    else:
        output_file = output_dir / "entry.txt"

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
