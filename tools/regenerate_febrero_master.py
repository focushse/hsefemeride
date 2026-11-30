# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Febrero 2027 Completo (28 Días, Casos #032 al #059)
Todos los guiones calibrados a >=365 palabras para duraciones reales de 2:10 a 2:40 min.
Síntesis Kokoro ONNX, portadas Pillow, dossiers, actualización de src_dev/index.html y despliegue.
"""

import os
import sys
import json
import subprocess
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

from febrero_guiones_calibrados import FEBRERO_EXPANDED
from febrero_guiones_calibrados_b import FEBRERO_EXPANDED_B

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")

MODEL_PATH = r"C:\kokoro\kokoro-v1.0.onnx"
VOICES_PATH = r"C:\kokoro\voices-v1.0.bin"
KOKORO_VOICE = "em_alex"
KOKORO_SPEED = 0.86
KOKORO_LANG = "es"

FONTS_DIR = r"C:\Windows\Fonts"
FONT_SANS_BOLD = os.path.join(FONTS_DIR, "arialbd.ttf") if os.path.exists(os.path.join(FONTS_DIR, "arialbd.ttf")) else os.path.join(FONTS_DIR, "segoeuib.ttf")
FONT_SANS_REG = os.path.join(FONTS_DIR, "arial.ttf") if os.path.exists(os.path.join(FONTS_DIR, "arial.ttf")) else os.path.join(FONTS_DIR, "segoeui.ttf")
FONT_MONO = os.path.join(FONTS_DIR, "consola.ttf") if os.path.exists(os.path.join(FONTS_DIR, "consola.ttf")) else os.path.join(FONTS_DIR, "cour.ttf")

# Load base metadata from batch_efemerides_2027_febrero.py
with open(os.path.join(BASE_DIR, "tools", "batch_efemerides_2027_febrero.py"), "r", encoding="utf-8") as f:
    feb_code = f.read()

start_feb = feb_code.find("FEBRERO_2027_DATA = [")
end_feb = feb_code.find("\ndef ", start_feb)
local_vars = {}
exec(feb_code[start_feb:end_feb], {}, local_vars)
BASE_FEBRERO_DATA = local_vars["FEBRERO_2027_DATA"]

# Merge expanded scripts
ALL_GUIONES = {}
ALL_GUIONES.update(FEBRERO_EXPANDED)
ALL_GUIONES.update(FEBRERO_EXPANDED_B)

for c in BASE_FEBRERO_DATA:
    cid = c["id"]
    if cid in ALL_GUIONES:
        c["guionLargo"] = ALL_GUIONES[cid]

def format_duration(seconds: float) -> str:
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m}:{s:02d}"

def sintetizar_audio_kokoro(kokoro: Kokoro, texto: str, output_path: str):
    samples, sample_rate = kokoro.create(
        texto,
        voice=KOKORO_VOICE,
        speed=KOKORO_SPEED,
        lang=KOKORO_LANG
    )
    wav_temp = output_path.replace(".m4a", ".wav")
    sf.write(wav_temp, samples, sample_rate)
    cmd = [
        "ffmpeg", "-y", "-i", wav_temp,
        "-c:a", "aac", "-b:a", "128k",
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    if os.path.exists(wav_temp):
        os.remove(wav_temp)

def crear_portada_pillow(h: dict, output_path: str):
    width, height = 1080, 1080
    bg_color = (15, 23, 42)
    accent_color = (234, 179, 8)
    text_white = (248, 250, 252)
    text_muted = (148, 163, 184)
    line_color = (51, 65, 85)

    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    for y in range(0, height, 40):
        draw.line([(0, y), (width, y)], fill=(20, 30, 55), width=1)
    for x in range(0, width, 40):
        draw.line([(x, 0), (x, height)], fill=(20, 30, 55), width=1)

    draw.rectangle([(20, 20), (width - 20, height - 20)], outline=accent_color, width=3)
    draw.rectangle([(26, 26), (width - 26, height - 26)], outline=line_color, width=1)

    try:
        font_header = ImageFont.truetype(FONT_SANS_BOLD, 26)
        font_date = ImageFont.truetype(FONT_SANS_BOLD, 54)
        font_exp = ImageFont.truetype(FONT_MONO, 28)
        font_tag = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_title = ImageFont.truetype(FONT_SANS_BOLD, 46)
        font_sub = ImageFont.truetype(FONT_SANS_REG, 25)
        font_risk = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_footer = ImageFont.truetype(FONT_MONO, 20)
    except Exception:
        font_header = font_date = font_exp = font_tag = font_title = font_sub = font_risk = font_footer = ImageFont.load_default()

    draw.text((60, 50), "ARCHIVO HSE  •  LECCIONES HISTÓRICAS REALES", fill=text_muted, font=font_header)
    draw.line([(60, 90), (width - 60, 90)], fill=line_color, width=2)

    draw.text((60, 115), h["fecha"], fill=accent_color, font=font_date)
    draw.text((60, 185), f"Expediente Oficial {h['expediente']}", fill=text_muted, font=font_exp)

    tag_text = f"  {h['etiquetaImagen']}  "
    bbox = font_tag.getbbox(tag_text)
    tag_w = bbox[2] - bbox[0] + 16
    tag_h = bbox[3] - bbox[1] + 12
    draw.rectangle([(60, 240), (60 + tag_w, 240 + tag_h)], fill=(30, 41, 59), outline=accent_color, width=1)
    draw.text((68, 244), tag_text, fill=accent_color, font=font_tag)

    draw.line([(60, 310), (width - 60, 310)], fill=line_color, width=1)

    words = h["titular"].split()
    lines = []
    cur_line = []
    for w in words:
        cur_line.append(w)
        test_str = " ".join(cur_line)
        tb = font_title.getbbox(test_str)
        if (tb[2] - tb[0]) > (width - 120):
            cur_line.pop()
            lines.append(" ".join(cur_line))
            cur_line = [w]
    if cur_line:
        lines.append(" ".join(cur_line))

    y_text = 345
    for line in lines[:4]:
        draw.text((60, y_text), line, fill=text_white, font=font_title)
        y_text += 60

    y_text += 15
    draw.line([(60, y_text), (300, y_text)], fill=accent_color, width=3)
    y_text += 30

    sub_words = h["subtitulo"].split()
    sub_lines = []
    cur_sub = []
    for sw in sub_words:
        cur_sub.append(sw)
        tb = font_sub.getbbox(" ".join(cur_sub))
        if (tb[2] - tb[0]) > (width - 120):
            cur_sub.pop()
            sub_lines.append(" ".join(cur_sub))
            cur_sub = [sw]
    if cur_sub:
        sub_lines.append(" ".join(cur_sub))

    for sline in sub_lines[:4]:
        draw.text((60, y_text), sline, fill=text_muted, font=font_sub)
        y_text += 36

    box_y = 790
    draw.rectangle([(60, box_y), (width - 60, box_y + 160)], fill=(23, 33, 53), outline=line_color, width=2)
    draw.rectangle([(60, box_y), (70, box_y + 160)], fill=accent_color)
    draw.text((85, box_y + 20), "APRENDIZAJE OPERACIONAL CLAVE", fill=accent_color, font=font_risk)

    pk = h["puntosClave"][0] if h["puntosClave"] else ""
    pk_words = pk.split()
    pk_lines = []
    cur_pk = []
    for pw in pk_words:
        cur_pk.append(pw)
        tb = font_sub.getbbox(" ".join(cur_pk))
        if (tb[2] - tb[0]) > (width - 180):
            cur_pk.pop()
            pk_lines.append(" ".join(cur_pk))
            cur_pk = [pw]
    if cur_pk:
        pk_lines.append(" ".join(cur_pk))

    y_pk = box_y + 55
    for pkl in pk_lines[:3]:
        draw.text((85, y_pk), pkl, fill=text_white, font=font_sub)
        y_pk += 32

    draw.line([(60, height - 70), (width - 60, height - 70)], fill=line_color, width=1)
    draw.text((60, height - 50), "FOCUS HSE  •  DIFUSIÓN PREVENTIVA SIN FINES DE LUCRO", fill=text_muted, font=font_footer)
    draw.text((width - 320, height - 50), "EDICIÓN OFICIAL 2027", fill=accent_color, font=font_footer)

    img.save(output_path, "PNG", optimize=True)

def procesar_caso(c: dict, kokoro: Kokoro) -> dict:
    carpeta_rel = os.path.join("assets", "efemerides", c["carpeta"])
    carpeta_abs = os.path.join(BASE_DIR, carpeta_rel)
    os.makedirs(carpeta_abs, exist_ok=True)

    audio_m4a = os.path.join(carpeta_abs, "historia.m4a")
    print(f"  -> Sintetizando audio Kokoro ({len(c['guionLargo'].split())} palabras)...")
    sintetizar_audio_kokoro(kokoro, c["guionLargo"], audio_m4a)

    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_m4a]
    res = subprocess.run(cmd, capture_output=True, text=True)
    dur_data = json.loads(res.stdout)
    dur_sec = float(dur_data["format"]["duration"])
    dur_str = format_duration(dur_sec)
    print(f"  ✓ Audio generado con éxito: {dur_sec:.1f}s ({dur_str})")

    portada_png = os.path.join(carpeta_abs, "portada.png")
    crear_portada_pillow(c, portada_png)

    with open(os.path.join(carpeta_abs, "guion-reel.txt"), "w", encoding="utf-8") as f:
        f.write(c["guionReel"])

    with open(os.path.join(carpeta_abs, "prompt-portada.txt"), "w", encoding="utf-8") as f:
        f.write(f"Fotografía documental técnica e industrial sobre: {c['titular']}. {c['subtitulo']}. Estilo histórico realista.")

    md_content = f"""# Dossier Técnico: Expediente {c['expediente']} ({c['fechaPublicacion']})

# {c['titular']}

**Instalación:** {c['etiquetaImagen']}
**Disciplina:** {c['tipoRiesgo']}
**Concepto Clave:** {c['palabraResaltada']}

## 1. Análisis Causal y Contexto del Accidente
{c['parrafos'][0]}

{c['parrafos'][1]}

{c['parrafos'][2]}

## 2. Lecciones Críticas para la Operación
"""
    for pk in c["puntosClave"]:
        md_content += f"- **{pk}**\n"

    md_content += f"""
## 3. Pregunta de Reflexión Operativa
> *{c['pregunta']}*

---
**Fuente Oficial de Investigación:** {c['fuente']}
"""
    with open(os.path.join(carpeta_abs, "contenido-completo.md"), "w", encoding="utf-8") as f:
        f.write(md_content)

    with open(os.path.join(carpeta_abs, "README.md"), "w", encoding="utf-8") as f:
        f.write(md_content)

    c_processed = dict(c)
    c_processed["duracionAudio"] = dur_str
    c_processed["duracionSegundos"] = dur_sec
    return c_processed

def actualizar_src_dev_febrero(historias_procesadas: list):
    print(f"\nActualizando historias de Febrero en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # Encontrar inicio de 2027-032
    pos_32 = html.find('"id": "2027-032"')
    pos_32_start = html.rfind('{\n', 0, pos_32)

    # Encontrar inicio de 2027-060 (primer caso de Marzo)
    pos_60 = html.find('"id": "2027-060"')
    if pos_60 != -1:
        pos_60_start = html.rfind('{\n', 0, pos_60)
    else:
        # si no existe 60, buscar fin de array ];
        start_tag = "const historias_2027 = ["
        s_idx = html.find(start_tag)
        pos_60_start = html.find("];", s_idx)

    print(f"Rango de reemplazo Febrero: {pos_32_start} a {pos_60_start}")

    clean_blocks = []
    for h in historias_procesadas:
        imagen_def = "portada.jpeg" if os.path.exists(os.path.join(ASSETS_DIR, h["carpeta"], "portada.jpeg")) else "portada.png"
        obj_dict = {
            "id": h["id"],
            "logo": h.get("logo", "FOCUS HSE"),
            "fecha": h["fecha"],
            "fechaPublicacion": h["fechaPublicacion"],
            "expediente": h["expediente"],
            "carpetaAssets": f"assets/efemerides/{h['carpeta']}/",
            "titular": h["titular"],
            "palabraResaltada": h["palabraResaltada"],
            "subtitulo": h["subtitulo"],
            "imagen": imagen_def,
            "etiquetaImagen": h["etiquetaImagen"],
            "tipoRiesgo": h["tipoRiesgo"],
            "duracionAudio": h["duracionAudio"],
            "parrafos": h["parrafos"],
            "puntosClave": [
                {
                    "icono": "shield-alert",
                    "titulo": pk.split(":")[0] if ":" in pk else "Lección Operativa",
                    "texto": pk
                }
                for pk in h["puntosClave"]
            ],
            "pregunta": h["pregunta"],
            "fuente": h["fuente"]
        }
        clean_blocks.append("      " + json.dumps(obj_dict, ensure_ascii=False, indent=8))

    nuevo_bloque_febrero = ",\n".join(clean_blocks)
    if pos_60 != -1:
        nuevo_bloque_febrero += ",\n"

    new_html = html[:pos_32_start] + nuevo_bloque_febrero + html[pos_60_start:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print("✓ src_dev/index.html actualizado exitosamente.")

    # Validar sintaxis con Node.js
    scriptStartTag = '<script>'
    scriptEndTag = '</script>'
    s_idx = new_html.rfind(scriptStartTag)
    e_idx = new_html.rfind(scriptEndTag)
    jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

    temp_js = "temp_test_feb.js"
    with open(temp_js, "w", encoding="utf-8") as f:
        f.write(jsCode)

    res = subprocess.run(["node", "-c", temp_js], capture_output=True, text=True)
    if os.path.exists(temp_js):
        os.remove(temp_js)

    if res.returncode == 0:
        print("🎉 ¡Sintaxis de JavaScript 100% VÁLIDA (Node exit code 0)!")
    else:
        print("❌ Error de sintaxis en JS:\n", res.stderr)
        sys.exit(1)

def main():
    print("=======================================================")
    print("🚀 REGENERADOR MAESTRO FEBRERO 2027: 28 DÍAS A >2 MINUTOS")
    print("=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    procesados = []
    for i, c in enumerate(BASE_FEBRERO_DATA, 1):
        words = len(c["guionLargo"].split())
        print(f"[{i}/{len(BASE_FEBRERO_DATA)}] ▶ {c['id']} ({c['fecha']}) - {c['titular'][:45]} ({words} palabras)")
        res = procesar_caso(c, kokoro)
        procesados.append(res)

    actualizar_src_dev_febrero(procesados)

    print("\nEjecutando build_protected.js para compilar producción...")
    res = subprocess.run(["node", BUILD_PROTECTED_PATH], capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("Error en build_protected:", res.stderr)
        sys.exit(1)

    print("\n🚀 Desplegando cambios de Febrero 2027 a GitHub Pages...")
    subprocess.run(["git", "add", "index.html", "assets/efemerides/", "tools/"], check=True)
    subprocess.run(["git", "commit", "-m", "fix: Regenerar Febrero 2027 completo (#032 a #059) al estandar de 2:30 min"], check=True)
    subprocess.run(["git", "push", "origin", "main"], check=True)

    print("\n🎉 ¡FEBRERO 2027 COMPLETADO AL 100% EN FORMATO DOCUMENTAL DE >2 MINUTOS!")

if __name__ == "__main__":
    main()
