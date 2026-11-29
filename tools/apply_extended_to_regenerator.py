# -*- coding: utf-8 -*-
import json
from build_enero_21_31_extended import GUIONES_380

with open("tools/regenerate_enero_21_31.py", "r", encoding="utf-8") as f:
    text = f.read()

# Let's replace each guionLargo in CASOS_ENERO_21_31
for cid, gtext in GUIONES_380.items():
    # Find "id": "cid"
    pos = text.find(f'"id": "{cid}"')
    if pos != -1:
        # find "guionLargo": (
        pos_g = text.find('"guionLargo": (', pos)
        pos_end = text.find('),', pos_g)
        if pos_g != -1 and pos_end != -1:
            # Format text as python string tuple or simple triple quotes or string
            clean_str = json.dumps(gtext, ensure_ascii=False)
            new_guion = f'"guionLargo": {clean_str}'
            text = text[:pos_g] + new_guion + text[pos_end + 1:]

with open("tools/regenerate_enero_21_31.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Updated tools/regenerate_enero_21_31.py successfully with calibrated guiones.")
