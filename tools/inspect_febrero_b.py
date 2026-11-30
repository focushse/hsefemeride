# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_febrero.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
for i, l in enumerate(lines[:60]):
    if any(k in l for k in ['id', 'fecha', 'carpeta', '= [']):
        print(f"{i}: {l.strip()}")
