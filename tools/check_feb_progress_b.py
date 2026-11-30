# -*- coding: utf-8 -*-
import os, time, subprocess, json
import importlib.util

spec = importlib.util.spec_from_file_location("feb_mod", "tools/regenerate_febrero_master.py")
feb_mod = importlib.util.module_from_spec(spec)
# Don't run main
feb_mod.__name__ = "not_main"
spec.loader.exec_module(feb_mod)

base_data = getattr(feb_mod, "BASE_FEBRERO_DATA", [])
print(f"Total casos cargados: {len(base_data)}")

base = r"C:\D DCT\programas\hsefemeride\assets\efemerides"
now = time.time()
done = 0

for c in base_data:
    p = os.path.join(base, c["carpeta"], "historia.m4a")
    if os.path.exists(p):
        age = now - os.path.getmtime(p)
        sz = os.path.getsize(p)
        if age < 3600 and sz > 1500000:
            done += 1
            cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p]
            res = subprocess.run(cmd, capture_output=True, text=True)
            dur = float(json.loads(res.stdout)["format"]["duration"])
            print(f"  ✓ {c['id']} ({c['fecha']}): {dur:.1f}s ({int(dur//60)}:{int(dur%60):02d}) - {sz/1024/1024:.2f} MB")

print(f"\nTotal completados al estándar >2m: {done}/{len(base_data)}")
