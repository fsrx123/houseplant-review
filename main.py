import os
LINE = "You watered me once last Tuesday and then acted surprised I was still alive a week later — I call that optimistic neglect."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "output.txt"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
