# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_011_020.py", "r", encoding="utf-8") as f:
    code = f.read()

pos = code.find('"id": "2027-020"')
pos_end = code.find('\ndef ', pos)
print("Rest of 2027-020:")
print(code[pos+500:pos_end].strip())
