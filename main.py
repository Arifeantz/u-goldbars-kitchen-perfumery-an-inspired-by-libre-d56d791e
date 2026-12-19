import os

ENTRY = """Kitchen Libre, one 30.0g bottle: an original inspired-by blend, not the proprietary formula. Weigh on a 0.1g scale into a glass spray bottle.
Top: lavender oil 0.6g, mandarin oil 0.5g, blackcurrant bud 0.2g, petitgrain oil 0.3g.
Heart: lavender oil 0.9g (lavender split top+heart, 1.5g in all), orange blossom 0.7g, jasmine 0.5g.
Base: white musk 0.6g, vanilla 0.5g, cedarwood oil 0.4g, ambergris accord 0.3g.
Perfumer's alcohol 24.5g (fragrance 5.5g + alcohol 24.5g = 30.0g, ~18% strength).
Mix base, then heart, then top, alcohol last; cap, shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily, then rest 2 days undisturbed.
Patch test: dab a little inside your elbow, wait 24 hours; do not use it if itching or redness appears.
"""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
