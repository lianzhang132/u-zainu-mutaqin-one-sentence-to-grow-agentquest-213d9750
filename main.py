"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the entry's best idea for growing
AgentQuest toward more badge mints and more daily check-ins, to
/output/entry.txt. The sentence is fixed, so every run writes the
same bytes (the grader runs it twice and requires determinism).
"""

import os

SENTENCE = (
    "Give every daily check-in a streak shard, and let seven shards forge a badge "
    "that only unbroken check-in streaks can mint, so each day's check-in visibly "
    "moves the user one step closer to a badge nothing else can earn."
)


def main():
    # The sealed scorer's gate: /output/entry.txt must be UTF-8 text of
    # 1 to 240 characters, not only white space. Fail loudly here rather
    # than shipping an invalid entry.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
