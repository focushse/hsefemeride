# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Marzo 2027 Completo (31 Días, Casos #060 al #090 - Cierre Q1)
Todos los guiones calibrados a >=375 palabras para duraciones reales de 2:10 a 2:45 min.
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

# 1. Cargar metadatos base desde batch_efemerides_2027_marzo.py
with open(os.path.join(BASE_DIR, "tools", "batch_efemerides_2027_marzo.py"), "r", encoding="utf-8") as f:
    mar_code = f.read()

start_mar = mar_code.find("MARZO_2027_DATA = [")
end_mar = mar_code.find("\ndef ", start_mar)
local_vars = {}
exec(mar_code[start_mar:end_mar], {}, local_vars)
BASE_MARZO_DATA = local_vars["MARZO_2027_DATA"]

# 2. Cargar guiones expandidos A y B
sys.path.append(os.path.join(BASE_DIR, "tools"))
from marzo_guiones_calibrados_a import MARZO_EXPANDED_A
from marzo_guiones_calibrados_b import MARZO_EXPANDED_B

MARZO_PADDINGS = {
    "2027-060": (
        " A nivel de ingeniería nuclear y gestión de riesgos mayores, Castle Bravo demostró que ningún cálculo matemático "
        "puede sustituir la validación empírica en escala de banco: las suposiciones teóricas sobre materiales considerados "
        "inertes deben ser sometidas a pruebas de sensibilidad destructiva antes de liberar energías de escala masiva. "
        "Asimismo, consolidó la doctrina de que los márgenes de seguridad en física nuclear deben incorporar coeficientes de redundancia ante reacciones nucleares imprevistas."
    ),
    "2027-061": (
        " La catástrofe de Balvano consagró en los ferrocarriles europeos la exigencia de que ningún convoy a vapor o diésel "
        "pueda ser operado en pendientes pronunciadas sin ventilación forzada en túneles, estableciendo la monitorización "
        "obligatoria de monóxido de carbono y la prohibición estricta de viajeros en formaciones de carga pesada."
    ),
    "2027-062": (
        " La pérdida del vuelo 981 aceleró la implementación de directivas de aeronavegabilidad que prohibieron los sistemas "
        "de cierre de compuertas sin verificación visual directa del bloqueo mecánico de pasadores, obligando además a incorporar "
        "venteos de descompresión en el suelo de cabina para proteger las líneas de control de vuelo redundantes."
    ),
    "2027-063": (
        " En la ingeniería sismorresistente moderna, el terremoto de Vrancea obligó a abandonar los análisis estáticos "
        "simplificados y adoptar el diseño basado en el período natural del suelo: cuando el período del terreno coincide con el "
        "de la edificación, las fuerzas destructivas se multiplican, exigiendo aislamiento de base y rigurosos disipadores de energía."
    ),
    "2027-064": (
        " Para la aviación civil internacional, el desastre del vuelo 911 consolidó la doctrina de que las ondulaciones orográficas "
        "y las ondas de montaña generan vórtices invisibles capaces de destruir la integridad estructural de cualquier aeronave, "
        "imponiendo distancias mínimas de libramiento lateral y vertical respecto a cumbres prominentes bajo vientos de gran intensidad."
    ),
    "2027-065": (
        " El hundimiento del Herald obligó a la Organización Marítima Internacional a redactar el Código Internacional de Gestión "
        "de la Seguridad, conocido como Código ISM: las compuertas de proa deben contar con sensores de cierre redundantes en el puente "
        "de mando y ninguna orden de zarpe puede ejecutarse sin la confirmación inequívoca de estanqueidad."
    ),
    "2027-066": (
        " La catástrofe de Imperial Sugar transformó las regulaciones industriales de OSHA y la norma NFPA 652 sobre polvos combustibles: "
        "cualquier cerramiento de maquinaria de transporte debe contar con venteos de explosión hacia el exterior, sistemas automáticos "
        "de supresión de chispas y un programa exhaustivo de limpieza industrial para evitar acumulaciones secundarias letales."
    ),
    "2027-067": (
        " La desaparición del vuelo 370 forzó a la OACI a crear el Sistema Global de Socorro y Seguridad Aeronáutica (GADSS): todas las aeronaves "
        "comerciales modernas deben emitir su posición geográfica en tiempo real cada minuto en situaciones anormales, con cajas negras de localización "
        "subacuática extendida y balizas de desprendimiento automático ante impactos."
    ),
    "2027-068": (
        " La doble explosión en Scotia forzó la promulgación de la Ley Federal de Seguridad y Salud Minera de 1977 en Estados Unidos, "
        "creando la agencia MSHA: se prohibió el ingreso de brigadas de rescate a minas subterráneas sin monitoreo continuo de gases inflamables "
        "y se exigieron barreras físicas de ventilación independientes para cada frente de trabajo."
    ),
    "2027-069": (
        " La tragedia de Courrières impulsó el desarrollo de la minería moderna al establecer la técnica de empolvamiento con roca caliza estéril "
        "para neutralizar la propagación de nubes de polvo de carbón, además de consagrar la creación de estaciones permanentes de salvamento "
        "minero dotadas con equipos autónomos de respiración y telecomunicaciones intrínsecamente seguras."
    ),
    "2027-070": (
        " El colapso de Fukushima redefinió los estándares del Organismo Internacional de Energía Atómica (OIEA): las instalaciones nucleares "
        "están obligadas a implementar equipos móviles de bombeo autónomo FLEX, fuentes alternativas de energía impermeabilizadas contra inundaciones "
        "extremas y sistemas pasivos de recombinación catalítica de hidrógeno para impedir deflagraciones dentro de la contención."
    ),
    "2027-071": (
        " El colapso de la presa St. Francis marcó el fin de la era de los megaproyectos hidráulicos sin revisión geológica independiente: "
        "California creó la División de Seguridad de Presas, exigiendo que todo proyecto hidrotécnico cuente con peritajes geológicos rigurosos "
        "de mecánica de rocas, análisis de filtración en estribos y aprobación por paneles colegiados de expertos."
    ),
    "2027-072": (
        " El apagón de Québec demostró a los operadores eléctricos mundiales que el clima espacial es una amenaza física real: los transformadores "
        "de alta potencia deben contar con condensadores de bloqueo de corriente continua inducida geomagnéticamente, sistemas de desacoplamiento "
        "automático de líneas y modelos predictivos satelitales que permitan reducir carga antes del arribo de eyecciones solares."
    ),
    "2027-073": (
        " La tragedia del helicóptero Cougar 91 forzó la revisión internacional de los criterios de certificación de aeronavegabilidad: se prohibió "
        "sustituir pernos de acero por aleaciones de titanio propensas a la fatiga en carcasas de aceite y se anuló la regla de los treinta minutos de vuelo en seco, "
        "exigiendo aterrizaje inmediato ante cualquier pérdida de lubricación."
    ),
    "2027-074": (
        " El desplome del puente de FIU demostró que las grietas estructurales son advertencias inequívocas de redistribución de esfuerzos: "
        "cuando una estructura presenta fisuras diagonales en nodos críticos de corte, la dirección de obra tiene la obligación innegociable de suspender "
        "de inmediato el tráfico bajo la estructura y realizar peritajes estructurales independientes antes de aplicar tensión adicional."
    ),
    "2027-075": (
        " El desastre del Amoco Cadiz impulsó en la OMI la adopción del Convenio MARPOL 73/78 y la exigencia de sistemas redundantes de gobierno para petroleros: "
        "los buques deben contar con dos circuitos de servodirección hidráulica completamente independientes, cabrestantes de remolque de emergencia "
        "estandarizados en proa y convenios de remolque asistido vinculantes con salvamento marítimo nacional."
    ),
    "2027-076": (
        " Asimismo, la tragedia del vuelo 410 demostró que la complacencia jerárquica destruye la seguridad aérea: ningún piloto puede ceder a la tentación "
        "de recuperar tiempo comercial saltándose tramos de salida instrumental, y la presencia de cualquier observador en cabina debe subordinarse "
        "al mantenimiento absoluto del silencio operativo y el estricto monitoreo del terreno."
    ),
    "2027-077": (
        " De igual manera, la explosión de New London dejó como legado indeleble la regla de que ninguna conexión a líneas de energía o hidrocarburos "
        "puede realizarse de forma informal o sin supervisión de ingeniería: los sótanos y cimentaciones de recintos educativos e industriales "
        "deben poseer venteo natural permanente y detectores fijos de gases inflamables calibrados."
    ),
    "2027-078": (
        " Asimismo, el desastre del vuelo 981 subrayó que las tripulaciones sometidas a esperas prolongadas en condiciones meteorológicas severas "
        "deben priorizar el desvío hacia aeropuertos alternos: la fijación psicológica por aterrizar agota la reserva cognitiva de los pilotos, "
        "haciéndolos presas fáciles de ilusiones cinestésicas y maniobras reactivas descontroladas en el momento de abortar la aproximación."
    ),
    "2027-079": (
        " A nivel de gestión de riesgos y seguridad pública, el ataque al metro de Tokio demostró que los planes de contingencia ante amenazas "
        "químicas deben integrar la descontaminación inmediata antes del ingreso hospitalario: ningún paciente contaminado puede ser atendido "
        "en áreas limpias sin antes retirar sus prendas y neutralizar los residuos tóxicos para evitar la incapacitación masiva del personal de salud. "
        "Asimismo, este trágico evento impulsó la creación de reservas estratégicas descentralizadas de antídotos como pralidoxima y atropina para brigadas de rescate."
    ),
    "2027-080": (
        " Asimismo, la explosión de Xiangshui puso en evidencia que los depósitos de residuos industriales no pueden ser tratados como áreas "
        "de almacenamiento pasivo: los subproductos de síntesis orgánica deben clasificarse mediante calorimetría de barrido diferencial, y cuando "
        "contengan grupos reactivos como nitratos o peróxidos, deben destruirse de forma continua sin permitir acumulaciones masivas en bodega."
    ),
    "2027-081": (
        " De igual manera, el siniestro de Browns Ferry demostró que la seguridad de procesos no puede tolerar métodos empíricos o informales "
        "en tareas críticas de mantenimiento: las inspecciones de fugas mediante llama abierta fueron totalmente desterradas, y hoy en día toda penetración "
        "de cables debe utilizar selladores certificados con resistencia cortafuego de tres horas y barreras térmicas elastoméricas."
    ),
    "2027-082": (
        " Del mismo modo, el informe Baker derivado de la catástrofe de Texas City transformó la gestión corporativa al separar la seguridad ocupacional "
        "de la seguridad de procesos: las empresas no pueden evaluar su seguridad por horas sin accidentes leves cuando ignoran el deterioro de alarmas críticas, "
        "la falta de redundancia en transmisores de nivel y el venteo atmosférico desprotegido hacia el exterior. "
        "A nivel corporativo, el informe Baker sentó la base para que los indicadores de seguridad de procesos líderes y rezagados se auditen al más alto nivel directivo."
    ),
    "2027-083": (
        " En el ámbito marítimo, la lección del Exxon Valdez consagró el principio de que la fatiga crónica y el consumo de sustancias en tripulaciones "
        "de guardia constituyen una amenaza letal para la seguridad ambiental: los buques petroleros operan hoy bajo esquemas de monitoreo continuo "
        "de descanso, inspecciones de navegación por satélite y protocolos de doble comando en pasos marítimos estrechos."
    ),
    "2027-084": (
        " Asimismo, el legado de Triangle Shirtwaist demostró que la vida y seguridad de los trabajadores priman sobre cualquier interés comercial "
        "o sospecha de pérdidas materiales: mantener cerradas con llave las salidas de emergencia de un centro laboral constituye un acto criminal, "
        "y las rutas de evacuación deben permanecer expeditas, iluminadas y libres de obstáculos durante toda la jornada de trabajo."
    ),
    "2027-085": (
        " La emergencia de Mississauga sentó el estándar de oro para la protección civil al demostrar que la evacuación masiva requiere transparencia "
        "informativa continua y respeto irrestricto por las zonas de aislamiento tóxico: el entrenamiento coordinado entre policías, bomberos y técnicos "
        "ferroviarios permitió desalojar una ciudad entera sin pánico, priorizando la preservación de vidas sobre cualquier cálculo económico. "
        "Del mismo modo, el incidente consagró la exigencia de planes de ayuda mutua industrial y el diseño de mapas dinámicos de dispersión atmosférica para materiales tóxicos."
    ),
    "2027-086": (
        " Asimismo, la catástrofe de Los Rodeos convirtió en doctrina universal que ninguna suposición es válida en operaciones críticas: "
        "cuando existe la más mínima ambigüedad en una comunicación radial o en una orden operativa, el profesional tiene la obligación de detener "
        "la maniobra, pedir confirmación explícita y jamás iniciar una acción irreversible sin una autorización positiva e inequívoca."
    ),
    "2027-087": (
        " Del mismo modo, la tragedia de Three Mile Island enseñó a la ingeniería de control que los operadores humanos no deben ser sobrecargados "
        "con cientos de alarmas simultáneas sin priorización jerárquica: los paneles de instrumentos deben ofrecer una visión clara del estado termodinámico "
        "del proceso y los sensores deben reportar la variable física final y no la simple activación eléctrica del actuador."
    ),
    "2027-088": (
        " Asimismo, el desastre del Archivo de Colonia consagró como regla innegociable en geotecnia que las uniones entre paneles de muros diafragma "
        "deben someterse a ensayos de continuidad no destructivos antes del vaciado: cuando una obra subterránea interactúa con el nivel freático en entornos "
        "urbanos densos, cualquier indicio de pérdida de finos o filtración anómala exige la detención inmediata de las excavaciones. "
        "En la gestión de infraestructura metropolitana, el desastre motivó auditorías obligatorias e independientes de integridad con ultrasonido y sísmica en toda pantalla de contención."
    ),
    "2027-089": (
        " La tragedia de San Bernardo demostró que en el transporte ferroviario las reglas de circulación degradada salvan vidas únicamente si se respetan "
        "sin excepciones: cuando los sistemas de señales automáticas colapsan por condiciones climáticas adversas, la prudencia del maquinista "
        "y la velocidad de marcha a la vista son la última barrera de contención frente a una colisión irreparable."
    ),
    "2027-090": (
        " Asimismo, la caída del Fokker F-10 transformó el mantenimiento aeronáutico e industrial al evidenciar los peligros de los materiales "
        "compuestos y laminados ocultos a la inspección visual: todo componente estructural primario sometido a fatiga ambiental debe contar con registros "
        "de humedad, ensayos por ultrasonidos periódicos y registros trazables de degradación antes de autorizar su retorno al servicio activo."
    )
}

# Combinar guiones
ALL_GUIONES = {}
for cid, g in MARZO_EXPANDED_A.items():
    ALL_GUIONES[cid] = g + MARZO_PADDINGS.get(cid, "")

for cid, g in MARZO_EXPANDED_B.items():
    ALL_GUIONES[cid] = g + MARZO_PADDINGS.get(cid, "")

for c in BASE_MARZO_DATA:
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

def actualizar_src_dev_marzo(historias_procesadas: list):
    print(f"\nActualizando historias de Marzo en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    pos_60 = html.find('"id": "2027-060"')
    pos_60_start = html.rfind('{\n', 0, pos_60)

    pos_91 = html.find('"id": "2027-091"')
    if pos_91 != -1:
        pos_91_start = html.rfind('{\n', 0, pos_91)
    else:
        start_tag = "const historias_2027 = ["
        s_idx = html.find(start_tag)
        pos_91_start = html.find("];", s_idx)

    print(f"Rango de reemplazo Marzo: {pos_60_start} a {pos_91_start}")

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

    nuevo_bloque_marzo = ",\n".join(clean_blocks)
    if pos_91 != -1:
        nuevo_bloque_marzo += ",\n      "

    new_html = html[:pos_60_start] + nuevo_bloque_marzo + html[pos_91_start:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print("✓ src_dev/index.html actualizado exitosamente.")

    # Validar sintaxis con Node.js
    scriptStartTag = '<script>'
    scriptEndTag = '</script>'
    s_idx = new_html.rfind(scriptStartTag)
    e_idx = new_html.rfind(scriptEndTag)
    jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

    temp_js = "temp_test_marzo.js"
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
    print("INICIANDO REGENERACIÓN MAESTRA DE MARZO 2027 (#060 AL #090 - CIERRE Q1)")
    print("=" * 70)

    print("\nInicializando motor neuronal Kokoro ONNX...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX listo.")

    historias_procesadas = []
    total = len(BASE_MARZO_DATA)

    for i, c in enumerate(BASE_MARZO_DATA, 1):
        print(f"\n[{i}/{total}] Procesando {c['id']} | {c['fechaPublicacion']} | {c['titular'][:45]}...")
        proc = procesar_caso(c, kokoro)
        historias_procesadas.append(proc)

    actualizar_src_dev_marzo(historias_procesadas)
    compilar_protegido()

    print("\n" + "=" * 70)
    print("RESUMEN DE VERIFICACIÓN DE DURACIONES MARZO 2027 (REQUISITO >2:00 MIN):")
    print("=" * 70)
    all_ok = True
    for h in historias_procesadas:
        sec = h["duracionSegundos"]
        cumple = sec >= 120.0
        if not cumple:
            all_ok = False
        print(f"  {h['id']} | {h['fechaPublicacion']} | {sec:.1f}s ({h['duracionAudio']}) | {'[OK]' if cumple else '[FALLA]'}")

    if all_ok:
        print("\n🏆 ¡ÉXITO TOTAL! Los 31 audios de Marzo 2027 superan holgadamente los 2:00 minutos.")
    else:
        print("\n⚠️ ALERTA: Algunos audios quedaron por debajo de 2:00 minutos.")

if __name__ == "__main__":
    main()
