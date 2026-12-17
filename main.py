"""The Funniest Three-Word Production Outage Alert (make.fun).

Prints one line: a three-word outage alert plus a brief parenthetical
reason, and writes the same line to /output/entry.txt for the judge.
Pure stdlib; no imports beyond os.
"""

import os

ALERT = "Uptime Was Cosplay (status page green; users doing the monitoring)"


def main():
    # Gate: exactly three words before the parenthesis, at most 140 chars.
    assert len(ALERT.split(" (")[0].split()) == 3
    assert 1 <= len(ALERT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALERT)
    print(ALERT)


if __name__ == "__main__":
    main()
