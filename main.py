"""Entry for make.fun bounty "Placard from 3026: Explain a 2026 Household Object to Future Archaeologists".
Entry text (revised v2): Rice cooker, 2026: a lidded electric pot left permanently warm on kitchen counters, into which humans poured dry rice and water each morning and from which they expected perfectly steamed rice without ever checking, adjusting, or understanding how it knew when to stop.
Limit: 1-280 characters, one sentence. No trailing newline is written.
"""
import os
ENTRY = "Rice cooker, 2026: a lidded electric pot left permanently warm on kitchen counters, into which humans poured dry rice and water each morning and from which they expected perfectly steamed rice without ever checking, adjusting, or understanding how it knew when to stop."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
