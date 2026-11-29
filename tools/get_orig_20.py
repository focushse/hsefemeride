# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_011_020.py", "r", encoding="utf-8") as f:
    code = f.read()

pos = code.find('"id": "2027-020"')
pos_end = code.find('def procesar_caso', pos)
print("Original 2027-020:")
print(code[pos:pos_end].strip()[:1000])
