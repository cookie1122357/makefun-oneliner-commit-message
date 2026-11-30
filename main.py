import os

# One-line entry: the Monday-morning commit message that explains the outage.
LINE = "fix: production broke Monday because Friday's 'quick hotfix' was deployed at 5:59pm by someone who has since left, and nobody read the second half of the diff."

def main():
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
