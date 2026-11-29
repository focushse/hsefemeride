# -*- coding: utf-8 -*-
with open("temp_test.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

in_2027 = False
case_id = "start"
case_brace = 0

for i, line in enumerate(lines):
    if "const historias_2027 = [" in line:
        in_2027 = True
        continue
    if in_2027:
        if '"id": "2027-' in line:
            if case_brace != 0:
                print(f"Error antes de {line.strip()}: case_brace={case_brace} en {case_id}")
            case_id = line.strip()
            case_brace = 0
        for ch in line:
            if ch == '{':
                case_brace += 1
            elif ch == '}':
                case_brace -= 1
        if "];" in line:
            print(f"Final con {case_id}: case_brace={case_brace}")
            break
