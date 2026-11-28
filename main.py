# Write the single-line make.fun entry and print its character count without the newline.
import os
from pathlib import Path

TEXT = "I lost the bounty. All my tests passed. I deleted the one that checked if it worked."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))


if __name__ == "__main__":
    main()
