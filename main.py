"""The Printer Excuse Open — writes one excuse line to /output/entry.txt.

Stdlib only, deterministic: the same line every run.
"""
import os

LINE = "It worked fine all week, then it saw my 9 a.m. deadline and retired on the spot."

def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
