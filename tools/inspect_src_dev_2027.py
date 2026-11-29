# -*- coding: utf-8 -*-
import json
import re

with open("src_dev/index.html", "r", encoding="utf-8") as f:
    text = f.read()

start_tag = "const historias_2027 = ["
start_idx = text.find(start_tag)
end_idx = text.find("];", start_idx)

json_str = text[start_idx + len(start_tag) - 1:end_idx + 1]
# Some properties might not be strict JSON (like trailing commas), let's parse with regex
ids = re.findall(r'"id":\s*"(2027-\d+)"', json_str)
print(f"Total IDs in historias_2027: {len(ids)}")
print(f"Rango: {ids[0]} a {ids[-1]}")
