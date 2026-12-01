import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from entry_line import write_entry


def main():
    write_entry()


if __name__ == "__main__":
    main()
