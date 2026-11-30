# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_febrero.py", "r", encoding="utf-8") as f:
    text = f.read()

import re
casos = re.findall(r'"id":\s*"(2027-\d+)",\s*"fecha":\s*"([^"]+)",\s*"carpeta":\s*"([^"]+)",\s*"titular":\s*"([^"]+)"', text)
print(f"Total casos en Febrero: {len(casos)}")
for c in casos:
    print(f"{c[0]} ({c[1]}): {c[3][:50]} | {c[2]}")
