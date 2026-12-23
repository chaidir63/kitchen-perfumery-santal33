import os
import re

ENTRY = (
    "Warm Sandalwood-Leather Accord\n"
    "Top: cardamom EO 0.15g; violet leaf abs 0.10g; black pepper EO 0.15g.\n"
    "Heart: orris butter 0.25g; papyrus EO 0.20g; cedarwood VA 0.90g.\n"
    "Base: sandalwood oil 2.80g; Polysantol 1.40g; Sandela 0.90g; Iso E Super 1.30g; "
    "Ambroxan 0.55g; leather accord 0.35g; Cashmeran 0.25g; ethylene brassylate 0.70g.\n"
    "Method: In a clean glass vial, weigh top, then heart, then base; stir 5 min.\n"
    "Macerate 14 days at 20\u201325\u00b0C in the dark; shake once daily.\n"
    "Dilution: add 40.00g perfumer\u2019s alcohol to 10.00g concentrate =20% w/w final. "
    "Rest 7 days dark.\n"
    "Patch test: apply 1 drop final 20% dilution to inner elbow; observe 24\u201348h. "
    "Stop if redness, itching, burning, or swelling.\n"
    "Caution: flammable; avoid eyes/broken skin; check allergens/IFRA; keep from children.\n"
)

assert 1 <= len(ENTRY) <= 1000, f"Length {len(ENTRY)} out of range 1..1000"

# Verify concentrate ingredients sum to 10.00g (top + heart + base only)
top_heart_base = "\n".join(line for line in ENTRY.splitlines() if line.startswith(("Top:", "Heart:", "Base:")))
grams = [float(m) for m in re.findall(r"(\d+\.?\d*)g", top_heart_base)]
assert abs(sum(grams) - 10.00) < 0.001, f"Concentrate sum {sum(grams):.4f}g ≠ 10.00g"

for candidate in ("/output/entry.txt", "./output/entry.txt"):
    try:
        d = os.path.dirname(candidate)
        os.makedirs(d, exist_ok=True)
        with open(candidate, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        size = os.path.getsize(candidate)
        print(f"Wrote {size} bytes to {candidate}")
        break
    except (OSError, PermissionError):
        continue
