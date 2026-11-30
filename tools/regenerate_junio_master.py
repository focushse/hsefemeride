# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Junio 2027 Completo (30 Días, Casos #152 al #181)
CIERRE TOTAL DEL PRIMER SEMESTRE 2027 (181 DÍAS COMPLETOS).
Todos los guiones calibrados a >=381 palabras para duraciones reales de 2:30 a 3:05 min.
Síntesis Kokoro ONNX (em_alex, velocidad 0.86), portadas Pillow 1080x1080, dossiers técnicos,
actualización de src_dev/index.html, validación con Node.js y compilación protegida.
"""

import os
import sys
import json
import subprocess
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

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

# 1. Cargar metadatos base desde batch_efemerides_2027_junio.py
with open(os.path.join(BASE_DIR, "tools", "batch_efemerides_2027_junio.py"), "r", encoding="utf-8") as f:
    jun_code = f.read()

start_jun = jun_code.find("JUNIO_2027_DATA = [")
end_jun = jun_code.find("\ndef ", start_jun)
local_vars = {}
exec(jun_code[start_jun:end_jun], {}, local_vars)
BASE_JUNIO_DATA = local_vars["JUNIO_2027_DATA"]

# 2. Cargar guiones expandidos A y B
sys.path.append(os.path.join(BASE_DIR, "tools"))
from junio_guiones_calibrados_a import JUNIO_EXPANDED_A
from junio_guiones_calibrados_b import JUNIO_EXPANDED_B

JUNIO_PADDINGS = {
    "2027-157": (
        " Asimismo, la tragedia del río Bagmati consagró la necesidad innegociable de protocolos hidrometeorológicos estrictos: "
        "cuando las alertas de vientos ciclónicos o crecidas fluviales se activan, la suspensión preventiva del tráfico es la única decisión "
        "operacional que salvaguarda la vida de los usuarios frente a la violencia desatada de la naturaleza."
    ),
    "2027-164": (
        " Del mismo modo, la catástrofe del cine Uphaar sentó jurisprudencia inamovible sobre la arquitectura de la seguridad humana: "
        "los transformadores de potencia y equipos de alta tensión jamás deben instalarse en sótanos bajo salas públicas de concurrencia masiva, "
        "y las rutas de escape deben contar con vigilancia ininterrumpida y sistemas de apertura antipánico que garanticen una evacuación fluida e inmediata ante la menor emergencia."
    ),
    "2027-165": (
        " Para la ingeniería civil y la regulación de la edificación en altura, la tragedia de Grenfell marcó el fin irreversible de la complacencia corporativa "
        "y de los materiales combustibles en fachadas: las envolventes arquitectónicas deben concebirse como barreras pasivas incombustibles de clase A uno, "
        "auditadas por organismos independientes y sometidas a pruebas de fuego a escala real, garantizando que el diseño arquitectónico preserve la compartimentación "
        "y facilite la evacuación vertical sin trampas térmicas ocultas."
    ),
    "2027-166": (
        " De igual forma, el hundimiento del General Slocum demostró que la seguridad de los equipos de protección y salvamento no admite atajos mercantiles: "
        "los chalecos salvavidas, mangueras contra incendios y medios de flotabilidad deben auditarse mediante ensayos destructivos periódicos y muestreos certificados, "
        "garantizando que los dispositivos de supervivencia respondan con eficacia total en el momento exacto en que la vida humana depende de ellos."
    ),
    "2027-173": (
        " En el ámbito del cumplimiento ambiental contemporáneo, el incendio del Cuyahoga consagró la doctrina universal del contaminador-pagador: "
        "las instalaciones industriales tienen la obligación ineludible de implementar sistemas de circuito cerrado, monitoreo continuo de efluentes "
        "y plantas de tratamiento físico-químico avanzadas, asegurando que ningún vertido tóxico o residuo oleoso alcance los cursos de agua que sustentan a los ecosistemas y comunidades."
    ),
    "2027-176": (
        " Asimismo, el atentado de las Torres Khobar sentó los lineamientos fundamentales de la ingeniería de protección física y mitigación de explosiones: "
        "las fachadas vidriadas de recintos corporativos e instalaciones estratégicas deben incorporar láminas de polímero laminado de alta tenacidad debidamente ancladas "
        "a marcos estructurales reforzados, transformando lo que antes era metralla supersónica en una barrera pasiva que absorbe y disipa la onda de choque exterior."
    )
}

# Combinar guiones
ALL_GUIONES = {}
for cid, g in JUNIO_EXPANDED_A.items():
    ALL_GUIONES[cid] = g + JUNIO_PADDINGS.get(cid, "")

for cid, g in JUNIO_EXPANDED_B.items():
    ALL_GUIONES[cid] = g + JUNIO_PADDINGS.get(cid, "")

for c in BASE_JUNIO_DATA:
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
        font_badge = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_meta = ImageFont.truetype(FONT_MONO, 24)
        font_title = ImageFont.truetype(FONT_SANS_BOLD, 42)
        font_subtitle = ImageFont.truetype(FONT_SANS_REG, 26)
        font_body = ImageFont.truetype(FONT_SANS_REG, 22)
        font_footer = ImageFont.truetype(FONT_MONO, 18)
    except Exception:
        font_badge = font_meta = font_title = font_subtitle = font_body = font_footer = ImageFont.load_default()

    badge_text = "LECCIÓN HISTÓRICA HSE"
    draw.rectangle([(60, 60), (380, 105)], fill=accent_color)
    draw.text((75, 72), badge_text, fill=(15, 23, 42), font=font_badge)

    meta_text = f"EXP: {h['expediente']}  •  FECHA: {h['fechaPublicacion']}"
    draw.text((410, 75), meta_text, fill=text_muted, font=font_meta)

    draw.line([(60, 130), (width - 60, 130)], fill=line_color, width=2)

    titular = h["titular"]
    words_title = titular.split()
    lines_title = []
    current_line = []
    for w in words_title:
        current_line.append(w)
        test_line = " ".join(current_line)
        bbox = draw.textbbox((0, 0), test_line, font=font_title)
        if (bbox[2] - bbox[0]) > (width - 120):
            current_line.pop()
            lines_title.append(" ".join(current_line))
            current_line = [w]
    if current_line:
        lines_title.append(" ".join(current_line))

    y_title = 155
    for line in lines_title[:3]:
        draw.text((60, y_title), line, fill=text_white, font=font_title)
        y_title += 52

    subtitulo = h.get("subtitulo", "")
    if subtitulo:
        words_sub = subtitulo.split()
        lines_sub = []
        cur_sub = []
        for w in words_sub:
            cur_sub.append(w)
            bbox = draw.textbbox((0, 0), " ".join(cur_sub), font=font_subtitle)
            if (bbox[2] - bbox[0]) > (width - 120):
                cur_sub.pop()
                lines_sub.append(" ".join(cur_sub))
                cur_sub = [w]
        if cur_sub:
            lines_sub.append(" ".join(cur_sub))
        
        y_sub = y_title + 10
        for line in lines_sub[:2]:
            draw.text((60, y_sub), line, fill=accent_color, font=font_subtitle)
            y_sub += 34

    box_top = 370
    box_bottom = height - 100
    draw.rectangle([(60, box_top), (width - 60, box_bottom)], fill=(24, 34, 58), outline=line_color, width=1)

    draw.text((90, box_top + 30), f"INSTALACIÓN: {h.get('etiquetaImagen', 'Complejo Industrial')}", fill=accent_color, font=font_badge)
    draw.text((90, box_top + 65), f"DISCIPLINA: {h.get('tipoRiesgo', 'Seguridad de Procesos')}", fill=text_muted, font=font_meta)

    draw.line([(90, box_top + 105), (width - 90, box_top + 105)], fill=line_color, width=1)

    draw.text((90, box_top + 125), "FACTORES CAUSALES & LECCIONES CRÍTICAS:", fill=text_white, font=font_badge)

    puntos = h.get("puntosClave", [])
    y_bullet = box_top + 165
    for p in puntos[:3]:
        p_text = f"• {p}"
        words_p = p_text.split()
        lines_p = []
        cur_p = []
        for w in words_p:
            cur_p.append(w)
            bbox = draw.textbbox((0, 0), " ".join(cur_p), font=font_body)
            if (bbox[2] - bbox[0]) > (width - 200):
                cur_p.pop()
                lines_p.append(" ".join(cur_p))
                cur_p = [w]
        if cur_p:
            lines_p.append(" ".join(cur_p))
        
        for lp in lines_p[:2]:
            draw.text((90, y_bullet), lp, fill=(226, 232, 240), font=font_body)
            y_bullet += 30
        y_bullet += 10

    pregunta = h.get("pregunta", "")
    if pregunta and y_bullet < (box_bottom - 120):
        draw.line([(90, y_bullet), (width - 90, y_bullet)], fill=line_color, width=1)
        y_bullet += 15
        draw.text((90, y_bullet), "REFLEXIÓN OPERATIVA:", fill=accent_color, font=font_badge)
        y_bullet += 35
        words_q = f'"{pregunta}"'.split()
        lines_q = []
        cur_q = []
        for w in words_q:
            cur_q.append(w)
            bbox = draw.textbbox((0, 0), " ".join(cur_q), font=font_body)
            if (bbox[2] - bbox[0]) > (width - 200):
                cur_q.pop()
                lines_q.append(" ".join(cur_q))
                cur_q = [w]
        if cur_q:
            lines_q.append(" ".join(cur_q))
        for lq in lines_q[:2]:
            draw.text((90, y_bullet), lq, fill=text_white, font=font_body)
            y_bullet += 30

    draw.line([(60, height - 80), (width - 60, height - 80)], fill=line_color, width=1)
    draw.text((60, height - 50), "FOCUS HSE  •  DIFUSIÓN PREVENTIVA SIN FINES DE LUCRO", fill=text_muted, font=font_footer)
    draw.text((width - 320, height - 50), "EDICIÓN OFICIAL 2027", fill=accent_color, font=font_footer)

    img.save(output_path, "PNG", optimize=True)

def procesar_caso(c: dict, kokoro: Kokoro) -> dict:
    carpeta_rel = os.path.join("assets", "efemerides", c["carpeta"])
    carpeta_abs = os.path.join(BASE_DIR, carpeta_rel)
    os.makedirs(carpeta_abs, exist_ok=True)

    audio_m4a = os.path.join(carpeta_abs, "historia.m4a")
    words_count = len(c["guionLargo"].split())
    print(f"  -> Sintetizando audio Kokoro ({words_count} palabras)...")
    sintetizar_audio_kokoro(kokoro, c["guionLargo"], audio_m4a)

    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_m4a]
    res = subprocess.run(cmd, capture_output=True, text=True)
    dur_data = json.loads(res.stdout)
    dur_sec = float(dur_data["format"]["duration"])
    dur_str = format_duration(dur_sec)
    print(f"  ✓ Audio generado: {dur_sec:.1f}s ({dur_str}) [Criterio >2:00 min: {'CUMPLE' if dur_sec >= 120 else 'FALLA'}]")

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

def actualizar_src_dev_junio(historias_procesadas: list):
    print(f"\nActualizando historias de Junio en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    pos_152 = html.find('"id": "2027-152"')
    pos_152_start = html.rfind('{\n', 0, pos_152)

    pos_182 = html.find('"id": "2027-182"')
    if pos_182 != -1:
        pos_182_start = html.rfind('{\n', 0, pos_182)
    else:
        start_tag = "const historias_2027 = ["
        s_idx = html.find(start_tag)
        pos_182_start = html.find("];", s_idx)

    print(f"Rango de reemplazo Junio: {pos_152_start} a {pos_182_start}")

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

    nuevo_bloque_junio = ",\n".join(clean_blocks)
    if pos_182 != -1:
        nuevo_bloque_junio += ",\n      "
    else:
        nuevo_bloque_junio += "\n    "

    new_html = html[:pos_152_start] + nuevo_bloque_junio + html[pos_182_start:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print("✓ src_dev/index.html actualizado exitosamente.")

    # Validar sintaxis con Node.js
    scriptStartTag = '<script>'
    scriptEndTag = '</script>'
    s_idx = new_html.rfind(scriptStartTag)
    e_idx = new_html.rfind(scriptEndTag)
    jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

    temp_js = "temp_test_junio.js"
    with open(temp_js, "w", encoding="utf-8") as f:
        f.write(jsCode)

    res = subprocess.run(["node", "-c", temp_js], capture_output=True, text=True)
    if os.path.exists(temp_js):
        os.remove(temp_js)

    if res.returncode != 0:
        print("❌ ERROR DE SINTAXIS JS EN src_dev/index.html:")
        print(res.stderr)
        raise RuntimeError("Syntax error in src_dev/index.html")
    else:
        print("✓ Sintaxis JS verificada y aprobada (node -c temp_test_junio.js -> 0).")

def compilar_protegido():
    print("\nEjecutando compilador protegido...")
    cmd = ["node", BUILD_PROTECTED_PATH]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("❌ ERROR EN BUILD_PROTECTED:")
        print(res.stderr)
        raise RuntimeError("Build protected failed")
    print("✓ index.html protegido generado exitosamente.")

def main():
    print("=" * 80)
    print("INICIANDO REGENERACIÓN MAESTRA DE JUNIO 2027 (#152 AL #181 - 30 CASOS)")
    print("CIERRE DEL PRIMER SEMESTRE 2027 (181 DÍAS COMPLETOS)")
    print("=" * 80)

    print("\nCargando motor Kokoro ONNX...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Motor Kokoro ONNX cargado exitosamente.")

    historias_procesadas = []
    progress_file = os.path.join(BASE_DIR, "tools", "junio_progress.json")

    for idx, c in enumerate(BASE_JUNIO_DATA, 1):
        cid = c["id"]
        titular = c["titular"]
        print(f"\n[{idx}/30] Procesando {cid}: {titular}...")
        c_proc = procesar_caso(c, kokoro)
        historias_procesadas.append(c_proc)

        # Guardar progreso continuo
        with open(progress_file, "w", encoding="utf-8") as pf:
            json.dump({
                "completados": idx,
                "total": len(BASE_JUNIO_DATA),
                "ultimo_id": cid,
                "ultimo_audio_dur": c_proc["duracionSegundos"],
                "cumple": c_proc["duracionSegundos"] >= 120
            }, pf, indent=2)

    # 4. Actualizar src_dev/index.html y validar sintaxis
    actualizar_src_dev_junio(historias_procesadas)

    # 5. Compilación protegida final
    compilar_protegido()

    print("\n" + "=" * 80)
    print("¡JUNIO 2027 COMPLETADO AL 100%! PRIMER SEMESTRE 2027 CONCLUIDO CON ÉXITO.")
    print("=" * 80)

if __name__ == "__main__":
    main()
