"""Write the late-excuse one-liner to /output/entry.txt.

Gate: UTF-8 text of 1 to 160 characters, not only white space.
"""

import os

LINE = (
    "Sorry I'm late — my reflection took one look at my outfit, "
    "refused to come with me, and we had to negotiate."
)


def check(line):
    """Mirror the gate so a bad edit fails here, not on the server.

    One sentence, said out loud to a boss: the excuse is that leaving
    the house turned into a negotiation with the one witness who had
    seen the outfit. It stays comfortably inside the limit rather
    than merely under it.
    """
    assert "\n" not in line, "the entry must stay on one line"
    assert 1 <= len(line) <= 160, f"{len(line)} characters, gate is 160"
    assert line.strip(), "the entry must not be blank"
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
