import os

TEXT = "I bought a plant to liven up my desk; it now has a will, a therapist, and very strong opinions about my watering schedule.\n"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
