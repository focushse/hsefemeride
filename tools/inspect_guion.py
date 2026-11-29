# -*- coding: utf-8 -*-
def load_data(path, var_name):
    with open(path, 'r', encoding='utf-8') as f:
        code = f.read()
    local_vars = {}
    start = code.find(f"{var_name} = [")
    if start == -1:
        return []
    end = code.find("\ndef ", start)
    sub = code[start:end].strip()
    exec(sub, {}, local_vars)
    return local_vars.get(var_name, [])

for p, v in [("tools/batch_efemerides_2027_011_020.py", "LOTE_2027_11_20"),
             ("tools/batch_efemerides_2027_021_031.py", "LOTE_2027_21_31")]:
    casos = load_data(p, v)
    print(f"\n{p}: {len(casos)} casos")
    for c in casos:
        words = len(c.get("guionLargo", "").split())
        print(f"  {c['id']} ({c['fecha']}): {words} palabras -> {c['titular']}")
