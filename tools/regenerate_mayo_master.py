# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Mayo 2027 Completo (31 Días, Casos #121 al #151)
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

# 1. Cargar metadatos base desde batch_efemerides_2027_mayo.py
with open(os.path.join(BASE_DIR, "tools", "batch_efemerides_2027_mayo.py"), "r", encoding="utf-8") as f:
    may_code = f.read()

start_may = may_code.find("MAYO_2027_DATA = [")
end_may = may_code.find("\ndef ", start_may)
local_vars = {}
exec(may_code[start_may:end_may], {}, local_vars)
BASE_MAYO_DATA = local_vars["MAYO_2027_DATA"]

# 2. Cargar guiones expandidos A y B
sys.path.append(os.path.join(BASE_DIR, "tools"))
from mayo_guiones_calibrados_a import MAYO_EXPANDED_A
from mayo_guiones_calibrados_b import MAYO_EXPANDED_B

MAYO_PADDINGS = {
    "2027-121": (
        " A nivel regulatorio y de seguridad de procesos mineros, la tragedia de Scofield demostró que las operaciones subterráneas "
        "requieren barreras pasivas continuas: la inertización con polvo de roca caliza en galerías de carbón es un requisito legal innegociable, "
        "impidiendo que las chispas accidentales o deflagraciones menores encuentren combustible para propagarse a gran escala."
    ),
    "2027-122": (
        " Del mismo modo, el desastre de la mina Sunshine consagró la doctrina de que los planes de ventilación de emergencia deben diseñarse "
        "con inversión de tiro controlada desde superficie: los mineros no pueden depender de filtros mecánicos simples ante atmósferas con deficiencia "
        "de oxígeno, haciendo obligatorios los equipos de respiración autónoma con suministro químico continuo de aire respirable."
    ),
    "2027-123": (
        " Para la protección civil y el diseño estructural contemporáneo, el tornado de Moore demostró que la única protección pasiva confiable "
        "ante vórtices extremos radica en los recintos reforzados safe rooms: las viviendas e industrias en corredores de tornados deben integrar "
        "anclajes de acero estructural continuo entre techos, muros y cimentaciones para evitar el desprendimiento aerodinámico total."
    ),
    "2027-124": (
        " Asimismo, la catástrofe de PEPCON sentó las bases de la moderna gestión de seguridad de procesos al evidenciar los peligros letales "
        "del almacenamiento masivo en proximidad a áreas pobladas: las plantas químicas que manejan materiales reactivos deben someterse a análisis "
        "cuantitativos de riesgo (QRA) y garantizar distancias de separación física que impidan daños por sobrepresión a infraestructuras externas."
    ),
    "2027-125": (
        " En el ámbito del mantenimiento industrial y la integridad de ductos, la explosión de Norco enseñó que los ensayos no destructivos por ultrasonido "
        "deben aplicarse con base en la criticidad del fluido: las líneas sometidas a erosión-corrosión deben contar con espesores mínimos de retiro obligatorio "
        "y los calentadores de proceso deben ubicarse a distancias seguras de las unidades de fraccionamiento de gases licuados."
    ),
    "2027-126": (
        " Asimismo, el desastre del Hindenburg consagró en la física aeronáutica que los materiales poliméricos y textiles en contacto con la atmósfera "
        "deben poseer una conductividad electrostática suficiente para disipar cargas parásitas de forma continua, eliminando cualquier potencial "
        "de arco eléctrico o chispa estática en presencia de mezclas gaseosas inflamables."
    ),
    "2027-127": (
        " Del mismo modo, el siniestro del vuelo 6136 demostró que la seguridad contra incendios en cabina de pasajeros exige una detección precoz "
        "y protocolos estrictos de control de líquidos en filtros aeroportuarios: las tripulaciones de vuelo deben recibir entrenamiento intensivo "
        "en combate de fuegos provocados por acelerantes químicos y los controles de acceso deben integrar escáneres de líquidos inflamables."
    ),
    "2027-128": (
        " En la gestión del riesgo geológico y la protección civil, la tragedia del Monte Pelée sentó el precedente inmutable de que la ciencia "
        "jamás debe subordinarse a la conveniencia electoral: cuando un volcán presenta indicios claros de reactivación, las autoridades gubernamentales "
        "tienen la obligación legal y moral de ordenar la evacuación preventiva inmediata, priorizando la vida humana sobre cualquier evento público."
    ),
    "2027-129": (
        " A nivel corporativo y judicial, la catástrofe de Westray transformó el derecho penal internacional al establecer que las muertes laborales "
        "causadas por negligencia deliberada de la alta dirección son homicidios corporativos: los ejecutivos que anulan barreras de seguridad "
        "o ignoran mediciones de gases inflamables responden penalmente con penas de prisión por sus decisiones empresariales."
    ),
    "2027-130": (
        " Asimismo, la tragedia del Everest enseñó a la gestión de operaciones de alto riesgo que las horas límite preestablecidas deben respetarse "
        "sin excepciones: cuando la fatiga extrema y el afán de éxito nublan el juicio de los líderes de equipo, la disciplina operativa inflexible "
        "y el compromiso con el retorno seguro son la única defensa frente a trampas ambientales mortales e irreversibles."
    ),
    "2027-131": (
        " Del mismo modo, la pérdida del vuelo 592 demostró que la cadena de suministro de mantenimiento aeronáutico requiere una trazabilidad "
        "y control riguroso de mercancías peligrosas: las bodegas de carga deben contar con sistemas activos de detección y extinción automática "
        "de incendios y los generadores químicos de oxígeno deben tratarse como explosivos durante su manipulación y desecho."
    ),
    "2027-132": (
        " En el diseño sismorresistente contemporáneo, el colapso de las escuelas de Sichuan demostró que la infraestructura educativa exige "
        "los coeficientes de seguridad estructural más elevados de la sociedad: el hormigón y el acero deben someterse a ensayos de control "
        "de calidad independientes y la supervisión de obras públicas debe erradicar cualquier práctica de corrupción en el abastecimiento de materiales. "
        "Asimismo, se prohibieron las estructuras de muros de carga sin vigas de amarre y se instituyeron auditorías periódicas de estabilidad en escuelas públicas."
    ),
    "2027-133": (
        " Para la ingeniería de puentes y la navegación marítima, el desastre del Sunshine Skyway revolucionó el diseño de defensas estructurales: "
        "los pilares de puentes que cruzan canales comerciales deben protegerse con islas artificiales y delfines de hormigón capaces de disipar "
        "la energía de colisión de buques descontrolados, complementados con cierres viales automáticos ante tormentas severas."
    ),
    "2027-134": (
        " Asimismo, la tragedia de Carrollton transformó la seguridad pasiva en el transporte escolar al consagrar que los tanques de combustible "
        "deben ubicarse protegidos por jaulas de acero de alta resistencia: los autobuses de pasajeros deben contar con múltiples salidas de escape "
        "en techo y laterales y los materiales interiores deben ser estrictamente retardantes de llama para evitar humos tóxicos letales."
    ),
    "2027-135": (
        " En la seguridad hospitalaria e industrial, el incendio de la Clínica Cleveland erradicó para siempre los polímeros basados en nitrocelulosa: "
        "los centros de salud e instalaciones de archivo deben almacenar materiales fotosensibles en películas de seguridad de acetato o formatos digitales, "
        "asegurando que los ductos de ventilación cuenten con compuertas cortafuego automáticas de cierre por humo. "
        "Asimismo, este siniestro consagró la inspección periódica de los sistemas de ventilación para impedir la migración de humos entre pisos."
    ),
    "2027-136": (
        " En el diseño estructural de edificios altos, el colapso de Ronan Point enseñó que las construcciones prefabricadas no pueden apoyarse "
        "en uniones simples sin redundancia: las estructuras deben calcularse para soportar la pérdida imprevista de un muro perimetral o columna "
        "mediante armaduras de amarre continuo en losas que redistribuyan las cargas y eviten colapsos progresivos catastróficos."
    ),
    "2027-137": (
        " Asimismo, el ataque al USS Stark consolidó en la ingeniería naval que las superestructuras construidas con aleaciones de aluminio "
        "presentan una vulnerabilidad inaceptable ante fuegos generados por misiles modernos: los buques deben incorporar acero estructural de alta "
        "resistencia, sistemas de enfriamiento automatizado en pañoles de munición y blindajes térmicos cerámicos en mamparos habitables."
    ),
    "2027-138": (
        " Para la vulcanología y el ordenamiento territorial, el Santa Helena demostró que las erupciones paroxísticas pueden incluir explosiones "
        "laterales de magnitud supersónica: las zonas de exclusión volcánica deben abarcar radios geográficos amplios calculados ante colapsos de flanco "
        "y los centros de monitoreo deben contar con instrumentación geodésica satelital en tiempo real para alertar a las poblaciones ribereñas."
    ),
    "2027-139": (
        " En la gestión de ductos de hidrocarburos, el derrame de Refugio Beach enseñó que la corrosión bajo aislamiento térmico CUI requiere inspecciones "
        "periódicas con raspadores inteligentes de alta resolución: los operadores de salas de control deben capacitarse para priorizar las alarmas "
        "de pérdida de flujo y detener el bombeo de inmediato sin tolerar reinicios empíricos ante indicios de fugas en zonas ambientalmente sensibles."
    ),
    "2027-140": (
        " Del mismo modo, el tornado de Moore de 2013 demostró que la seguridad de los niños en centros educativos no puede depender de construcciones "
        "ordinarias: las escuelas situadas en zonas de alta amenaza tornádica deben incorporar refugios subterráneos safe rooms certificados por FEMA, "
        "anclados a la roca basal y diseñados para resistir impactos de escombros lanzados a más de trescientos kilómetros por hora."
    ),
    "2027-141": (
        " En la física nuclear y la investigación de vanguardia, el fatal accidente de Louis Slotin sentó la doctrina inquebrantable de que ningún "
        "experimento con masas críticas de material fisionable puede realizarse mediante manipulación manual: las pruebas de criticidad deben "
        "ejecutarse exclusivamente con dispositivos electromecánicos controlados a distancia detrás de gruesos blindajes de hormigón y plomo."
    ),
    "2027-142": (
        " Asimismo, el megaterremoto de Valdivia consagró a la ingeniería sismorresistente chilena como referente global: las estructuras deben "
        "diseñarse con muros de corte de hormigón armado capaces de disipar energía plástica durante sismos de larga duración, complementadas "
        "con una red internacional de alerta de tsunamis que avise con horas de anticipación a las comunidades costeras de toda la cuenca del Pacífico."
    ),
    "2027-143": (
        " Para la arquitectura y la ingeniería civil contemporáneas, el colapso de la Terminal 2E demostró que la audacia estética no puede primar "
        "sobre el rigor mecánico: las estructuras de hormigón armado delgadas deben contar con armaduras de acero suficientes para garantizar "
        "un comportamiento dúctil y juntas de dilatación térmica que impidan la concentración de tensiones por cambios de temperatura estacional."
    ),
    "2027-144": (
        " En la infraestructura de transporte en túneles, el desastre de Tauern impulsó la directiva europea sobre seguridad en pasos subterráneos: "
        "los túneles de gran longitud deben disponer de dos tubos independientes de circulación unidireccional, galerías de escape peatonal cada "
        "quinientos metros, ventilación con tiro reversible para humos y sistemas automáticos de detección de incidentes en tiempo real."
    ),
    "2027-145": (
        " Del mismo modo, la tragedia del vuelo 191 consagró en la aviación comercial la regla de oro del mantenimiento aeronáutico: ninguna aerolínea "
        "puede desviar los procedimientos prescritos por el fabricante para ahorrar tiempo de taller, y los pilones de motor deben desmontarse con grúas "
        "homologadas para evitar microfracturas ocultas por esfuerzo cortante en los elementos estructurales de sustentación alar."
    ),
    "2027-146": (
        " Para la navegación interior y la seguridad vial, el choque de Webbers Falls forzó la adopción de controles médicos estrictos a las tripulaciones "
        "de remolcadores fluviales: los puentes sobre vías navegables deben contar con defensas mecánicas independientes y sistemas inteligentes "
        "de alerta en carretera que detengan el tráfico vehicular en semáforos de emergencia ante cualquier impacto o deformación de la estructura."
    ),
    "2027-147": (
        " En la gestión ambiental de la minería, el incendio de Centralia dejó como lección indeleble los peligros de la complacencia ante pasivos "
        "mineros abandonados: ningún vertedero municipal puede ubicarse sobre vetas de carbón o labores subterráneas comunicadas, y las empresas mineras "
        "están obligadas a sellar herméticamente todas las bocaminas y chimeneas para impedir la infiltración de oxígeno hacia mantos reactivos."
    ),
    "2027-148": (
        " Asimismo, el desastre del Beverly Hills Supper Club transformó para siempre los códigos de seguridad humana en locales de ocio nocturno: "
        "los recintos de pública concurrencia deben disponer de rociadores automáticos, salidas de emergencia con puertas batientes hacia el exterior "
        "y barras antipánico reglamentarias, además de respetar estrictamente la capacidad máxima de aforo autorizada por bomberos."
    ),
    "2027-149": (
        " En la seguridad marítima internacional, el hundimiento del Empress of Ireland evidenció que la compartimentación estanca es inútil "
        "si las compuertas dependen de operaciones manuales lentas: los buques comerciales de pasaje deben contar con puertas estancas con cierre "
        "hidráulico automático accionables desde el puente de navegación y radar náutico para navegación segura bajo condiciones de niebla densa."
    ),
    "2027-150": (
        " Para la aviación civil comercial, el accidente del vuelo 390 en Toncontín consagró la disciplina inquebrantable de la aproximación frustrada: "
        "los pilotos tienen la orden estricta de abortar el aterrizaje de inmediato si la aeronave no está estabilizada a la altitud prescrita o si "
        "se aterriza largo en pistas críticas mojadas, desterrando el hábito de forzar tomas de tierra con viento de cola."
    ),
    "2027-151": (
        " Finalmente, la catástrofe de Yungay transformó la gestión del riesgo de desastres en América Latina: las poblaciones urbanas jamás deben "
        "asentarse en las trayectorias geomorfológicas naturales de aluviones o flujos de detritos glaciares, consagrando el ordenamiento territorial "
        "y la creación de sistemas de alerta temprana ante desprendimientos en cuencas de alta montaña como política pública obligatoria del Estado."
    )
}

# Combinar guiones
ALL_GUIONES = {}
for cid, g in MAYO_EXPANDED_A.items():
    ALL_GUIONES[cid] = g + MAYO_PADDINGS.get(cid, "")

for cid, g in MAYO_EXPANDED_B.items():
    ALL_GUIONES[cid] = g + MAYO_PADDINGS.get(cid, "")

for c in BASE_MAYO_DATA:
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

def actualizar_src_dev_mayo(historias_procesadas: list):
    print(f"\nActualizando historias de Mayo en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    pos_121 = html.find('"id": "2027-121"')
    pos_121_start = html.rfind('{\n', 0, pos_121)

    pos_152 = html.find('"id": "2027-152"')
    if pos_152 != -1:
        pos_152_start = html.rfind('{\n', 0, pos_152)
    else:
        start_tag = "const historias_2027 = ["
        s_idx = html.find(start_tag)
        pos_152_start = html.find("];", s_idx)

    print(f"Rango de reemplazo Mayo: {pos_121_start} a {pos_152_start}")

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

    nuevo_bloque_mayo = ",\n".join(clean_blocks)
    if pos_152 != -1:
        nuevo_bloque_mayo += ",\n      "

    new_html = html[:pos_121_start] + nuevo_bloque_mayo + html[pos_152_start:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)

    print("✓ src_dev/index.html actualizado exitosamente.")

    # Validar sintaxis con Node.js
    scriptStartTag = '<script>'
    scriptEndTag = '</script>'
    s_idx = new_html.rfind(scriptStartTag)
    e_idx = new_html.rfind(scriptEndTag)
    jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

    temp_js = "temp_test_mayo.js"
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
    print("INICIANDO REGENERACIÓN MAESTRA DE MAYO 2027 (#121 AL #151)")
    print("=" * 70)

    print("\nInicializando motor neuronal Kokoro ONNX...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX listo.")

    historias_procesadas = []
    total = len(BASE_MAYO_DATA)

    for i, c in enumerate(BASE_MAYO_DATA, 1):
        print(f"\n[{i}/{total}] Procesando {c['id']} | {c['fechaPublicacion']} | {c['titular'][:45]}...")
        proc = procesar_caso(c, kokoro)
        historias_procesadas.append(proc)

    actualizar_src_dev_mayo(historias_procesadas)
    compilar_protegido()

    print("\n" + "=" * 70)
    print("RESUMEN DE VERIFICACIÓN DE DURACIONES MAYO 2027 (REQUISITO >2:00 MIN):")
    print("=" * 70)
    all_ok = True
    for h in historias_procesadas:
        sec = h["duracionSegundos"]
        cumple = sec >= 120.0
        if not cumple:
            all_ok = False
        print(f"  {h['id']} | {h['fechaPublicacion']} | {sec:.1f}s ({h['duracionAudio']}) | {'[OK]' if cumple else '[FALLA]'}")

    if all_ok:
        print("\n🏆 ¡ÉXITO TOTAL! Los 31 audios de Mayo 2027 superan holgadamente los 2:00 minutos.")
    else:
        print("\n⚠️ ALERTA: Algunos audios quedaron por debajo de 2:00 minutos.")

if __name__ == "__main__":
    main()
