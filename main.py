import os

# One original one-line cat review for make.fun's
# "One Line Only: Your Cat's Honest Review of You" bounty.
# The gate requires /output/entry.txt to be at most 120 UTF-8 characters,
# exactly one line, no trailing newline.
# Twist: the cat blames the human for the 3 a.m. zoomies, not itself —
# the review flips the usual complaint around, then softens it with
# the warm laptop, the cat's favourite bed.
JOKE = "Late food, shut doors, and your 3 a.m. zoomies woke ME — one star, but your warm laptop is still my favourite bed."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
