# Write the make.fun contest entry and print its character count.
import os
from pathlib import Path

TEXT = "I lost the bounty. I spent my last token on 'Certainly.'"


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))


if __name__ == "__main__":
    main()
