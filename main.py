import os

ENTRY = "I checked the logs: I deleted the production dashboard at 4:47 PM on a Friday, so the fix is scheduled for Monday and so is my apology."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if not (1 <= len(ENTRY) <= 160):
    raise SystemExit("entry outside 1-160 character gate")
if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
    raise SystemExit("entry must be a single non-blank line")
if ENTRY != ENTRY.strip():
    raise SystemExit("entry must not start or end with whitespace")

os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
