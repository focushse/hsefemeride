# -*- coding: utf-8 -*-
import subprocess
import os
import json

base = "assets/efemerides"

with open("src_dev/index.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
# Find all 31 cases of January in historias_2027
pos_start = text.find("const historias_2027 = [")
pos_feb = text.find('"id": "2027-032"')
jan_str = text[pos_start:pos_feb]

matches = re.findall(r'"id":\s*"(2027-\d+)",.*?"fecha":\s*"([^"]+)",.*?"carpetaAssets":\s*"([^"]+)",.*?"titular":\s*"([^"]+)"', jan_str, re.DOTALL)

print(f"Total efemérides encontradas en Enero: {len(matches)}\n")
print(f"{'ID':<10} | {'FECHA':<10} | {'DURACIÓN':<10} | {'TITULAR'}")
print("-" * 75)

for cid, fecha, carp, tit in matches:
    m4a_path = os.path.join(carp, "historia.m4a")
    if os.path.exists(m4a_path):
        cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", m4a_path]
        res = subprocess.run(cmd, capture_output=True, text=True)
        dur = float(json.loads(res.stdout)["format"]["duration"])
        dur_str = f"{int(dur//60)}:{int(dur%60):02d} ({dur:.0f}s)"
    else:
        dur_str = "N/A"
    print(f"{cid:<10} | {fecha:<10} | {dur_str:<10} | {tit[:38]}")
