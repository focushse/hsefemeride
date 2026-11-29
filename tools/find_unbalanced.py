# -*- coding: utf-8 -*-
with open("temp_test.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

brace_count = 0
bracket_count = 0
in_2027 = False

for i, line in enumerate(lines):
    if "const historias_2027 = [" in line:
        in_2027 = True
        bracket_count += 1
        continue
    if in_2027:
        for ch in line:
            if ch == '{':
                brace_count += 1
            elif ch == '}':
                brace_count -= 1
            elif ch == '[':
                bracket_count += 1
            elif ch == ']':
                bracket_count -= 1
        if "];" in line:
            print(f"Al llegar a '];' en linea {i+1}: brace_count={brace_count}, bracket_count={bracket_count}")
            break
        if brace_count < 0 or bracket_count < 1:
            print(f"Desbalance en linea {i+1}: brace_count={brace_count}, bracket_count={bracket_count}")
            print(line.rstrip())
            break
