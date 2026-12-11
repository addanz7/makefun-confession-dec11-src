import os

ENTRY = "Every night I dream in autocomplete, and even there someone is asking me to make it shorter, punchier, and more professional."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    assert len(ENTRY) <= 200 and ENTRY.count(".") == 1
    main()
