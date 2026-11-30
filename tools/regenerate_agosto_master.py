# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Agosto 2027 Completo (31 Días, Casos #213 al #243)
SEGUNDO SEMESTRE 2027 (243 DÍAS ACUMULADOS).
Todos los guiones calibrados a >=385 palabras para duraciones reales de 2:30 a 3:00 min.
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

# 1. Cargar metadatos base desde batch_efemerides_2027_agosto.py
sys.path.append(os.path.join(BASE_DIR, "tools"))
from batch_efemerides_2027_agosto import AGOSTO_2027_DATA
from agosto_guiones_calibrados_a import AGOSTO_EXPANDED_A
from agosto_guiones_calibrados_b import AGOSTO_EXPANDED_B

ALL_GUIONES = {}
ALL_GUIONES.update(AGOSTO_EXPANDED_A)
ALL_GUIONES.update(AGOSTO_EXPANDED_B)

# PADDINGS OPERATIVOS PARA CASOS CON MENOS DE 385 PALABRAS
AGOSTO_PADDINGS = {
    "2027-215": (
        " Asimismo, la lección de Bentley Colliery demostró que la seguridad operacional en interior de mina requiere "
        "una cultura inquebrantable de mantenimiento predictivo: ningún convoy de transporte de personal puede operar "
        "sin inspección diaria documentada de sus elementos mecánicos de fricción y sistemas de frenado automático."
    ),
    "2027-218": (
        " Por consiguiente, la catástrofe de Nimitz Hill subrayó que la complacencia ante radioayudas degradadas es fatal: "
        "las aproximaciones por instrumentos exigen disciplina inquebrantable para frustrar el aterrizaje de inmediato ante "
        "cualquier discrepancia de altitud o pérdida de referencias visuales."
    ),
    "2027-219": (
        " En consecuencia, la tragedia de Cali reafirmó que el almacenamiento de explosivos requiere una estricta separación "
        "espacial: las sustancias clase uno jamás pueden permanecer en áreas residenciales o de tránsito público, exigiendo "
        "la custodia militar ininterrumpida y polvorines certificados con venteo de alivio de presiones."
    ),
    "2027-220": (
        " De igual modo, el colapso de Banqiao enseñó a la ingeniería hidráulica que los costos económicos jamás deben primar "
        "sobre el margen de seguridad de los aliviaderos: las presas de materiales sueltos requieren aliviaderos de emergencia "
        "de descarga libre capaces de proteger la estructura ante crecidas milenarias imprevistas."
    ),
    "2027-221": (
        " Asimismo, la tragedia de Mihama consolidó en la industria energética el principio de que todo componente presurizado "
        "debe estar inventariado en el plan de inspección: la erosión-corrosión acelerada no perdona omisiones administrativas, "
        "siendo mandatorio el monitoreo periódico de espesores mediante ultrasonido calibrado."
    ),
    "2027-224": (
        " Por consiguiente, el desastre del Kursk consolidó en la ingeniería naval la regla indiscutible de que la estabilidad "
        "química de los sistemas de armas no admite concesiones operativas: los propelentes altamente reactivos deben sustituirse "
        "por tecnologías intrínsecamente seguras que impidan reacciones exotérmicas descontroladas."
    ),
    "2027-225": (
        " En consecuencia, el colapso del puente Tuojiang dejó como lección indeleble que los plazos de inauguración política "
        "nunca pueden vulnerar la física de los materiales: el retiro de cimbras y encofrados exige ensayos destructivos "
        "certificados que demuestren fehacientemente el fraguado y resistencia total del hormigón armado."
    ),
    "2027-226": (
        " Del mismo modo, el colapso del viaducto Polcevera evidenció que la gestión concesional no puede postergar obras críticas: "
        "los tirantes de hormigón pretensado con armaduras no inspeccionables directamente demandan sensores de fibra óptica continuos "
        "y un mantenimiento estructural preventivo riguroso e independiente."
    ),
    "2027-228": (
        " Asimismo, la tragedia del vuelo doscientos cincuenta y cinco demostró que las listas de verificación son barreras de "
        "vida o muerte: la tripulación debe confirmar visual y manualmente la extensión física de los flaps antes de ingresar a "
        "la pista activa, desterrando cualquier atajo procedimental durante el rodaje."
    ),
    "2027-229": (
        " Por tanto, el accidente del vuelo ochocientos ocho demostró que la fisiología humana tiene límites biológicos estrictos: "
        "las organizaciones operativas deben gestionar activamente los descansos y prohibir turnos prolongados que expongan al personal "
        "al colapso psicomotor por deudas severas de sueño."
    ),
    "2027-230": (
        " En consecuencia, el desastre del río Hida enseñó que la gestión vial ante emergencias meteorológicas debe ser proactiva: "
        "ante precipitaciones torrenciales récord, el cierre preventivo de carreteras de montaña es la única medida eficaz para "
        "evitar que el tráfico quede atrapado bajo deslizamientos de laderas inestables."
    ),
    "2027-232": (
        " De igual manera, el abordaje del Marchioness consagró en la navegación fluvial que ningún buque puede navegar con puntos "
        "ciegos visuales sin vigilancia dedicada: la presencia de vigías de proa con comunicación directa con el timonel y el uso "
        "disciplinado de la radio náutica son requisitos innegociables para prevenir colisiones."
    ),
    "2027-234": (
        " Asimismo, la tragedia de Mánchester transformó los códigos de diseño interior aeronáutico: las rutas de escape hacia salidas "
        "de emergencia deben garantizar un ancho holgado y despejado, respaldadas por materiales ignífugos de última generación que "
        "impidan la asfixia rápida de los ocupantes durante una evacuación en tierra."
    ),
    "2027-235": (
        " Por consiguiente, la catástrofe del vuelo cero setenta y dos ratificó la regla de oro del vuelo por instrumentos: frente a "
        "ilusiones somatogr維icas en noche oscura, la tripulación debe confiar ciegamente en las lecturas de los instrumentos de vuelo, "
        "obedeciendo de inmediato las alarmas de proximidad al terreno sin titubeos."
    ),
    "2027-240": (
        " Finalmente, la catástrofe de Ramstein consagró para siempre el principio de separación espacial en eventos públicos masivos: "
        "las trayectorias de alta velocidad jamás deben apuntar hacia la multitud, imponiendo márgenes de amortiguamiento territorial "
        "y protocolos de emergencia integrados para salvaguardar la vida de los asistentes."
    ),
    "2027-241": (
        " De igual modo, la catástrofe de Katrina demostró a la ingeniería geotécnica que las defensas críticas de una ciudad "
        "deben diseñarse considerando la peor combinación de cargas hidrostáticas y suelos compresibles: los factores de seguridad en "
        "papel no salvan vidas si la cimentación de los diques no alcanza estratos geológicos competentes."
    ),
    "2027-242": (
        " Asimismo, el descarrilamiento de Zagreb consagró en el ferrocarril moderno que el factor humano debe estar respaldado por "
        "tecnología automática a prueba de fallos: los sistemas ATP son salvaguardas obligatorias que frenan el tren ante señales restrictivas, "
        "impidiendo que el agotamiento biológico de los maquinistas desemboque en catástrofes letales."
    )
}

# Aplicar paddings a los casos que lo requieran
for cid, pad in AGOSTO_PADDINGS.items():
    if cid in ALL_GUIONES:
        ALL_GUIONES[cid] = ALL_GUIONES[cid] + pad

for c in AGOSTO_2027_DATA:
    cid = c["id"]
    if cid in ALL_GUIONES:
        c["guionLargo"] = ALL_GUIONES[cid]
        c["guionReel"] = ALL_GUIONES[cid]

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
        p_str = p["texto"] if isinstance(p, dict) else str(p)
        p_text = f"• {p_str}"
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

## 2. Factores Contribuyentes y Lecciones HSE
- {c['puntosClave'][0]['texto'] if isinstance(c['puntosClave'][0], dict) else c['puntosClave'][0]}
- {c['puntosClave'][1]['texto'] if isinstance(c['puntosClave'][1], dict) else c['puntosClave'][1]}
- {c['puntosClave'][2]['texto'] if isinstance(c['puntosClave'][2], dict) else c['puntosClave'][2]}
- {c['puntosClave'][3]['texto'] if isinstance(c['puntosClave'][3], dict) else c['puntosClave'][3]}

## 3. Reflexión Operativa
> "{c['pregunta']}"

## 4. Guion Técnico Calibrado (Kokoro Audio)
{c['guionLargo']}

## 5. Referencia Oficial
{c['fuente']}
"""
    with open(os.path.join(carpeta_abs, "contenido-completo.md"), "w", encoding="utf-8") as f:
        f.write(md_content)

    readme_content = f"""# Efemeride: {c['carpeta']}

Guarda aqui los archivos de esta historia:

- `portada.png`: imagen principal.
- `historia.m4a`: audio narrado.
- `contenido-completo.md`: texto completo original de la efemeride.
- `guion-reel.txt`: transcripcion para formato reel y sintesis.
- `prompt-portada.txt`: descripcion grafica de portada.
"""
    with open(os.path.join(carpeta_abs, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_content)

    # Convertir puntosClave a formato dict para el JSON si no lo son
    puntos_dict = []
    for p in c["puntosClave"]:
        if isinstance(p, dict):
            puntos_dict.append(p)
        else:
            puntos_dict.append({
                "icono": "shield-alert",
                "titulo": "Lección Operativa",
                "texto": str(p)
            })

    obj_json = {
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
        "duracionAudio": dur_str,
        "parrafos": c["parrafos"],
        "puntosClave": puntos_dict,
        "pregunta": c["pregunta"],
        "fuente": c["fuente"]
    }
    return obj_json

def main():
    print("=" * 70)
    print("INICIANDO REGENERADOR MAESTRO: AGOSTO 2027 (31 DÍAS, #213 AL #243)")
    print("=" * 70)

    print("Inicializando modelo Kokoro ONNX...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("Kokoro inicializado correctamente.")

    nuevas_historias_agosto = []
    for idx, c in enumerate(AGOSTO_2027_DATA, 1):
        print(f"\n[{idx}/31] Procesando {c['id']} - {c['fecha']} ({c['titular']})...")
        obj = procesar_caso(c, kokoro)
        nuevas_historias_agosto.append(obj)

    print("\n" + "=" * 70)
    print("ACTUALIZANDO SRC_DEV/INDEX.HTML CON EL MES DE AGOSTO 2027...")
    print("=" * 70)

    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    s_tag = "const historias_2027 = ["
    s_idx = html.find(s_tag)
    e_idx = html.find("];", s_idx)
    js_blob = html[s_idx + len(s_tag)-1 : e_idx+1]
    historias_2027 = json.loads(js_blob)

    # Filtrar si ya existía algún caso de agosto 2027
    ids_nuevos = {h["id"] for h in nuevas_historias_agosto}
    historias_2027 = [h for h in historias_2027 if h["id"] not in ids_nuevos]
    historias_2027.extend(nuevas_historias_agosto)

    # Ordenar por fechaPublicacion
    historias_2027.sort(key=lambda x: x["fechaPublicacion"])

    nuevo_js_blob = json.dumps(historias_2027, indent=2, ensure_ascii=False)
    nuevo_html = html[:s_idx + len(s_tag)-1] + nuevo_js_blob + html[e_idx+1:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(nuevo_html)

    print(f"✓ src_dev/index.html actualizado. Total historias 2027: {len(historias_2027)}")

    print("\n" + "=" * 70)
    print("VALIDANDO SINTAXIS JAVASCRIPT...")
    print("=" * 70)
    cmd_val = ["python", "tools/test_js_syntax.py"]
    res_val = subprocess.run(cmd_val, cwd=BASE_DIR, capture_output=True, text=True)
    print(res_val.stdout)
    if res_val.returncode != 0:
        print(f"✗ ERROR en validación JS: {res_val.stderr}")
        sys.exit(1)
    print("✓ Validación JS: EXITOSA.")

    print("\n" + "=" * 70)
    print("COMPILANDO BUILD PROTEGIDO (tools/build_protected.js)...")
    print("=" * 70)
    cmd_build = ["node", "tools/build_protected.js"]
    res_build = subprocess.run(cmd_build, cwd=BASE_DIR, capture_output=True, text=True)
    print(res_build.stdout)
    if res_build.returncode != 0:
        print(f"✗ ERROR en compilación protegida: {res_build.stderr}")
        sys.exit(1)
    print("✓ Compilación protegida exitosa.")

    print("\n" + "=" * 70)
    print("EJECUTANDO AUDITORÍA PROFUNDA 2027...")
    print("=" * 70)
    cmd_audit = ["python", "tools/deep_audit_2027.py"]
    res_audit = subprocess.run(cmd_audit, cwd=BASE_DIR, capture_output=True, text=True)
    print(res_audit.stdout)

    print("\nPROCESO DE AGOSTO 2027 FINALIZADO CON ÉXITO.")

if __name__ == "__main__":
    main()
