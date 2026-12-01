# -*- coding: utf-8 -*-
"""Elimina únicamente carpetas vacías antiguas en la raíz de assets/efemerides/ (nunca toca 2026/ ni 2027/)."""
import os

ASSETS_DIR = r"C:\D DCT\programas\hsefemeride\assets\efemerides"
removed = 0
locked = 0
non_empty = 0

for d in sorted(os.listdir(ASSETS_DIR)):
    if d in ("2026", "2027"):
        continue
    p = os.path.join(ASSETS_DIR, d)
    if not os.path.isdir(p):
        continue
    if os.listdir(p):
        non_empty += 1
        continue
    try:
        os.rmdir(p)
        removed += 1
    except PermissionError:
        locked += 1

print(f"Limpieza completada -> Eliminadas: {removed} | Aún bloqueadas: {locked} | Con archivos (no tocadas): {non_empty}")
