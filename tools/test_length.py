# -*- coding: utf-8 -*-
import json
import os
import subprocess

# Let's inspect the actual duration of 2027-001 audio file
p = "assets/efemerides/1978-01-01-desorientacion-espacial-horizonte-artificial-air-india-855-mar-arabigo/historia.m4a"
cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p]
res = subprocess.run(cmd, capture_output=True, text=True)
data = json.loads(res.stdout)
dur = float(data["format"]["duration"])
print(f"2027-001 Duracion real ffprobe: {dur:.1f}s ({int(dur//60)}:{int(dur%60):02d})")

# Let's check word count in its guion-reel or content
with open("tools/batch_efemerides_2027_001_010.py", encoding="utf-8") as f:
    text = f.read()

import re
m = re.search(r'"id": "2027-001".*?"guionLargo": \((.*?)\)\n', text, re.DOTALL)
if m:
    g_text = m.group(1).replace('"', '').replace('\n', ' ')
    words = g_text.split()
    print(f"2027-001 Palabras en guionLargo: {len(words)}")
    print(f"Ratio segundos por palabra: {dur / len(words):.2f} s/palabra")
