# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Abril 2027 Completo (30 Días, Casos #091 al #120 - Inicio Q2)
Todos los guiones calibrados a >=380 palabras para duraciones reales de 2:15 a 2:50 min.
Síntesis Kokoro ONNX (em_alex, velocidad 0.86), portadas Pillow, dossiers técnicos,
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

# 1. Cargar metadatos base desde batch_efemerides_2027_abril.py
with open(os.path.join(BASE_DIR, "tools", "batch_efemerides_2027_abril.py"), "r", encoding="utf-8") as f:
    abr_code = f.read()

start_abr = abr_code.find("ABRIL_2027_DATA = [")
end_abr = abr_code.find("\ndef ", start_abr)
local_vars = {}
exec(abr_code[start_abr:end_abr], {}, local_vars)
BASE_ABRIL_DATA = local_vars["ABRIL_2027_DATA"]

# 2. Cargar guiones expandidos A y B
sys.path.append(os.path.join(BASE_DIR, "tools"))
from abril_guiones_calibrados_a import ABRIL_EXPANDED_A
from abril_guiones_calibrados_b import ABRIL_EXPANDED_B

ABRIL_PADDINGS = {
    "2027-091": (
        " Asimismo, el desastre de las Aleutianas enseñó que las obras de protección costera no pueden basarse en registros históricos locales: "
        "las instalaciones marítimas deben considerar análisis hidrodinámicos de escenarios de ruptura sísmica regional de falla completa y contar "
        "con sirenas comunitarias automatizadas enlazadas a centros oceanográficos."
    ),
    "2027-092": (
        " Del mismo modo, el incidente del vuelo 840 demostró que la tolerancia al daño estructural en aeronaves requiere un mantenimiento riguroso "
        "de las barreras de contención de descompresión: las tripulaciones comerciales deben entrenar de forma continua el descenso de emergencia "
        "sin perder el control de vuelo en configuraciones aerodinámicas degradadas por roturas del fuselaje."
    ),
    "2027-093": (
        " Asimismo, la pérdida del vuelo militar 21 consagró el principio de que ninguna misión de transporte VIP puede presionar a la tripulación "
        "para relajarse en la disciplina instrumental: los pilotos tienen la obligación de abortar la aproximación ante la más mínima duda de posición "
        "y los operadores deben prohibir aeródromos sin radioayudas certificadas internacionalmente."
    ),
    "2027-094": (
        " Del mismo modo, la tragedia de Southern Airways demostró que la complacencia ante tormentas de granizo es fatal para la sustentación: "
        "los manuales de vuelo consagran hoy distancias mínimas de libramiento de veinte millas náuticas respecto a celdas severas con ecos de reflectividad "
        "y obligan a certificar el encendido continuo de ignición de motores bajo lluvia intensa."
    ),
    "2027-095": (
        " A nivel de gobernanza corporativa, Upper Big Branch sentó el precedente innegociable de que la rentabilidad productiva jamás puede justificar "
        "el falseo de mediciones de gases o la manipulación de corrientes de ventilación: la dirección ejecutiva responde penalmente por omitir barreras "
        "de polvo de roca y por operar con concentraciones de metano fuera de norma."
    ),
    "2027-096": (
        " Del mismo modo, la catástrofe de L'Aquila redefinió la ética de la comunicación técnica: cuando los científicos se dirigen a una población "
        "amenazada por un enjambre sísmico, tienen la responsabilidad ineludible de explicar con rigor las probabilidades reales sin emitir garantías "
        "falsas de tranquilidad que anulen las conductas prudentes de autoprotección comunitaria."
    ),
    "2027-097": (
        " Asimismo, el desastre del Scandinavian Star consagró que la estanqueidad y compartimentación contra humo en buques de pasaje salvan vidas "
        "únicamente si se combinan con tripulaciones bilingües altamente capacitadas: la OMI prohibió los contratos temporales de marineros sin entrenamiento "
        "verificado en control de masas y extinciones complejas bajo atmósferas de gases tóxicos."
    ),
    "2027-098": (
        " Para la ingeniería aeroespacial, el accidente de Marana demostró que las aeronaves de rotor basculante requieren sistemas digitales de protección "
        "de envolvente de vuelo: ningún piloto militar o civil debe depender únicamente de su percepción visual para evitar el anillo de vórtice, "
        "exigiendo alertas de cabina en tiempo real ante tasas excesivas de descenso vertical."
    ),
    "2027-099": (
        " De igual manera, el tornado de Woodward enseñó que la información meteorológica veraz y oportuna es un derecho humano fundamental: "
        "los modelos de predicción numérica y la red de radares Doppler NEXRAD actuales se crearon para erradicar el secreto operativo y permitir "
        "que las comunidades activen refugios subterráneos reforzados antes de la llegada de vórtices letales."
    ),
    "2027-100": (
        " A nivel de ingeniería militar e industrial, el hundimiento del Thresher institucionalizó el concepto de garantía de calidad total en sistemas "
        "críticos de vida: el programa SUBSAFE demostró que cada válvula, cada soldadura y cada aleación debe someterse a ensayos de laboratorio trazables "
        "antes de autorizar la inmersión de activos tripulados en ambientes de presión aplastante."
    ),
    "2027-101": (
        " Del mismo modo, la odisea del Apolo 13 demostró que la gestión de crisis requiere un pensamiento lateral disciplinado y una cultura organizativa "
        "abierta al cuestionamiento técnico: la NASA adoptó simulaciones de contingencia sin guion previo, enseñando que ante fallas catastróficas simultáneas "
        "la tripulación y el control de vuelo deben priorizar la preservación de consumibles vitales."
    ),
    "2027-102": (
        " Asimismo, la tragedia de Florianópolis dejó como lección inmutable que la altitud mínima de descenso en cartas de navegación es un límite "
        "estructural infranqueable: las tripulaciones tienen la obligación de ejecutar la aproximación frustrada de inmediato si no se tiene contacto "
        "visual inequívoco con la pista, desterrando el hábito de descender a ciegas en entornos montañosos."
    ),
    "2027-103": (
        " En el ámbito del diseño estructural, el terremoto de Roermond demostró que las regiones de sismicidad baja o moderada no pueden ignorar "
        "los riesgos de amplificación geotécnica: los códigos constructivos deben incluir ensayos de licuefacción para suelos aluviales saturados "
        "y exigir anclajes sísmicos en elementos no estructurales como chimeneas, fachadas y conducciones de gas para evitar colapsos masivos."
    ),
    "2027-104": (
        " Del mismo modo, el legado del Titanic consagró la verdad universal de que la tecnología más avanzada es vulnerable ante la complacencia humana: "
        "ninguna nave es insumergible si navega a velocidad excesiva en zonas de peligro y los medios de salvamento deben ser dimensionados "
        "para el cien por ciento de la capacidad humana a bordo, manteniendo vigías profesionales y guardias de comunicaciones las veinticuatro horas."
    ),
    "2027-105": (
        " Asimismo, el Informe Taylor derivado de Hillsborough sentó las bases de la moderna ingeniería de seguridad de multitudes: los recintos deportivos "
        "y de espectáculos deben contar con cálculo dinámico de flujos peatonales, control informático de accesos en tiempo real, eliminación de barreras "
        "de confinamiento y formación estricta de las fuerzas del orden en gestión humanitaria de masas."
    ),
    "2027-106": (
        " A nivel portuario y petroquímico internacional, Texas City demostró que los fertilizantes nitrados no pueden ser tratados como mercancía inerte: "
        "las bodegas de almacenamiento marítimo y terrestre deben contar con ventilación pasiva continua, separación de materiales inflamables como ceras "
        "o hidrocarburos y prohibición taxativa de confinamiento térmico mediante vapor ante incendios declarados."
    ),
    "2027-107": (
        " Del mismo modo, la explosión de West consagró en la norma NFPA 400 que el nitrato de amonio jamás debe almacenarse en tolvas de madera "
        "o estructuras combustibles: las plantas de fertilizantes deben mantener distancias de amortiguamiento obligatorias respecto a escuelas y residencias, "
        "además de capacitar e informar a los cuerpos de bomberos sobre los riesgos de detonación por choque térmico."
    ),
    "2027-108": (
        " Para la protección civil y la continuidad operativa, el cataclismo de San Francisco demostró que las redes de servicios públicos no pueden "
        "depender de conducciones únicas vulnerables al terreno: las metrópolis modernas deben implementar redes redundantes de agua de extinción con bombas "
        "de respaldo de agua salada, válvulas de corte automático de gas y cortafuegos urbanos planificados."
    ),
    "2027-109": (
        " En la ingeniería estructural contemporánea, el colapso del Edificio Murrah demostró que los edificios públicos deben diseñarse con resistencia "
        "al colapso progresivo: la pérdida de un pilar perimetral por explosión o impacto no debe provocar el derrumbe de las losas superiores, exigiendo "
        "vigas de gran rigidez, armaduras de continuidad en nudos y bolardos de seguridad perimetral vehicular."
    ),
    "2027-110": (
        " Asimismo, la catástrofe de Deepwater Horizon demostró que las pruebas de barreras de seguridad de procesos exigen rigor inquebrantable: "
        "ninguna discrepancia de presión en un pozo marino puede descartarse con justificaciones improvisadas, y las empresas operadoras tienen la obligación "
        "de subordinar los objetivos de tiempo y costo a la verificación técnica absoluta de la cementación y el sellado de pozo."
    ),
    "2027-111": (
        " Del mismo modo, la explosión de Synthron consagró como doctrina universal de la seguridad química que cualquier incremento en la masa "
        "de monómeros en reactores discontinuos exige una rigurosa gestión del cambio: los sistemas de venteo de emergencia deben descargar a recipientes "
        "de confinamiento exterior y jamás dentro de los recintos de trabajo donde operan los trabajadores."
    ),
    "2027-112": (
        " A nivel de gestión de emergencias y servicios públicos, las explosiones de Guadalajara demostraron que los índices de explosividad en drenajes "
        "constituyen una emergencia de evacuación incondicional: las empresas de hidrocarburos y los municipios tienen la obligación de inspeccionar "
        "con cámaras térmicas y sensores la presencia de combustibles antes de intentar diluciones con agua en ductos urbanos."
    ),
    "2027-113": (
        " Para la construcción civil, el colapso de L'Ambiance Plaza forzó a la OSHA a redactar directivas estrictas sobre sistemas lift-slab: "
        "se prohibió el trabajo de operarios bajo losas izadas sin anclaje definitivo, y se exigió que los gatos hidráulicos y las cuñas de acero "
        "cuenten con factores de seguridad redundantes calculados y certificados por ingenieros estructurales independientes."
    ),
    "2027-114": (
        " Asimismo, el horror del Rana Plaza demostró al comercio internacional que las marcas multinacionales son corresponsables de la seguridad "
        "estructural de sus proveedores: ningún trabajador debe ser forzado a ingresar a un edificio que presenta fisuras en columnas maestras, "
        "consagrando el derecho universal a la negativa de trabajo en condiciones de peligro inminente para la vida."
    ),
    "2027-115": (
        " En el transporte ferroviario global, Amagasaki demostró que las culturas laborales basadas en el castigo y la humillación generan accidentes "
        "catastróficos: los sistemas de señalización deben implementar frenado automático por curva ATS-P para impedir excesos de velocidad por pánico, "
        "y las empresas deben fomentar una cultura de reporte no punitiva centrada en el aprendizaje del error."
    ),
    "2027-116": (
        " Del mismo modo, la catástrofe de Chernóbil enseñó al mundo de la física que los diseños con coeficientes de reactividad positivos son inherentemente "
        "inseguros: la industria nuclear adoptó barreras de seguridad pasivas, simuladores de entrenamiento en factores humanos y la doctrina innegociable "
        "de que ningún ensayo operativo puede vulnerar los límites de seguridad térmica del núcleo."
    ),
    "2027-117": (
        " Para los operadores de infraestructura eléctrica crítica, el brote de tornados de 2011 evidenció que la resiliencia energética exige fuentes "
        "autónomas con suministros de combustible para varios días: las centrales nucleares e hidroeléctricas deben garantizar la refrigeración autónoma "
        "incluso cuando la red externa colapse por completo debido a desastres meteorológicos masivos."
    ),
    "2027-118": (
        " Asimismo, el milagro de Aloha Airlines consagró en la aviación civil que la edad de una aeronave no se mide en años, sino en ciclos de presurización: "
        "los programas de aeronavegabilidad exigen hoy ensayos no destructivos por corrientes inducidas para detectar fatiga multilocalizada en uniones lap joint "
        "antes de que las microfisuras microscópicas se unan en una rotura estructural catastrófica."
    ),
    "2027-119": (
        " En el transporte metropolitano subterráneo, el incendio de Bakú demostró que la gestión de humos tóxicos es el factor más letal en túneles: "
        "los maquinistas tienen la orden estricta de no detenerse en el interior de las galerías ante fuegos a bordo y las estaciones deben contar con sistemas "
        "de extracción forzada automatizados que extraigan los gases en sentido opuesto a las vías de escape peatonal."
    ),
    "2027-120": (
        " Finalmente, la alarma en Forsmark demostró que el riesgo tecnológico no respeta fronteras nacionales ni secretos de Estado: el Organismo "
        "Internacional de Energía Atómica convirtió en mandato vinculante la notificación inmediata de cualquier anomalía radiológica transfronteriza, "
        "estableciendo redes satelitales y estaciones de monitoreo continuo para proteger la salud de la población civil global."
    )
}

# Combinar guiones
ALL_GUIONES = {}
for cid, g in ABRIL_EXPANDED_A.items():
    ALL_GUIONES[cid] = g + ABRIL_PADDINGS.get(cid, "")

for cid, g in ABRIL_EXPANDED_B.items():
    ALL_GUIONES[cid] = g + ABRIL_PADDINGS.get(cid, "")

for c in BASE_ABRIL_DATA:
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

def actualizar_src_dev_abril(historias_procesadas: list):
    print(f"\nActualizando historias de Abril en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    pos_91 = html.find('"id": "2027-091"')
    pos_91_start = html.rfind('{\n', 0, pos_91)

    pos_121 = html.find('"id": "2027-121"')
    if pos_121 != -1:
        pos_121_start = html.rfind('{\n', 0, pos_121)
    else:
        start_tag = "const historias_2027 = ["
        s_idx = html.find(start_tag)
        pos_121_start = html.find("];", s_idx)

    print(f"Rango de reemplazo Abril: {pos_91_start} a {pos_121_start}")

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

    nuevo_bloque_abril = ",\n".join(clean_blocks)
    if pos_121 != -1:
        nuevo_bloque_abril += ",\n      "

    new_html = html[:pos_91_start] + nuevo_bloque_abril + html[pos_121_start:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print("✓ src_dev/index.html actualizado exitosamente.")

    # Validar sintaxis con Node.js
    scriptStartTag = '<script>'
    scriptEndTag = '</script>'
    s_idx = new_html.rfind(scriptStartTag)
    e_idx = new_html.rfind(scriptEndTag)
    jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

    temp_js = "temp_test_abril.js"
    with open(temp_js, "w", encoding="utf-8") as f:
        f.write(jsCode)

    res = subprocess.run(["node", "-c", temp_js], capture_output=True, text=True)
    if os.path.exists(temp_js):
        os.remove(temp_js)

    if res.returncode == 0:
        print("🎉 ¡Sintaxis de JavaScript 100% VÁLIDA (Node.js syntax check PASSED)!")
    else:
        print("❌ Error de sintaxis en JavaScript tras actualizar src_dev/index.html:")
        print(res.stderr)
        raise RuntimeError("Syntax check failed on src_dev/index.html")

def compilar_protegido():
    print(f"\nCompilando versión protegida con {BUILD_PROTECTED_PATH}...")
    res = subprocess.run(["node", BUILD_PROTECTED_PATH], capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("❌ Error en compilación protegida:")
        print(res.stderr)
        raise RuntimeError("Build protected failed")
    print("✓ index.html protegido generado exitosamente.")

def main():
    print("=" * 70)
    print("INICIANDO REGENERACIÓN MAESTRA DE ABRIL 2027 (#091 AL #120 - INICIO Q2)")
    print("=" * 70)

    print("\nInicializando motor neuronal Kokoro ONNX...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX listo.")

    historias_procesadas = []
    total = len(BASE_ABRIL_DATA)

    for i, c in enumerate(BASE_ABRIL_DATA, 1):
        print(f"\n[{i}/{total}] Procesando {c['id']} | {c['fechaPublicacion']} | {c['titular'][:45]}...")
        proc = procesar_caso(c, kokoro)
        historias_procesadas.append(proc)

    actualizar_src_dev_abril(historias_procesadas)
    compilar_protegido()

    print("\n" + "=" * 70)
    print("RESUMEN DE VERIFICACIÓN DE DURACIONES ABRIL 2027 (REQUISITO >2:00 MIN):")
    print("=" * 70)
    all_ok = True
    for h in historias_procesadas:
        sec = h["duracionSegundos"]
        cumple = sec >= 120.0
        if not cumple:
            all_ok = False
        print(f"  {h['id']} | {h['fechaPublicacion']} | {sec:.1f}s ({h['duracionAudio']}) | {'[OK]' if cumple else '[FALLA]'}")

    if all_ok:
        print("\n🏆 ¡ÉXITO TOTAL! Los 30 audios de Abril 2027 superan holgadamente los 2:00 minutos.")
    else:
        print("\n⚠️ ALERTA: Algunos audios quedaron por debajo de 2:00 minutos.")

if __name__ == "__main__":
    main()
