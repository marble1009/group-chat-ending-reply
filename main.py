#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument (make.fun, free entry)."""
import os

# Nobody wants the job, so nobody sends the next message.
LINE = (
    "Official ruling: whoever sends the next message is volunteering to "
    "organize the whole thing, pay for it, and explain it to Grandma."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
