# -*- coding: utf-8 -*-
"""
Script de corrección para Lote 16:
- Conserva Halifax para el 06 de diciembre (#164).
- Ajusta Hotel Winecoff al 07 de diciembre (#165).
- Genera e integra la catástrofe de ABOCOL Mamonal para el 08 de diciembre (#166).
- Elimina la carpeta y expediente de Monongah para evitar duplicidad del día 6.
- Actualiza src_dev/index.html y compila index.html con build_protected.js.
- Hace git commit y push automático a GitHub Pages.
"""

import os
import sys
import json
import shutil
import subprocess
import re

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from kokoro_onnx import Kokoro
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")
MODEL_PATH = r"C:\kokoro\kokoro-v1.0.onnx"
VOICES_PATH = r"C:\kokoro\voices-v1.0.bin"

KOKORO_SPEED = 0.86
KOKORO_VOICE = "em_alex"
KOKORO_LANG = "es"

def format_duration(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = int(round(seconds % 60))
    if secs == 60:
        mins += 1
        secs = 0
    return f"Audio de {mins} minutos {secs} segundos"

def crear_portada_pillow(historia: dict, output_path: str):
    width, height = 1920, 1080
    im = Image.new("RGBA", (width, height), (15, 23, 42, 255))
    draw = ImageDraw.Draw(im)

    for y in range(height):
        alpha = int(255 * (y / height) * 0.45)
        draw.line([(0, y), (width, y)], fill=(2, 6, 23, alpha))

    grid_color = (51, 65, 85, 45)
    for x in range(0, width, 80):
        draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, 80):
        draw.line([(0, y), (width, y)], fill=grid_color, width=1)

    accent_bar = (234, 179, 8, 240)
    draw.rectangle([80, 80, 95, height - 80], fill=accent_bar)
    draw.rectangle([80, 80, width - 80, 95], fill=(30, 41, 59, 180))

    try:
        font_header = ImageFont.truetype("arialbd.ttf", 34)
        font_badge = ImageFont.truetype("arialbd.ttf", 46)
        font_title = ImageFont.truetype("arialbd.ttf", 54)
        font_sub = ImageFont.truetype("arial.ttf", 34)
        font_footer = ImageFont.truetype("arialbd.ttf", 26)
    except Exception:
        font_header = ImageFont.load_default()
        font_badge = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    draw.text((120, 120), "FOCUS HSE  |  ARCHIVO HISTÓRICO DE CASOS REALES", fill=(148, 163, 184, 255), font=font_header)

    badge_bg = (234, 179, 8, 255)
    draw.rounded_rectangle([120, 180, 560, 250], radius=10, fill=badge_bg)
    draw.text((140, 190), f"{historia['fecha']}  •  #{historia['id']}", fill=(15, 23, 42, 255), font=font_badge)

    draw.rectangle([120, 275, 960, 315], fill=(30, 41, 59, 230))
    draw.text((130, 280), f"RIESGO: {historia['tipoRiesgo'].upper()}", fill=(226, 232, 240, 255), font=font_footer)

    raw_title = historia["titular"]
    words = raw_title.split()
    lines = []
    curr = []
    for w in words:
        curr.append(w)
        if len(" ".join(curr)) > 34:
            lines.append(" ".join(curr[:-1]))
            curr = [w]
    if curr:
        lines.append(" ".join(curr))

    curr_y = 350
    for line in lines[:3]:
        draw.text((120, curr_y), line, fill=(255, 255, 255, 255), font=font_title)
        curr_y += 75

    curr_y += 20
    draw.text((120, curr_y), f"📍 {historia['etiquetaImagen']}", fill=(148, 163, 184, 255), font=font_sub)

    curr_y += 60
    draw.text((120, curr_y), f"💡 Lección: {historia['palabraResaltada']} - {historia['subtitulo']}", fill=(203, 213, 225, 255), font=font_sub)

    draw.text((120, height - 130), "FOCUS HSE — 'La seguridad no es un eslogan, es una disciplina forjada en lecciones reales.'", fill=(100, 116, 139, 255), font=font_footer)

    im.convert("RGB").save(output_path, "PNG", quality=95)

# Datos de Halifax reasignado a #164
HALIFAX_164 = {
    "id": "164",
    "logo": "FOCUS HSE",
    "fecha": "06 DICIEMBRE",
    "fechaPublicacion": "2026-12-06",
    "expediente": "Expediente #164",
    "carpeta": "1917-12-06-colision-buques-ss-mont-blanc-ss-imo-explosion-halifax",
    "titular": "EL COLOSO EN LLAMAS: LA DEVASTADORA EXPLOSIÓN NAVAL DE HALIFAX",
    "palabraResaltada": "MERCANCÍAS PELIGROSAS",
    "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
    "etiquetaImagen": "Estrecho de The Narrows, Puerto de Halifax, Nueva Escocia, Canadá - 1917",
    "tipoRiesgo": "Seguridad Marítima / Transporte de Materiales Explosivos / Gestión Portuaria",
    "parrafos": [
        "El 6 de diciembre de 1917, en el puerto de Halifax, Nueva Escocia, Canadá, el carguero francés SS Mont-Blanc, cargado con casi 3.000 toneladas de explosivos de alto poder bélico, colisionó a baja velocidad con el buque de relevo noruego SS Imo en el canal estrecho de acceso, desatando la mayor explosión no nuclear provocada por el hombre hasta la era atómica.",
        "La colisión generó chispas que incendiaron bidones de benzol estibados en la cubierta del Mont-Blanc. Pese a los intentos desesperados de la tripulación por abandonar el barco y advertir a la población, el buque derivó en llamas hacia los muelles de la ciudad ante la mirada de cientos de curiosos sin que existieran protocolos portuarios de alerta ni remolcadores equipados para el combate de fuego químico.",
        "Veinte minutos después del choque, la carga de TNT, ácido pícrico y algodón pólvora detonó, borrando del mapa el distrito de Richmond, generando un tsunami de 18 metros y matando a cerca de 2.000 personas. La lección: separación estricta de rutas marítimas, izado obligatorio de bandera de peligro (Banderín Bravo) para buques de explosivos y zonas de fondeo aisladas de centros urbanos."
    ],
    "puntosClave": [
        {"icono": "navigation", "titulo": "Protocolos estrictos de paso y señalización naval", "texto": "Establecer control de tráfico marítimo (VTS) unidireccional y señalización visual indiscutible para buques con mercancías peligrosas."},
        {"icono": "shield-alert", "titulo": "Distancias de seguridad y fondeaderos aislados", "texto": "Prohibir el tránsito o permanencia de naves con explosivos a granel cerca de zonas residenciales, muelles públicos o áreas densamente pobladas."},
        {"icono": "flame", "titulo": "Segregación y estiba técnica de carga peligrosa", "texto": "Evitar la estiba de hidrocarburos altamente volátiles (como benzol) sobre bodegas que contengan altos explosivos sensibles al calor."}
    ],
    "pregunta": "¿Están delimitadas y aisladas las zonas de descarga de sustancias explosivas o inflamables de tus centros logísticos?",
    "fuente": "Fuente: Actas de la Real Comisión de Investigación de la Explosión de Halifax (Wreck Commissioner's Inquiry, Canada, 1917-1918)."
}

# Datos de Winecoff reasignado a #165
WINECOFF_165 = {
    "id": "165",
    "logo": "FOCUS HSE",
    "fecha": "07 DICIEMBRE",
    "fechaPublicacion": "2026-12-07",
    "expediente": "Expediente #165",
    "carpeta": "1946-12-07-incendio-escalera-unica-hotel-winecoff-atlanta",
    "titular": "LA TRAMPA VERTICAL: EL MORTAL INCENDIO DEL HOTEL WINECOFF EN ATLANTA",
    "palabraResaltada": "VÍAS DE EVACUACIÓN",
    "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
    "etiquetaImagen": "Hotel Winecoff (15 pisos), Peachtree Street, Atlanta, Georgia, EE.UU. - 1946",
    "tipoRiesgo": "Protección Contra Incendios (NFPA) / Evacuación y Vías de Escape / Compartimentación",
    "parrafos": [
        "El 7 de diciembre de 1946, en el céntrico Hotel Winecoff de 15 plantas en Atlanta, Georgia, se desató un incendio en el tercer piso que cobró la vida de 119 personas, constituyendo hasta hoy el incendio hotelero más mortífero en la historia de los Estados Unidos.",
        "Aunque el edificio había sido publicitado como 'completamente a prueba de fuego' debido a su sólida estructura de acero y hormigón, el diseño carecía por completo de escaleras de escape exteriores, no contaba con rociadores automáticos ni alarmas acústicas, y disponía de una única escalera central abierta que conectaba todos los pisos.",
        "Al arder un colchón y revestimientos de madera en un pasillo, la escalera abierta funcionó como una chimenea gigante, succionando humo letal y llamas hacia los niveles superiores y bloqueando la única vía de escape de los 300 huéspedes atrapados en sus habitaciones. La tragedia forzó la reescritura total de los códigos de seguridad humana (NFPA 101), exigiendo múltiples escaleras protegidas y puertas cortafuego con cierre automático."
    ],
    "puntosClave": [
        {"icono": "shield-check", "titulo": "Obligatoriedad de escaleras dobles de emergencia", "texto": "Todo edificio ocupado de varios niveles debe contar con al menos dos salidas independientes protegidas y presurizadas contra humo."},
        {"icono": "door-closed", "titulo": "Compartimentación cortafuego con cierre automático", "texto": "Instalar puertas cortafuego con cierrapuertas mecánicos en accesos a escaleras para frenar el efecto chimenea de gases tóxicos."},
        {"icono": "bell", "titulo": "Sistemas de detección temprana y rociadores automáticos", "texto": "Instalación de rociadores automáticos (sprinklers) y sistemas de alarma que alerten inmediatamente a todos los ocupantes antes de que el humo invada los pasillos."}
    ],
    "pregunta": "¿Están las escaleras de emergencia de tus instalaciones libres de obstáculos, con puertas cortafuego operativas y presurizadas?",
    "fuente": "Fuente: Reporte de Investigación de Incendios de la National Fire Protection Association (NFPA) sobre el desastre del Hotel Winecoff (Enero 1947)."
}

# Datos del nuevo caso #166: ABOCOL (08 DICIEMBRE)
ABOCOL_166 = {
    "id": "166",
    "logo": "FOCUS HSE",
    "fecha": "08 DICIEMBRE",
    "fechaPublicacion": "2026-12-08",
    "expediente": "Expediente #166",
    "carpeta": "1977-12-08-explosion-reactor-urea-amoniaco-abocol-cartagena-colombia",
    "titular": "EL REACTOR DE MAMONAL: EXPLOSIÓN EN LA PLANTA DE UREA DE ABOCOL",
    "palabraResaltada": "INTEGRIDAD DE RECIPIENTES",
    "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
    "etiquetaImagen": "Planta de Fertilizantes Abonos Colombianos (ABOCOL), Mamonal, Cartagena, Colombia - 1977",
    "tipoRiesgo": "Seguridad de Procesos (PSM) / Recipientes a Alta Presión / Fluidos Corrosivos y Amoníaco",
    "parrafos": [
        "La noche del 8 de diciembre de 1977, en la planta de fertilizantes de la empresa Abonos Colombianos (ABOCOL) en el complejo industrial de Mamonal en Cartagena, Colombia, una catastrófica explosión en el circuito de síntesis de urea destruyó el edificio de producción, provocando la muerte de 22 trabajadores y la dispersión de una densa nube tóxica de amoníaco que afectó a las comunidades vecinas.",
        "La investigación técnica pericial reveló que el reactor vertical de alta presión, que operaba a más de 150 atmósferas y 190 °C bajo condiciones altamente corrosivas por la presencia de carbamato de amonio, sufrió una falla catastrófica por corrosión intergranular y agrietamiento bajo tensión en su camisa interior de acero inoxidable (liner). El químico corrosivo penetró hasta la gruesa pared de acero al carbono del cuerpo exterior, debilitándolo hasta provocar una fractura frágil súbita sin deformación previa.",
        "Los orificios testigo de detección de fugas (weep holes) se encontraban taponados por residuos secos o no eran inspeccionados metódicamente, impidiendo alertar a los operadores del escape interno del carbamato. La tragedia de ABOCOL marcó un hito en la seguridad industrial de América Latina, impulsando la adopción obligatoria de inspecciones no destructivas avanzadas, el control riguroso de orificios de desahogo y el monitoreo continuo de atmósferas de amoníaco."
    ],
    "puntosClave": [
        {"icono": "shield-check", "titulo": "Inspección y limpieza obligatoria de weep holes", "texto": "Mantener libres y monitorear permanentemente los orificios de desahogo y detección de fugas entre el liner y el cuerpo del reactor."},
        {"icono": "gauge", "titulo": "Ensayos no destructivos (NDT) en recipientes de alta presión", "texto": "Realizar periódicamente pruebas por corrientes de Foucault, ultrasonido y líquidos penetrantes para detectar fisuras por carbamato."},
        {"icono": "wind", "titulo": "Detección perimetral de amoníaco y planes de emergencia", "texto": "Instalar sensores continuos de gases tóxicos acoplados a cortinas de agua y protocolos de evacuación coordinados con el polo industrial."}
    ],
    "pregunta": "¿Verificas que los orificios testigo (weep holes) de tus recipientes con camisa interna estén limpios y libres de obstrucciones?",
    "fuente": "Fuente: Dictámenes Periciales de Seguridad Industrial de la Universidad de Cartagena y Reportes Técnicos sobre el siniestro de ABOCOL Mamonal (Diciembre 1977).",
    "guionReel": (
        "El 8 de diciembre de 1977, en Cartagena, Colombia, una explosión en la planta de fertilizantes ABOCOL mató a 22 operarios y desató una nube tóxica.\n\n"
        "Un reactor gigante fabricaba urea a 150 atmósferas de presión. Adentro, el carbamato de amonio es un químico que corroe el metal como ácido.\n\n"
        "El blindaje interior se rajó y el químico llegó al cuerpo exterior de acero, pudriéndolo en silencio. Los orificios testigo de fuga estaban tapados y nadie vio el peligro.\n\n"
        "El reactor reventó con la fuerza de un misil destruyendo el edificio entero.\n\n"
        "¿La lección de Focus HSE? Revisa los orificios de fuga en reactores revestidos y nunca operes a alta presión sin inspeccionar la corrosión interna. La seguridad está en los detalles."
    ),
    "guionLargo": (
        "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
        "El ocho de diciembre de mil novecientos setenta y siete, en la bahía de Cartagena de Indias, departamento de Bolívar, Colombia, en la zona industrial de Mamonal, la planta petroquímica de la empresa Abonos Colombianos, conocida como ABOCOL, sufrió la peor catástrofe industrial de su historia, investigada por comisiones técnicas y peritos de la Universidad de Cartagena.\n\n"
        "Esa noche, la planta operaba a plena carga en la síntesis de urea para fertilizantes agrícolas. El corazón de la unidad era un reactor vertical de alta presión diseñado con una pared externa de acero estructural y una camisa interna o liner de acero inoxidable especial, indispensable para contener el carbamato de amonio, un compuesto intermedio extremadamente agresivo y corrosivo.\n\n"
        "Con el tiempo y los ciclos térmicos continuos, el revestimiento inoxidable desarrolló microfisuras por corrosión bajo tensión. Los reactores de este tipo cuentan con pequeños orificios de drenaje y detección llamados weep holes en la carcasa externa, diseñados para advertir cualquier filtración incipiente entre ambas paredes.\n\n"
        "Sin embargo, los orificios se encontraban obturados por óxidos y urea cristalizada, sin que existiera un programa preventivo para asegurar su permeabilidad. El fluido hipercorrosivo atacó silenciosamente el acero al carbono exterior a más de ciento cincuenta veces la presión atmosférica.\n\n"
        "El metal debilitado sufrió una fractura frágil fulminante. La liberación de energía pulverizó la estructura de proceso, cobrando la vida de veintidós trabajadores, dejando decenas de heridos y desprendiendo una nube densa y asfixiante de gas amoníaco que obligó a evacuar las zonas fabriles aledañas.\n\n"
        "La tragedia de ABOCOL transformó para siempre los estándares de integridad mecánica de recipientes a presión en América Latina. Un orificio testigo obstruido anula la última advertencia física antes del desastre. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
    ),
    "promptImagen": (
        "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial skyline of the petrochemical fertilizer complex in Mamonal, Cartagena, Colombia, 1977. "
        "Large high-pressure chemical synthesis towers and industrial piping racks surrounded by plumes of vapor and emergency response vehicles with flashing beacons under a dark tropical night sky. "
        "Emergency industrial technicians in vintage hard hats and safety gear inspecting structural steel pipe damage. High realism, atmospheric 35mm film grain, authentic 1970s South American industrial documentary."
    )
}

def main():
    print("Iniciando corrección y reemplazo del Lote 16...")

    # 1. Eliminar carpeta de Monongah si existe
    monongah_dir = os.path.join(ASSETS_DIR, "1907-12-06-explosion-metano-polvo-carbon-fairmont-coal-monongah")
    if os.path.exists(monongah_dir):
        print(f"Eliminando carpeta antigua de Monongah: {monongah_dir}")
        shutil.rmtree(monongah_dir, ignore_errors=True)

    # 2. Actualizar portada de Halifax con #164
    halifax_dir = os.path.join(ASSETS_DIR, HALIFAX_164["carpeta"])
    if os.path.exists(halifax_dir):
        print("Actualizando portada y expedientes de Halifax a #164...")
        crear_portada_pillow(HALIFAX_164, os.path.join(halifax_dir, "portada.png"))
        with open(os.path.join(halifax_dir, "README.md"), "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace("Expediente #165", "Expediente #164")
        with open(os.path.join(halifax_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(txt)
        with open(os.path.join(halifax_dir, "contenido-completo.md"), "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace("Expediente #165", "Expediente #164")
        with open(os.path.join(halifax_dir, "contenido-completo.md"), "w", encoding="utf-8") as f:
            f.write(txt)

    # 3. Actualizar portada de Winecoff con #165
    winecoff_dir = os.path.join(ASSETS_DIR, WINECOFF_165["carpeta"])
    if os.path.exists(winecoff_dir):
        print("Actualizando portada y expedientes de Winecoff a #165...")
        crear_portada_pillow(WINECOFF_165, os.path.join(winecoff_dir, "portada.png"))
        with open(os.path.join(winecoff_dir, "README.md"), "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace("Expediente #166", "Expediente #165")
        with open(os.path.join(winecoff_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(txt)
        with open(os.path.join(winecoff_dir, "contenido-completo.md"), "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace("Expediente #166", "Expediente #165")
        with open(os.path.join(winecoff_dir, "contenido-completo.md"), "w", encoding="utf-8") as f:
            f.write(txt)

    # 4. Generar ABOCOL #166 (audio Kokoro, portadas y dossiers)
    print("\nGenerando expediente #166: ABOCOL Mamonal (08 DICIEMBRE)...")
    abocol_dir = os.path.join(ASSETS_DIR, ABOCOL_166["carpeta"])
    os.makedirs(abocol_dir, exist_ok=True)

    with open(os.path.join(abocol_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(f"# {ABOCOL_166['expediente']} ({ABOCOL_166['fecha']}) — {ABOCOL_166['titular']}\n\n")
        f.write(f"**Tipo de Riesgo:** {ABOCOL_166['tipoRiesgo']}\n\n")
        f.write(f"**Ubicación/Empresa:** {ABOCOL_166['etiquetaImagen']}\n\n")
        f.write(f"## Resumen Técnico\n\n")
        for p in ABOCOL_166["parrafos"]:
            f.write(f"{p}\n\n")
        f.write(f"## Lecciones Preventivas HSE\n\n")
        for punto in ABOCOL_166["puntosClave"]:
            f.write(f"- **{punto['titulo']}:** {punto['texto']}\n")
        f.write(f"\n*{ABOCOL_166['fuente']}*\n")

    with open(os.path.join(abocol_dir, "contenido-completo.md"), "w", encoding="utf-8") as f:
        f.write(f"# Dossier Técnico: {ABOCOL_166['expediente']} ({ABOCOL_166['fechaPublicacion']})\n\n")
        f.write(f"# {ABOCOL_166['titular']}\n\n")
        f.write(f"**Instalación:** {ABOCOL_166['etiquetaImagen']}\n")
        f.write(f"**Disciplina:** {ABOCOL_166['tipoRiesgo']}\n")
        f.write(f"**Concepto Clave:** {ABOCOL_166['palabraResaltada']}\n\n")
        f.write(f"## 1. Análisis Causal y Contexto del Accidente\n\n")
        for p in ABOCOL_166["parrafos"]:
            f.write(f"{p}\n\n")
        f.write(f"## 2. Lecciones Críticas para Prevención de Riesgos (HSE)\n\n")
        for punto in ABOCOL_166["puntosClave"]:
            f.write(f"### 2.{ABOCOL_166['puntosClave'].index(punto)+1}. {punto['titulo']}\n")
            f.write(f"{punto['texto']}\n\n")
        f.write(f"## 3. Guion Narrativo Documental (Audio Completo)\n\n{ABOCOL_166['guionLargo']}\n\n")
        f.write(f"## 4. Guion para Video Corto (Reels / TikTok / Shorts)\n\n```text\n{ABOCOL_166['guionReel']}\n```\n\n")
        f.write(f"## 5. Prompt de Generación de Imagen (Gemini Imagen 3)\n\n```text\n{ABOCOL_166['promptImagen']}\n```\n\n")
        f.write(f"## 6. Referencias Técnicas y Normativas\n\n{ABOCOL_166['fuente']}\n")

    with open(os.path.join(abocol_dir, "guion-reel.txt"), "w", encoding="utf-8") as f:
        f.write(ABOCOL_166["guionReel"])

    with open(os.path.join(abocol_dir, "prompt-portada.txt"), "w", encoding="utf-8") as f:
        f.write(ABOCOL_166["promptImagen"])

    crear_portada_pillow(ABOCOL_166, os.path.join(abocol_dir, "portada.png"))
    print("  ✓ Portada generada para ABOCOL")

    # Sintetizar audio con Kokoro
    print("  🎙️ Sintetizando audio de ABOCOL con Kokoro...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    samples, sample_rate = kokoro.create(
        ABOCOL_166["guionLargo"],
        voice=KOKORO_VOICE,
        speed=KOKORO_SPEED,
        lang=KOKORO_LANG
    )

    raw_wav_path = os.path.join(abocol_dir, "historia_temp.wav")
    final_m4a_path = os.path.join(abocol_dir, "historia.m4a")
    sf.write(raw_wav_path, samples, sample_rate)

    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav_path,
        "-c:a", "aac", "-b:a", "128k", "-ar", "24000",
        final_m4a_path
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)

    if os.path.exists(raw_wav_path):
        os.remove(raw_wav_path)

    probe_res = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", final_m4a_path
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    duracion_segundos = float(probe_res.stdout.strip()) if probe_res.stdout.strip() else (len(samples) / sample_rate)
    ABOCOL_166["duracionAudio"] = format_duration(duracion_segundos)
    print(f"  ✓ Audio listo: {final_m4a_path} ({ABOCOL_166['duracionAudio']})")

    # 5. Actualizar src_dev/index.html
    print(f"\nActualizando {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    start_tag = "const historias = ["
    start_idx = html.find(start_tag)
    end_idx = html.find("];", start_idx)

    # Obtenemos los objetos JS parseados desde node para reconstruir limpiamente
    parse_script = f"""
    const fs = require('fs');
    const content = fs.readFileSync('{SRC_DEV_INDEX_PATH.replace(os.sep, '/')}', 'utf8');
    const startIdx = content.indexOf('{start_tag}');
    const endIdx = content.indexOf('];', startIdx);
    const scriptStr = content.substring(startIdx, endIdx + 2) + '; return historias;';
    const historias = new Function(scriptStr)();
    console.log(JSON.stringify(historias));
    """
    node_res = subprocess.run(["node", "-e", parse_script], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    historias = json.loads(node_res.stdout)

    # Filtrar Monongah (id 164 viejo con carpeta de Monongah)
    nuevas_historias = []
    for h in historias:
        if "monongah" in h.get("carpetaAssets", ""):
            continue
        elif "halifax" in h.get("carpetaAssets", ""):
            h["id"] = "164"
            h["expediente"] = "Expediente #164"
            h["fecha"] = "06 DICIEMBRE"
            h["fechaPublicacion"] = "2026-12-06"
            nuevas_historias.append(h)
        elif "winecoff" in h.get("carpetaAssets", ""):
            h["id"] = "165"
            h["expediente"] = "Expediente #165"
            h["fecha"] = "07 DICIEMBRE"
            h["fechaPublicacion"] = "2026-12-07"
            nuevas_historias.append(h)
            # Insertar ABOCOL justo después de Winecoff
            abocol_obj = {
                "id": "166",
                "logo": ABOCOL_166["logo"],
                "fecha": ABOCOL_166["fecha"],
                "fechaPublicacion": ABOCOL_166["fechaPublicacion"],
                "expediente": ABOCOL_166["expediente"],
                "carpetaAssets": f"assets/efemerides/{ABOCOL_166['carpeta']}/",
                "titular": ABOCOL_166["titular"],
                "palabraResaltada": ABOCOL_166["palabraResaltada"],
                "subtitulo": ABOCOL_166["subtitulo"],
                "imagen": "portada.png",
                "etiquetaImagen": ABOCOL_166["etiquetaImagen"],
                "tipoRiesgo": ABOCOL_166["tipoRiesgo"],
                "duracionAudio": ABOCOL_166["duracionAudio"],
                "parrafos": ABOCOL_166["parrafos"],
                "puntosClave": ABOCOL_166["puntosClave"],
                "pregunta": ABOCOL_166["pregunta"],
                "fuente": ABOCOL_166["fuente"]
            }
            nuevas_historias.append(abocol_obj)
        else:
            nuevas_historias.append(h)

    # Reensamblar array
    js_items = []
    for h in nuevas_historias:
        js_str = json.dumps(h, ensure_ascii=False, indent=8)
        js_str = "      " + js_str.replace("\n", "\n      ")
        js_items.append(js_str)

    nuevo_array = "\n" + ",\n".join(js_items) + "\n    "
    nuevo_html = html[:start_idx + len(start_tag)] + nuevo_array + html[end_idx:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(nuevo_html)
    print("✓ src_dev/index.html actualizado y ordenado sin huecos.")

    # 6. Compilar protegido para producción
    print("\nEjecutando build_protected.js...")
    subprocess.run(["node", BUILD_PROTECTED_PATH], cwd=BASE_DIR, check=True)

    # 7. Git commit y push
    print("\n🚀 Publicando corrección en GitHub Pages...")
    subprocess.run(["git", "add", "-A"], cwd=BASE_DIR, check=True)
    commit_msg = "fix: Corregir Lote 16 cubriendo 6 DIC (Halifax), 7 DIC (Winecoff) y 8 DIC (ABOCOL Mamonal) sin fechas duplicadas"
    subprocess.run(["git", "commit", "-m", commit_msg], cwd=BASE_DIR, check=True)
    subprocess.run(["git", "push", "origin", "main"], cwd=BASE_DIR, check=True)

    print("\n🎉 ¡Corrección completada y desplegada exitosamente a GitHub Pages!\n")

if __name__ == "__main__":
    main()
