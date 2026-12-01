# -*- coding: utf-8 -*-
"""
Auditoría Profunda de Archivo HSE (Ediciones 2026 y 2027)
Soporta estructura organizada por año y prefijo correlativo:
  assets/efemerides/2026/<MM-DD>_<slug>/
  assets/efemerides/2027/<MM-DD>_<slug>/
"""

import os
import re
import sys
import json
import subprocess

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")

with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()


def load_array(var_name: str):
    tag = f"const {var_name} = ["
    s_idx = html.find(tag)
    if s_idx == -1:
        return []
    e_idx = html.find("];", s_idx)
    return json.loads(html[s_idx + len(tag) - 1 : e_idx + 1])


historias_2026 = load_array("historias_2026")
historias_2027 = load_array("historias_2027")

print(f"=== AUDITORÍA PROFUNDA DE HISTORIAS 2027 ({len(historias_2027)} casos) y 2026 ({len(historias_2026)} casos) ===")

MESES_ES = {
    "01": "ENERO", "02": "FEBRERO", "03": "MARZO", "04": "ABRIL",
    "05": "MAYO", "06": "JUNIO", "07": "JULIO", "08": "AGOSTO",
    "09": "SEPTIEMBRE", "10": "OCTUBRE", "11": "NOVIEMBRE", "12": "DICIEMBRE"
}

fecha_incoherencias = []
slug_descalces_2027 = []
audios_cortos_2027 = []
carpetas_inexistentes_2027 = []
carpetas_inexistentes_2026 = []
carpetas_2027_usadas = set()
carpetas_2026_usadas = set()

for h in historias_2027:
    hid = h["id"]
    fecha_text = h.get("fecha", "")
    fp = h.get("fechaPublicacion", "")
    titular = h.get("titular", "")
    carpeta_rel = h.get("carpetaAssets", "")
    sub_rel = carpeta_rel.replace("assets/efemerides/", "").strip("/")
    carpetas_2027_usadas.add(sub_rel)

    if fp:
        _, mes_num, dia_num = fp.split("-")
        mes_nombre = MESES_ES.get(mes_num, "")
        dia_esperado = f"{int(dia_num):02d} {mes_nombre}"
        if dia_esperado.upper() not in fecha_text.upper():
            fecha_incoherencias.append((hid, fecha_text, fp, titular))

        # Validar prefijo MM-DD_ y fecha histórica YYYY-MM-DD- en el nombre de carpeta
        folder_name = sub_rel.split("/")[-1]
        m = re.match(r"^(\d{2})-(\d{2})_(\d{4})-(\d{2})-(\d{2})-", folder_name)
        if not m or m.group(1) != mes_num or m.group(2) != dia_num or m.group(4) != mes_num or m.group(5) != dia_num:
            slug_descalces_2027.append((hid, fp, sub_rel))

    carpeta_abs = os.path.join(ASSETS_DIR, *sub_rel.split("/"))
    if not os.path.isdir(carpeta_abs):
        carpetas_inexistentes_2027.append((hid, sub_rel))
    else:
        audio_path = os.path.join(carpeta_abs, "historia.m4a")
        if not os.path.exists(audio_path):
            audios_cortos_2027.append((hid, sub_rel, 0, "NO EXISTE AUDIO"))
        else:
            try:
                cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_path]
                res = subprocess.run(cmd, capture_output=True, text=True)
                d = json.loads(res.stdout)
                sec = float(d["format"]["duration"])
                if sec < 120.0:
                    audios_cortos_2027.append((hid, sub_rel, sec, f"{sec:.1f}s"))
            except Exception as e:
                audios_cortos_2027.append((hid, sub_rel, 0, f"Error ffprobe: {e}"))

for h in historias_2026:
    hid = h["id"]
    carpeta_rel = h.get("carpetaAssets", "")
    sub_rel = carpeta_rel.replace("assets/efemerides/", "").strip("/")
    carpetas_2026_usadas.add(sub_rel)
    carpeta_abs = os.path.join(ASSETS_DIR, *sub_rel.split("/"))
    if not os.path.isdir(carpeta_abs):
        carpetas_inexistentes_2026.append((hid, sub_rel))

print(f"\n1. Incoherencias de Fecha (fecha texto vs fechaPublicacion) 2027: {len(fecha_incoherencias)}")
for inc in fecha_incoherencias:
    print(f"   - ID {inc[0]}: Texto '{inc[1]}' vs FechaPub '{inc[2]}' | Titular: {inc[3]}")

print(f"\n2. Descalces de prefijo/slug histórico en 2027: {len(slug_descalces_2027)}")
for sd in slug_descalces_2027:
    print(f"   - ID {sd[0]} ({sd[1]}): {sd[2]}")

print(f"\n3. Carpetas Inexistentes -> 2027: {len(carpetas_inexistentes_2027)} | 2026: {len(carpetas_inexistentes_2026)}")
for ci in carpetas_inexistentes_2027 + carpetas_inexistentes_2026:
    print(f"   - ID {ci[0]}: {ci[1]}")

print(f"\n4. Audios de 2027 menores a 2:00 minutos (<120s): {len(audios_cortos_2027)}")
for ac in audios_cortos_2027:
    print(f"   - ID {ac[0]}: {ac[1]} -> Duración: {ac[3]}")

# Escanear todas las carpetas físicas en assets/efemerides/2026, assets/efemerides/2027 y raíz
carpetas_fisicas = set()
carpetas_sueltas_raiz = []
for entry in os.listdir(ASSETS_DIR):
    full = os.path.join(ASSETS_DIR, entry)
    if not os.path.isdir(full):
        continue
    if entry in ("2026", "2027"):
        for sub in os.listdir(full):
            if os.path.isdir(os.path.join(full, sub)):
                carpetas_fisicas.add(f"{entry}/{sub}")
    else:
        carpetas_sueltas_raiz.append(entry)
        carpetas_fisicas.add(entry)

print(f"\nTotal carpetas físicas en 2026/ + 2027/: {len(carpetas_fisicas)}")
print(f"Total carpetas usadas en 2026: {len(carpetas_2026_usadas)}")
print(f"Total carpetas usadas en 2027: {len(carpetas_2027_usadas)}")
print(f"Carpetas sueltas en raíz de assets/efemerides/: {len(carpetas_sueltas_raiz)}")

carpetas_huerfanas = sorted(carpetas_fisicas - carpetas_2026_usadas - carpetas_2027_usadas)
print(f"\n5. Carpetas HUÉRFANAS (no usadas ni en 2026 ni en 2027): {len(carpetas_huerfanas)}")
for ch in carpetas_huerfanas[:30]:
    print(f"   - {ch}")

errores = (
    len(fecha_incoherencias)
    + len(slug_descalces_2027)
    + len(carpetas_inexistentes_2027)
    + len(carpetas_inexistentes_2026)
    + len(audios_cortos_2027)
    + len(carpetas_sueltas_raiz)
    + len(carpetas_huerfanas)
)
if errores > 0:
    sys.exit(1)
print("\n✓ AUDITORÍA GLOBAL 2026+2027 SUPERADA CON 0 ERRORES.")
