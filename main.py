#!/usr/bin/env python3
"""BLEU KITCHEN - print a simple DIY perfume recipe (grams)."""
import os

TITLE = 'BLEU KITCHEN — DIY citrus-wood perfume you mix yourself: 9 oils, 50 grams total, 14 days maceration, 3 safety checks'
RECIPE = 'BLEU KITCHEN — DIY citrus-wood perfume you mix yourself: 9 oils, 50 grams total, 14 days maceration, 3 safety checks\n\nA short, simple kitchen recipe inspired only by the publicly described\nnotes of Bleu de Chanel (citrus / ginger / mint over jasmine / nutmeg\nover sandalwood / cedar / incense). This is an original home blend in\nthat spirit, not the real formula. Makes one 50 g bottle, about 6%\nfragrance strength — light, fresh, woody, and hard to overdo.\n\nYOU NEED\nA kitchen scale (0.01 g if possible), a clean dark glass bottle,\nperfumer\'s alcohol (or 190-proof Everclear / high-proof vodka),\nand these essential oils — use distilled/FCF lemon to avoid sun\nsensitivity.\n\nINGREDIENTS (grams)\n  Perfumer\'s alcohol ............ 47.00 g\n  TOP — the bright opening\n  Lemon oil (distilled/FCF) .....  0.60 g\n  Grapefruit oil ................  0.50 g\n  Peppermint oil ................  0.10 g\n  Ginger oil ....................  0.20 g\n  HEART — the warm middle\n  Jasmine oil / absolute 10% ....  0.40 g\n  Nutmeg oil ....................  0.15 g\n  BASE — the dry woody dry-down\n  Sandalwood oil ................  0.50 g\n  Cedarwood oil (Atlas) .........  0.35 g\n  Frankincense oil (incense) ....  0.20 g\n  -----------------------------------------\n  TOTAL ......................... 50.00 g  (3.00 g oils + 47.00 g alcohol)\n\nMIXING (10 minutes)\n1. Put the empty bottle on the scale and tare it to zero.\n2. Add the oils in order base, heart, top (heaviest first), taring\n   or noting each weight. Swirl gently after each layer.\n3. Add the 47.00 g alcohol, cap tightly, and shake 30 seconds.\n4. Label it with the date and "6% — do not use yet".\n\nMACERATION (14 days)\n5. Rest 14 days in a cool, dark cupboard. Shake gently once a day\n   for the first 3 days, then leave it alone. The sharp alcohol\n   edge softens and the citrus melts into the woods around day 10.\n6. Optional: chill overnight in the fridge, then pour through a\n   coffee filter for a clear finish. Bottle and rest 1 more day.\n\nSAFETY — 3 checks before wearing\n1. Patch test: dab a drop on the inner elbow, wait 24 hours, and\n   only wear it if there is no redness, itching, or burning.\n2. Keep it off broken skin, eyes, and mucous membranes; never\n   ingest it; keep away from flames (alcohol is flammable) and\n   from children and pets.\n3. If you are pregnant, asthmatic, or fragrance-sensitive, skip\n   it or ask a doctor first. Stop using it if irritation appears,\n   and wash with soap and water. Citrus oils can react with sun,\n   so apply to covered skin or in the evening.\n\nHOW IT WEARS\nFirst 15 minutes: lemon, grapefruit, a cool mint-ginger sparkle.\nHour 1: jasmine softens the spice of nutmeg. Hours 2–4: clean\nsandalwood and cedar with a faint incense smoke. Spray 2–3 times\non pulse points; reapply after 4 hours rather than spraying more.\n'

OILS_G = [0.60, 0.50, 0.10, 0.20, 0.40, 0.15, 0.50, 0.35, 0.20]  # 9 oils
ALCOHOL_G = 47.00

def main():
    assert len(OILS_G) == 9
    assert abs(sum(OILS_G) + ALCOHOL_G - 50.00) < 1e-9, "must total 50 grams"
    print(RECIPE)
    for path in ("/output/entry.txt", "out/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
        except OSError:
            pass  # best effort only; stdout is the entry

if __name__ == "__main__":
    main()
