# -*- coding: utf-8 -*-
with open("tools/batch_efemerides_2027_febrero.py", "r", encoding="utf-8") as f:
    code = f.read()

start = code.find("FEBRERO_2027_DATA = [")
end = code.find("\ndef ", start)

local_vars = {}
exec(code[start:end], {}, local_vars)
data = local_vars["FEBRERO_2027_DATA"]

print(f"Total casos en Febrero: {len(data)}")
for c in data:
    words = len(c["guionLargo"].split())
    print(f"{c['id']} | {c['fecha']} | {words} pal | {c['titular'][:40]} | {c['carpeta']}")
