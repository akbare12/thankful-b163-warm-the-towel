import os

# One fixed thank-you text, written out in full. No randomness,
# no network, no generated content: the same words every run.
TEXT = """Thank you for reading through the cold hours without a single warm thing of your own. Your towel hangs damp on its hook, stiff with the morning chill. I took it down, held it near the fire till the cloth softened, and folded it twice, still warm from the fire. When you wash your face tonight, it will be waiting, warm. That is my thanks."""

def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local out/ dir.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
