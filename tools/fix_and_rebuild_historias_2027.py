# -*- coding: utf-8 -*-
"""
Reparador y validador de sintaxis para historias_2027 en src_dev/index.html.
"""

import json
import re
import subprocess

SRC_DEV = "src_dev/index.html"
with open(SRC_DEV, "r", encoding="utf-8") as f:
    html = f.read()

start_tag = "const historias_2027 = ["
start_idx = html.find(start_tag)
end_idx = html.find("];", start_idx)

array_str = html[start_idx + len(start_tag):end_idx]

# Let's inspect where "2027-021" is and fix the malformed block
# We can cleanly reconstruct the 11 objects for 2027-021 to 2027-031
# from regenerate_enero_21_31.py

from regenerate_enero_21_31 import CASOS_ENERO_21_31

duraciones = {
    "2027-021": "2:38",
    "2027-022": "2:39",
    "2027-023": "2:43",
    "2027-024": "2:36",
    "2027-025": "2:32",
    "2027-026": "2:37",
    "2027-027": "2:35",
    "2027-028": "2:37",
    "2027-029": "2:32",
    "2027-030": "2:22",
    "2027-031": "2:37"
}

# Find the end of 2027-020
pos_20 = html.find('"id": "2027-020"')
pos_20_end = html.find('},\n', pos_20)
if pos_20_end == -1:
    pos_20_end = html.find('}\n', pos_20)
pos_20_end += 2 # include },\n

# Find the start of 2027-032 (first case of February)
pos_32 = html.find('"id": "2027-032"')
if pos_32 != -1:
    pos_32_start = html.rfind('{\n', start_idx, pos_32)
else:
    pos_32_start = end_idx

print(f"Rango de reemplazo limpio: {pos_20_end} a {pos_32_start}")

# Build clean JS for 2027-021 to 2027-031
clean_blocks = []
for c in CASOS_ENERO_21_31:
    obj = {
        "id": c["id"],
        "logo": "FOCUS HSE",
        "fecha": c["fecha"],
        "fechaPublicacion": c["fechaPublicacion"],
        "expediente": c["expediente"],
        "carpetaAssets": f"assets/efemerides/{c['carpeta']}/",
        "titular": c["titular"],
        "palabraResaltada": c["palabraResaltada"],
        "subtitulo": c["subtitulo"],
        "imagen": "portada.png",
        "etiquetaImagen": c["etiquetaImagen"],
        "tipoRiesgo": c["tipoRiesgo"],
        "duracionAudio": duraciones.get(c["id"], "2:30"),
        "parrafos": c["parrafos"],
        "puntosClave": [
            {
                "icono": "shield-alert",
                "titulo": pk.split(":")[0] if ":" in pk else "Lección Operativa",
                "texto": pk
            }
            for pk in c["puntosClave"]
        ],
        "pregunta": c["pregunta"],
        "fuente": c["fuente"]
    }
    clean_blocks.append("      " + json.dumps(obj, ensure_ascii=False, indent=8))

separator = ",\n"
new_middle_js = separator.join(clean_blocks)
if pos_32_start != end_idx:
    new_middle_js += ",\n"

new_html = html[:pos_20_end] + new_middle_js + html[pos_32_start:]

with open(SRC_DEV, "w", encoding="utf-8") as f:
    f.write(new_html)

print("✓ src_dev/index.html reparado.")

# Validate with node
scriptStartTag = '<script>'
scriptEndTag = '</script>'
s_idx = new_html.rfind(scriptStartTag)
e_idx = new_html.rfind(scriptEndTag)
jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

with open("temp_test.js", "w", encoding="utf-8") as f:
    f.write(jsCode)

res = subprocess.run(["node", "-c", "temp_test.js"], capture_output=True, text=True)
print("Node check exit code:", res.returncode)
if res.returncode == 0:
    print("✅ ¡Sintaxis de JavaScript 100% VÁLIDA!")
else:
    print("Error:", res.stderr)
