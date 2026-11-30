import os
import sys
import json
import subprocess
from datetime import date, timedelta

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")

with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

s_tag = "const historias_2027 = ["
s_idx = html.find(s_tag)
e_idx = html.find("];", s_idx)
js_blob = html[s_idx + len(s_tag)-1 : e_idx+1]
historias_2027 = json.loads(js_blob)

print(f"=== AUDITORÍA PROFUNDA DE HISTORIAS 2027 ({len(historias_2027)} casos) ===")

MESES_ES = {
    "01": "ENERO", "02": "FEBRERO", "03": "MARZO", "04": "ABRIL",
    "05": "MAYO", "06": "JUNIO", "07": "JULIO", "08": "AGOSTO",
    "09": "SEPTIEMBRE", "10": "OCTUBRE", "11": "NOVIEMBRE", "12": "DICIEMBRE"
}

# 1. Comprobar coherencia de fechas y días
fecha_incoherencias = []
audios_cortos_2027 = []
carpetas_inexistentes = []
carpetas_2027_usadas = set()

for idx, h in enumerate(historias_2027, 1):
    hid = h["id"]
    fecha_text = h.get("fecha", "")
    fp = h.get("fechaPublicacion", "")
    titular = h.get("titular", "")
    carpeta_rel = h.get("carpetaAssets", "")
    carpeta_nom = carpeta_rel.replace("assets/efemerides/", "").strip("/")
    carpetas_2027_usadas.add(carpeta_nom)

    # Comprobar si la fecha de texto y fechaPublicacion coinciden
    # fp format: YYYY-MM-DD
    if fp:
        partes = fp.split("-")
        mes_num = partes[1]
        dia_num = partes[2]
        mes_nombre = MESES_ES.get(mes_num, "")
        dia_esperado = f"{int(dia_num):02d} {mes_nombre}"
        if dia_esperado.upper() not in fecha_text.upper():
            fecha_incoherencias.append((hid, fecha_text, fp, titular))

    # Comprobar existencia de carpeta y duración de audio
    carpeta_abs = os.path.join(ASSETS_DIR, carpeta_nom)
    if not os.path.exists(carpeta_abs):
        carpetas_inexistentes.append((hid, carpeta_nom))
    else:
        audio_path = os.path.join(carpeta_abs, "historia.m4a")
        if not os.path.exists(audio_path):
            audios_cortos_2027.append((hid, carpeta_nom, 0, "NO EXISTE AUDIO"))
        else:
            try:
                cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_path]
                res = subprocess.run(cmd, capture_output=True, text=True)
                d = json.loads(res.stdout)
                sec = float(d["format"]["duration"])
                if sec < 120.0:
                    audios_cortos_2027.append((hid, carpeta_nom, sec, f"{sec:.1f}s"))
            except Exception as e:
                audios_cortos_2027.append((hid, carpeta_nom, 0, f"Error ffprobe: {e}"))

print(f"\n1. Incoherencias de Fecha (fecha texto vs fechaPublicacion): {len(fecha_incoherencias)}")
for inc in fecha_incoherencias:
    print(f"   - ID {inc[0]}: Texto '{inc[1]}' vs FechaPub '{inc[2]}' | Titular: {inc[3]}")

print(f"\n2. Carpetas Inexistentes en 2027: {len(carpetas_inexistentes)}")
for ci in carpetas_inexistentes:
    print(f"   - ID {ci[0]}: {ci[1]}")

print(f"\n3. Audios de 2027 menores a 2:00 minutos (<120s): {len(audios_cortos_2027)}")
for ac in audios_cortos_2027:
    print(f"   - ID {ac[0]}: {ac[1]} -> Duración: {ac[3]}")

# 4. Revisar todas las carpetas en assets/efemerides/
todas_carpetas = [d for d in os.listdir(ASSETS_DIR) if os.path.isdir(os.path.join(ASSETS_DIR, d))]
print(f"\nTotal carpetas en assets/efemerides/: {len(todas_carpetas)}")

# Extraer historias_2026 también para no tocar 2026 sin querer
s_tag_26 = "const historias_2026 = ["
s_idx_26 = html.find(s_tag_26)
carpetas_2026_usadas = set()
if s_idx_26 != -1:
    e_idx_26 = html.find("];", s_idx_26)
    js_blob_26 = html[s_idx_26 + len(s_tag_26)-1 : e_idx_26+1]
    historias_2026 = json.loads(js_blob_26)
    for h in historias_2026:
        c_rel = h.get("carpetaAssets", "")
        c_nom = c_rel.replace("assets/efemerides/", "").strip("/")
        carpetas_2026_usadas.add(c_nom)
print(f"Total carpetas usadas en 2026: {len(carpetas_2026_usadas)}")
print(f"Total carpetas usadas en 2027: {len(carpetas_2027_usadas)}")

carpetas_huerfanas = []
for c in todas_carpetas:
    if c not in carpetas_2026_usadas and c not in carpetas_2027_usadas:
        # Medir duración de audio si existe
        audio_p = os.path.join(ASSETS_DIR, c, "historia.m4a")
        dur_str = "SIN AUDIO"
        if os.path.exists(audio_p):
            try:
                cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_p]
                res = subprocess.run(cmd, capture_output=True, text=True)
                d = json.loads(res.stdout)
                sec = float(d["format"]["duration"])
                dur_str = f"{sec:.1f}s ({sec/60:.2f} min)"
            except Exception:
                dur_str = "ERROR FFPROBE"
        carpetas_huerfanas.append((c, dur_str))

print(f"\n4. Carpetas HUÉRFANAS en assets/efemerides/ (no usadas ni en 2026 ni en 2027): {len(carpetas_huerfanas)}")
for ch in carpetas_huerfanas[:30]:
    print(f"   - {ch[0]} -> Audio: {ch[1]}")
if len(carpetas_huerfanas) > 30:
    print(f"   ... y {len(carpetas_huerfanas)-30} más.")
