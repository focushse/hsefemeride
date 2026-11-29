# -*- coding: utf-8 -*-
import subprocess
import os
import json

base = "assets/efemerides"
folders = sorted([f for f in os.listdir(base) if os.path.isdir(os.path.join(base, f))])

def get_audio_duration(file_path):
    if not os.path.exists(file_path):
        return None
    try:
        # Use ffprobe if available
        cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", file_path]
        res = subprocess.run(cmd, capture_output=True, text=True)
        data = json.loads(res.stdout)
        return float(data["format"]["duration"])
    except Exception:
        # Fallback to estimating by file size of m4a or kokoro
        return None

# Let's check the first 25 folders
count = 0
for f in folders:
    m4a = os.path.join(base, f, "historia.m4a")
    if os.path.exists(m4a) and ("1978-01-01" in f or "2027" in f or "-01-" in f):
        dur = get_audio_duration(m4a)
        if dur:
            print(f"{f[:50]}: {dur:.1f}s ({int(dur//60)}:{int(dur%60):02d})")
            count += 1
            if count >= 15:
                break
