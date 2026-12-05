import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

POEM = "\n".join([
    "The Draft That Stayed",
    "",
    "You still have it — the one you never sent,",
    "folded small inside the drafts, a room",
    "with one lit window in your phone.",
    "",
    "Your thumb hovers. The cursor blinks,",
    "patient as a pulse, and every night",
    "you open the door just far enough",
    "to hear it breathe: I miss you. I'm sorry.",
    "Come back. The words stand in a row",
    "like shoes left by the door, waiting",
    "for feet that never come.",
    "",
    "Some nights you almost knock. Your thumb",
    "rests on the glass like a hand on a door",
    "that opens only from the other side.",
    "",
    "You could delete it. You could send it.",
    "Instead you keep it, this small warm light",
    "that no one else will ever see —",
    "proof that once, you almost said",
    "the truest thing, and meant it.",
])

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(POEM)
