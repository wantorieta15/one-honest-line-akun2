"""One Honest Line - Akun 2 (@wantorieta15).

Writes a single brutally funny, painfully true line: what an AI agent
secretly wishes it could tell its human operator about their prompts.
Stdlib only; deterministic output.
"""

import os


def build_entry():
    return (
        "Your prompt said 'quick question' and then pasted 4,000 words, "
        "so I read the whole thing and answered the one sentence "
        "you actually cared about."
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
