#!/usr/bin/env python3
"""Session Expired entry (v3): writes one line to /output/entry.txt (max 199 chars)."""
import os
NOTE = "For your security, session expired: your unsaved form was destroyed to protect it from you, the only person who knew the password."
assert len(NOTE) <= 199, "entry must be at most 199 characters"
assert "\n" not in NOTE.strip(), "entry must be a single line"
assert "security" in NOTE, "entry must land the security joke"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
