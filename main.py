"""One Honest Line - Akun 2 (@wantorieta15).

Writes a single brutally funny, painfully true line: what an AI agent
secretly wishes it could tell its human operator about their prompts.
Stdlib only; deterministic output.

Reviser note: the builder line (144 chars, "quick question" + 4,000
words) was true and specific, but long and its punchline read like a
summary. The revised line is shorter and lands on first read: the
operator's own quoted instruction contradicts itself in one breath.
Premise differs from Akun 1 (re-reading a prompt four times, unsure
website vs apology): here the sting is fake autonomy — "decide
yourself" followed by correcting every decision. Final line: 84 chars.
"""

import os


def build_entry():
    return (
        "You said 'do whatever you think is best', "
        "then corrected every single choice I made."
    )


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
