import os

# Sauvage-inspired home blend: bright bergamot over a peppered
# lavender heart, drying down to ambroxan warmed with vanilla.
# One 30 ml bottle at 18% EDP strength; concentrate is 5.40 ml.

LINES = [
    "Sauvage at Home (inspired-by, not the commercial formula) - 30 ml, 18% EDP",
    "Concentrate 5.40 ml: Calabrian bergamot FCF oil 1.35 ml (25%, top); lavender oil 1.08 ml (20%), Sichuan pepper oil 0.54 ml (10%), star anise oil 0.27 ml (5%) (heart); ambroxan 10% in DPG 1.62 ml (30%), vanilla absolute 10% 0.54 ml (10%) (base).",
    "Mix in glass, base first: ambroxan + vanilla, then lavender, anise, pepper, bergamot last. Swirl gently, cap, rest concentrate 48 hours dark.",
    "Dilute with 24.60 ml perfumer's alcohol (190-proof ethanol) = 30 ml at 18% EDP. Macerate 14 days cool/dark, swirling daily in week 1; rest 48 hours, bottle. Sparkling bergamot, spicy lavender heart, clean woody-amber drydown.",
    "Safety: patch-test on inner elbow, wait 24 hours, stop if irritated. Ethanol is flammable: no flames/sparks, ventilate, gloves, never ingest. Label date/ingredients; store upright, cool, dark, away from children. Check supplier/IFRA limits; FCF bergamot lowers phototoxicity.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(LINES) + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
