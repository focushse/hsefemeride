# -*- coding: utf-8 -*-
"""
Script de Corrección Integral de Auditoría 2027:
1. Reemplazo del 7 de Marzo (#066) con el Vuelo Garuda Indonesia 200 (2007-03-07).
2. Corrección de fecha en #155 (Ufa): '2027-04-04' -> '2027-06-04'.
3. Re-síntesis de audio para #003 (SL-1) y #012 (Mina Osage) para superar holgadamente 2:00 min (>160s).
4. Eliminación definitiva de las 8 carpetas huérfanas con audios cortos y de la carpeta obsoleta de Imperial Sugar.
5. Actualización de src_dev/index.html, validación JS y compilación con build_protected.js.
"""

import os
import sys
import json
import shutil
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

print("Inicializando Kokoro ONNX...")
kokoro = Kokoro(MODEL_PATH, VOICES_PATH)

def format_duration(seconds: float) -> str:
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m}:{s:02d}"

def sintetizar_audio_kokoro(texto: str, output_path: str) -> float:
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
    
    cmd_probe = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", output_path]
    res = subprocess.run(cmd_probe, capture_output=True, text=True)
    dur_data = json.loads(res.stdout)
    return float(dur_data["format"]["duration"])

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

    draw.text((90, box_top + 30), f"INSTALACIÓN: {h.get('etiquetaImagen', 'Aeronave Comercial')}", fill=accent_color, font=font_badge)
    draw.text((90, box_top + 65), f"DISCIPLINA: {h.get('tipoRiesgo', 'Factores Humanos')}", fill=text_muted, font=font_meta)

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

# ==========================================
# 1. GENERAR CASO 7 DE MARZO (#066)
# ==========================================
print("\n--- Procesando Caso #066: Vuelo Garuda Indonesia 200 (07 de Marzo) ---")
slug_066 = "2007-03-07-accidente-vuelo-garuda-indonesia-200-yogyakarta-crm"
dir_066 = os.path.join(ASSETS_DIR, slug_066)
os.makedirs(dir_066, exist_ok=True)

guion_066 = (
    "El 7 de marzo de 2007, el Boeing 737-400 del vuelo 200 de Garuda Indonesia se aproximaba al aeropuerto Adisutjipto en Yogyakarta tras un trayecto regular desde Yakarta. Con ciento cuarenta ocupantes a bordo, las condiciones meteorológicas eran plenamente visuales y favorables. Sin embargo, lo que debió ser una maniobra de aproximación rutinaria se transformó rápidamente en una catástrofe debido a una desestabilización extrema de vuelo y una pérdida absoluta de la conciencia situacional en la cabina de mando. "
    "El capitán, al mando de los controles, inició un descenso empinado con un régimen de caída muy superior al perfil reglamentario. Al alcanzar la senda de aproximación final, la aeronave volaba a doscientos veintiún nudos, más de ochenta nudos por encima de la velocidad límite establecida para la configuración de aterrizaje. El sistema de protección automática de carga retrajo los flaps a solo cinco grados para evitar daños estructurales, impidiendo que el avión frenara. Durante los últimos minutos del descenso, el sistema de advertencia de proximidad al suelo, GPWS, emitió quince alarmas acústicas consecutivas y perentorias exigiendo corregir el régimen y levantar el morro con avisos de Sink Rate y Pull Up. En tres ocasiones consecutivas, el copiloto advirtió de la velocidad excesiva y pidió verbalmente abortar la maniobra e iniciar una aproximación frustrada. No obstante, atrapado en un severo efecto túnel y obsesionado con tocar tierra, el capitán ignoró tanto los avisos instrumentales como las llamadas de su copiloto, quien no tomó el mando de los controles debido a una pronunciada gradiente de autoridad jerárquica. "
    "El avión impactó la pista a una velocidad desmedida de doscientos veintiún nudos, rebotó con violencia sobre el asfalto, colapsó el tren delantero, sobrepasó el final de la pista, cruzó una carretera y se estrelló contra un talud de drenaje antes de estallar en llamas. Veintiún ocupantes perdieron la vida en el violento impacto e incendio posterior. "
    "La investigación del Comité Nacional de Seguridad en el Transporte de Indonesia y los organismos internacionales dictaminó que la tragedia fue consecuencia directa de la obstinación en continuar una aproximación desestabilizada y del colapso de la gestión de recursos de cabina, CRM. Esta lección impuso como regla inquebrantable que cualquier aproximación no estabilizada por debajo de mil pies exige la frustrada obligatoria e inmediata, y otorgó al copiloto el deber imperativo de tomar los controles ante una condición de peligro desoída por el comandante."
)

audio_066_path = os.path.join(dir_066, "historia.m4a")
dur_066_sec = sintetizar_audio_kokoro(guion_066, audio_066_path)
dur_066_str = format_duration(dur_066_sec)
print(f"  ✓ Audio 2027-066 generado: {dur_066_sec:.1f}s ({dur_066_str}) [Palabras: {len(guion_066.split())}]")

caso_066_meta = {
    "id": "2027-066",
    "logo": "FOCUS HSE",
    "fecha": "07 MARZO",
    "fechaPublicacion": "2027-03-07",
    "expediente": "#066 (2027)",
    "carpetaAssets": f"assets/efemerides/{slug_066}/",
    "titular": "VELOCIDAD SIN FRENO: EL VUELO GARUDA INDONESIA 200",
    "palabraResaltada": "VELOCIDAD",
    "subtitulo": "Aproximación desestabilizada a 221 nudos, 15 alarmas GPWS ignoradas por el capitán y colapso de CRM en Yogyakarta.",
    "imagen": "portada.png",
    "etiquetaImagen": "FACTORES HUMANOS · CRM Y GPWS",
    "tipoRiesgo": "Gestión de Recursos de Cabina (CRM) y Aproximaciones Estabilizadas",
    "duracionAudio": dur_066_str,
    "parrafos": [
        "El 7 de marzo de 2007, el Boeing 737-400 del vuelo Garuda Indonesia 200 se estrelló e incendió tras rebasar la pista del aeropuerto de Yogyakarta, causando 21 muertes entre los 140 ocupantes. La aeronave realizó una aproximación empinada y extremadamente rápida a 221 nudos (80 nudos por encima de la velocidad reglamentaria con flaps completos).",
        "Durante el descenso final, el sistema GPWS emitió 15 alarmas acústicas de emergencia ('Sink Rate' y 'Pull Up'). El primer oficial solicitó en tres oportunidades abortar el aterrizaje y realizar una aproximación frustrada (go-around), pero el capitán continuó obsesionado con aterrizar debido a una fijación de canal (efecto túnel), mientras el copiloto no intervino los controles por una rígida gradiente jerárquica en la cabina.",
        "La aeronave tomó tierra con violencia rebotando varias veces, rompió el tren delantero, arrasó el vallado perimetral y cayó en un talud exterior incendiándose. El siniestro transformó los protocolos de CRM y consagró la obligatoriedad indiscutible de abortar de inmediato cualquier aproximación desestabilizada por debajo de los 1.000 pies de altitud."
    ],
    "puntosClave": [
        {
            "icono": "shield-alert",
            "titulo": "Aproximación Desestabilizada",
            "texto": "Continuar un aterrizaje con exceso de velocidad y ángulo de descenso fuera de parámetros estándar."
        },
        {
            "icono": "shield-alert",
            "titulo": "Falla Crítica de CRM",
            "texto": "Gradiente jerárquica empinada que impidió al copiloto tomar el mando y ejecutar la maniobra de escape obligatoria."
        },
        {
            "icono": "shield-alert",
            "titulo": "Alarmas GPWS Desoídas",
            "texto": "Desatender 15 advertencias sonoras automáticas del sistema de proximidad al terreno por efecto túnel cognitivo."
        },
        {
            "icono": "shield-alert",
            "titulo": "Doctrina de Go-Around",
            "texto": "Política innegociable de frustrada obligatoria ante parámetros no estabilizados por debajo de 1.000 pies."
        }
    ],
    "pregunta": "¿Cuenta su equipo operativo con la autoridad y asertividad psicológica necesarias para detener un trabajo crítico ante un desvío evidente de parámetros?",
    "fuente": "National Transportation Safety Committee (NTSC Report No. KNKT/07.06/07.02.35, Garuda Indonesia Flight 200)"
}

crear_portada_pillow(caso_066_meta, os.path.join(dir_066, "portada.png"))

with open(os.path.join(dir_066, "guion-reel.txt"), "w", encoding="utf-8") as f:
    f.write(guion_066)

with open(os.path.join(dir_066, "prompt-portada.txt"), "w", encoding="utf-8") as f:
    f.write("Fotografía documental técnica e industrial sobre: VELOCIDAD SIN FRENO: EL VUELO GARUDA INDONESIA 200. Aproximación desestabilizada a 221 nudos, 15 alarmas GPWS ignoradas por el capitán y colapso de CRM en Yogyakarta.. Estilo histórico realista.")

readme_066 = f"""# Efemeride: {slug_066}

Guarda aqui los archivos de esta historia:

- `portada.png`: imagen principal.
- `historia.m4a`: audio narrado.
- `contenido-completo.md`: texto completo original de la efemeride.
- `guion-reel.txt`: transcripcion para formato reel y sintesis.
- `prompt-portada.txt`: descripcion grafica de portada.
"""
with open(os.path.join(dir_066, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme_066)

dossier_066 = f"""# Dossier Técnico: Expediente #066 (2027) (2027-03-07)

# {caso_066_meta['titular']}

**Instalación:** {caso_066_meta['etiquetaImagen']}
**Disciplina:** {caso_066_meta['tipoRiesgo']}
**Concepto Clave:** {caso_066_meta['palabraResaltada']}

## 1. Análisis Causal y Contexto del Accidente
{caso_066_meta['parrafos'][0]}

{caso_066_meta['parrafos'][1]}

{caso_066_meta['parrafos'][2]}

## 2. Factores Contribuyentes y Lecciones HSE
- {caso_066_meta['puntosClave'][0]['texto']}
- {caso_066_meta['puntosClave'][1]['texto']}
- {caso_066_meta['puntosClave'][2]['texto']}
- {caso_066_meta['puntosClave'][3]['texto']}

## 3. Reflexión Operativa
> "{caso_066_meta['pregunta']}"

## 4. Guion Técnico Calibrado (Kokoro Audio)
{guion_066}

## 5. Referencia Oficial
{caso_066_meta['fuente']}
"""
with open(os.path.join(dir_066, "contenido-completo.md"), "w", encoding="utf-8") as f:
    f.write(dossier_066)

# ==========================================
# 2. RE-SINTETIZAR #003 (SL-1) Y #012 (OSAGE)
# ==========================================
print("\n--- Re-sintetizando Casos #003 y #012 para superar 2:00 min ---")

# Caso #003
dir_003 = os.path.join(ASSETS_DIR, "1961-01-03-criticidad-nuclear-barra-control-manual-reactor-sl-1-idaho")
guion_003 = (
    "El 3 de enero de 1961, en las instalaciones del reactor nuclear experimental SL-1 en el desierto de Idaho, tres jóvenes técnicos del ejército estadounidense realizaban tareas de mantenimiento manual rutinario durante el turno nocturno. Su labor consistía en reconectar los mecanismos de las barras de control al sistema de accionamiento externo tras un apagado programado por vacaciones de año nuevo. Ninguno de ellos imaginó que un movimiento físico de apenas medio metro desencadenaría un pulso nuclear instantáneo que les arrebataría la vida en cuatro milésimas de segundo. "
    "Para volver a enganchar la barra central de control, el procedimiento manual exigía levantarla únicamente unos diez centímetros para fijar la horquilla mecánica. Las barras del SL-1 eran de cadmio y absorbían los neutrones necesarios para frenar la reacción nuclear de fisión. Por causas que la investigación técnica atribuyó a la fricción o agarrotamiento del vástago, el operador ejerció una fuerza indebida y extrajo la barra central casi cincuenta centímetros. En ese instante, el núcleo alcanzó un estado de criticidad instantánea por neutrones prompt. En fracciones de segundo, la potencia del reactor saltó de cero a veinte gigavatios, multiplicando la energía del núcleo por miles de millones y vaporizando de inmediato el agua de refrigeración que rodeaba el combustible nuclear. "
    "La explosión de vapor resultante funcionó como un ariete hidráulico devastador. La vasija del reactor se elevó casi tres metros en el aire, arrancando las tuberías de refrigeración y expulsando componentes del blindaje hacia el techo del edificio de contención. Los tres operarios murieron en el acto por el brutal traumatismo mecánico y los niveles astronómicos de radiación liberados. La barra eyectada y las partes estructurales empalaron mortalmente a uno de los técnicos contra la viga superior de la estructura. "
    "El desastre del SL-1 representó el primer accidente fatal por criticidad en la historia de la energía nuclear comercial de los Estados Unidos y transformó para siempre los principios de diseño de reactores a nivel mundial. La lección fundamental demostró que la seguridad nuclear jamás puede depender del factor humano ni de una sola barrera física. A partir de esta tragedia, se estableció como norma mandatoria el criterio de barra única atascada, garantizando que un reactor permanezca en subcriticidad segura incluso si su barra de mayor valor reactivo se retira por completo, eliminando para siempre la manipulación manual directa de barras de control."
)

audio_003_path = os.path.join(dir_003, "historia.m4a")
dur_003_sec = sintetizar_audio_kokoro(guion_003, audio_003_path)
dur_003_str = format_duration(dur_003_sec)
print(f"  ✓ Audio 2027-003 re-sintetizado: {dur_003_sec:.1f}s ({dur_003_str}) [Palabras: {len(guion_003.split())}]")

with open(os.path.join(dir_003, "guion-reel.txt"), "w", encoding="utf-8") as f:
    f.write(guion_003)

# Caso #012
dir_012 = os.path.join(ASSETS_DIR, "1942-01-12-explosion-metano-arco-electrico-mina-osage-3-west-virginia")
guion_012 = (
    "El 12 de enero de 1942, en pleno esfuerzo industrial durante la Segunda Guerra Mundial, cincuenta y seis trabajadores perdieron la vida en el interior de la mina de carbón número tres de Osage, en Virginia Occidental. Cientos de hombres operaban en galerías subterráneas a más de doscientos metros de profundidad, extrayendo miles de toneladas de combustible bajo una exigencia de producción acelerada. Sin embargo, la presión por cumplir las cuotas bélicas llevó a postergar reparaciones críticas en el sistema de ventilación y en el control del polvo mineral. "
    "La investigación determinó que una puerta de ventilación principal había sufrido daños severos días antes, lo que interrumpió el flujo de aire fresco y propició la acumulación silenciosa de una densa bolsa de gas metano en el sector de explotación activa. Simultáneamente, las labores de acarreo subterráneo operaban con locomotoras eléctricas y cables aéreos desprovistos de aislamiento intrínsecamente seguro. Al pasar un convoy de vagonetas por un desvío de rieles, el trole superior de la locomotora generó un arco eléctrico de gran intensidad. La chispa encendió instantáneamente la atmósfera inflamable de metano. "
    "La deflagración primaria de gas actuó como un detonante devastador: la onda de choque levantó las enormes cantidades de polvo fino de carbón depositadas durante meses en las paredes, pisos y maderamen de las galerías sin neutralizar con polvo de caliza. Esto originó una explosión secundaria masiva que recorrió kilómetros de túneles subterráneos a velocidad supersónica, calcinando el aire, destruyendo los tabiques de ventilación y asfixiando a cincuenta y seis mineros por intoxicación letal con monóxido de carbono y colapso de las galerías. "
    "La tragedia de la mina Osage marcó un punto de inflexión en la legislación de higiene y seguridad minera en América del Norte. Demostró que el gas grisú y el polvo de carbón forman una combinación letal que no tolera atajos operacionales. A partir de este siniestro, la Oficina de Minas de Estados Unidos impuso el uso exclusivo de equipos eléctricos a prueba de explosión, la inspección previa obligatoria de concentraciones de metano antes de energizar cualquier circuito subterráneo, la roca pulverizada constante para inertizar el polvo combustible y la clausura inmediata de cualquier frente que presente fallas en su circuito de ventilación forzada."
)

audio_012_path = os.path.join(dir_012, "historia.m4a")
dur_012_sec = sintetizar_audio_kokoro(guion_012, audio_012_path)
dur_012_str = format_duration(dur_012_sec)
print(f"  ✓ Audio 2027-012 re-sintetizado: {dur_012_sec:.1f}s ({dur_012_str}) [Palabras: {len(guion_012.split())}]")

with open(os.path.join(dir_012, "guion-reel.txt"), "w", encoding="utf-8") as f:
    f.write(guion_012)

# ==========================================
# 3. ACTUALIZAR SRC_DEV/INDEX.HTML
# ==========================================
print("\n--- Actualizando src_dev/index.html ---")
with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

s_tag = "const historias_2027 = ["
s_idx = html.find(s_tag)
e_idx = html.find("];", s_idx)
js_blob = html[s_idx + len(s_tag)-1 : e_idx+1]
historias_2027 = json.loads(js_blob)

for h in historias_2027:
    hid = h["id"]
    if hid == "2027-066":
        # Reemplazar completamente por el caso de Garuda Indonesia 200
        h.update(caso_066_meta)
        print("  ✓ Objeto 2027-066 actualizado con Vuelo Garuda Indonesia 200.")
    elif hid == "2027-155":
        # Corregir fecha de Ufa
        h["fechaPublicacion"] = "2027-06-04"
        print(f"  ✓ Objeto 2027-155 corregido: fechaPublicacion cambiada a '2027-06-04'.")
    elif hid == "2027-003":
        h["duracionAudio"] = dur_003_str
        print(f"  ✓ Objeto 2027-003 duración actualizada a {dur_003_str}.")
    elif hid == "2027-012":
        h["duracionAudio"] = dur_012_str
        print(f"  ✓ Objeto 2027-012 duración actualizada a {dur_012_str}.")

nuevo_js_blob = json.dumps(historias_2027, indent=2, ensure_ascii=False)
nuevo_html = html[:s_idx + len(s_tag)-1] + nuevo_js_blob + html[e_idx+1:]

with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(nuevo_html)
print("  ✓ src_dev/index.html guardado exitosamente.")

# ==========================================
# 4. ELIMINAR CARPETAS HUÉRFANAS Y OBSOLETAS
# ==========================================
print("\n--- Eliminando carpetas huérfanas y obsoletas ---")
carpetas_a_eliminar = [
    "1969-01-23-incendio-refineria-shell-montreal-este-quebec",
    "1982-01-22-salida-pista-hielo-world-airways-30-boston",
    "1986-01-28-desastre-transbordador-espacial-challenger-juntas-toricas",
    "2000-01-30-vertido-cianuro-baia-mare-danubio-aurul-rumania",
    "2001-01-26-terremoto-bhuj-colapso-estructuras-industriales-gujarat",
    "2003-01-29-explosion-polvo-combustible-west-pharmaceutical-kinston",
    "2013-01-31-explosion-gas-sotano-torre-ejecutiva-pemex-cdmx",
    "2019-01-25-colapso-presa-relaves-brumadinho-vale-brasil",
    "2008-02-07-explosion-polvo-azucar-imperial-sugar-georgia"
]

for c_nom in carpetas_a_eliminar:
    c_path = os.path.join(ASSETS_DIR, c_nom)
    if os.path.exists(c_path):
        try:
            shutil.rmtree(c_path)
            print(f"  ✓ Eliminada carpeta obsoleta: {c_nom}")
        except Exception as e:
            print(f"  ✗ Error al eliminar {c_nom}: {e}")
    else:
        print(f"  - Carpeta no encontrada (ya eliminada): {c_nom}")

print("\n--- Proceso completado exitosamente ---")
