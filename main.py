#!/usr/bin/env python3
"""Session Expired entry: writes one line to /output/entry.txt (max 199 chars)."""
import os
NOTE = "Your session has expired. Your password is still correct, your progress is still gone, and the website is pretending this is your fault."
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
