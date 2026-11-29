# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_021_031.py", "r", encoding="utf-8") as f:
    text = f.read()

import re
casos = re.findall(r'"id":\s*"(2027-\d+)"', text)
print(f"Total casos: {len(casos)}")
pos_start = text.find("LOTE_2027_21_31 = [")
pos_helper = text.find("def procesar_caso(")
print(f"Start: {pos_start}, Helper: {pos_helper}")
