#!/usr/bin/env python3
"""Session Expired entry: writes one line to /output/entry.txt (max 199 chars)."""
import os
NOTE = "Session expired, for your security: we deleted your unsaved form to protect it from the one person who knew your password — you, three minutes ago."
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
