#!/usr/bin/env python3
"""Write the GPS one-liner to /output/entry.txt for make.fun.

Bounty: The GPS Has No Idea Where You Are
Slug: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52
"""
import os

ENTRY = "In 500 feet, turn right — and in 400 feet, I will pretend that never happened."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
