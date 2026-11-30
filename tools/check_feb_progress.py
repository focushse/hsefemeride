# -*- coding: utf-8 -*-
import os, time, subprocess, json

base = r"C:\D DCT\programas\hsefemeride\assets\efemerides"
now = time.time()

with open(r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_febrero.py", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = re.findall(r'"id":\s*"(2027-\d+)",\s*"fecha":\s*"([^"]+)",\s*"carpeta":\s*"([^"]+)"', text)
done = 0
print(f"Progreso de Febrero 2027 ({len(matches)} casos en total):\n")
for cid, fecha, carp in matches:
    p = os.path.join(base, carp, "historia.m4a")
    if os.path.exists(p):
        age = now - os.path.getmtime(p)
        sz = os.path.getsize(p)
        if age < 3000 and sz > 1500000:
            done += 1
            cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p]
            res = subprocess.run(cmd, capture_output=True, text=True)
            dur = float(json.loads(res.stdout)["format"]["duration"])
            print(f"  ✓ {cid} ({fecha}): {dur:.1f}s ({int(dur//60)}:{int(dur%60):02d}) - {sz/1024/1024:.2f} MB")

print(f"\nTotal completados al estándar >2m: {done}/{len(matches)}")
