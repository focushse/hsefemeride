# -*- coding: utf-8 -*-
"""
Reparación exacta y perfecta de historias_2027 en src_dev/index.html.
Restaura 2027-020 intacto y ensambla 2027-021 a 2027-031 con formato limpio.
"""

import json
import subprocess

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

SRC_DEV = "src_dev/index.html"
with open(SRC_DEV, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Encontrar exactamente el inicio de 2027-020
pos_20 = html.find('"id": "2027-020"')
pos_20_start = html.rfind('{\n', 0, pos_20)

# 2. Encontrar el inicio de 2027-032
pos_32 = html.find('"id": "2027-032"')
pos_32_start = html.rfind('{\n', 0, pos_32)

print(f"Reemplazando desde 2027-020 (idx {pos_20_start}) hasta 2027-032 (idx {pos_32_start})")

# 3. Construir el objeto 2027-020 completo y válido
obj_20 = {
    "id": "2027-020",
    "logo": "FOCUS HSE",
    "fecha": "20 ENERO",
    "fechaPublicacion": "2027-01-20",
    "expediente": "Expediente #020 (2027)",
    "carpetaAssets": "assets/efemerides/1993-01-20-fuga-amoniaco-sala-maquinas-interbake-foods-richmond-virginia/",
    "titular": "NIEBLA QUÍMICA: LA FUGA DE AMONÍACO EN INTERBAKE FOODS",
    "palabraResaltada": "GESTIÓN DE SEGURIDAD DE PROCESOS (PSM) EN AMONÍACO",
    "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
    "imagen": "portada.png",
    "etiquetaImagen": "Fábrica de Alimentos Interbake Foods, Richmond, Virginia, EE. UU. - 1993",
    "tipoRiesgo": "Refrigeración Industrial con Amoníaco Anhidro / Fugas Tóxicas / Ventilación y Alivio en Espacios Confinados",
    "duracionAudio": "2:23",
    "parrafos": [
        "El 20 de enero de 1993, en la planta de manufactura de galletas de la compañía Interbake Foods en Richmond, Virginia, Estados Unidos, la rotura violenta de una válvula en el sistema central de refrigeración industrial liberó más de 1.800 kg de amoníaco anhidro líquido y gaseoso, intoxicando a decenas de trabajadores y obligando a evacuar de urgencia a cientos de vecinos de barrios linderos.",
        "La investigación de la Administración de Seguridad y Salud Ocupacional (OSHA) y de la Agencia de Protección Ambiental (EPA) reveló que durante trabajos de intervención en un compresor de tornillo no se realizó un aislamiento positivo ni se verificó la ausencia de presión residual en el circuito. La válvula cedió por fatiga y corrosión bajo aislamiento (CUI), proyectando un chorro denso de gas corrosivo que llenó la sala de máquinas en segundos.",
        "La sala de refrigeración carecía de un sistema de ventilación de emergencia accionado por detectores automáticos y no contaba con salidas de escape independientes directas al exterior, atrapando temporalmente a dos técnicos mecánicos. El incidente fue un caso testigo que impulsó la aplicación obligatoria y estricta de la norma OSHA de Gestión de Seguridad de Procesos (PSM - 29 CFR 1910.119) y las guías del Instituto Internacional de Refrigeración con Amoníaco (IIAR)."
    ],
    "puntosClave": [
        {"icono": "shield-check", "titulo": "Aislamiento positivo y purga verificada de amoníaco", "texto": "Instalar bridas ciegas y verificar despresurización total y neutralización química antes de abrir cualquier sección de un circuito de amoníaco."},
        {"icono": "wind", "titulo": "Ventilación de emergencia en salas de refrigeración", "texto": "Disponer de extractores de alta capacidad que arranquen automáticamente ante niveles de amoníaco superiores a 25 ppm según estándar IIAR 2."},
        {"icono": "door-open", "titulo": "Salidas de emergencia directas con apertura antipánico", "texto": "Garantizar al menos dos vías de escape hacia el exterior sin pasar por zonas transitadas por tuberías presurizadas de refrigerante."}
    ],
    "pregunta": "¿Cuentan tus salas de compresores de amoníaco con detectores continuos calibrados que activen automáticamente la ventilación de emergencia y corten las bombas?",
    "fuente": "U.S. Occupational Safety and Health Administration (OSHA) and EPA Region III Chemical Emergency Preparedness Incident Report: Interbake Foods Ammonia Release (January 1993)"
}

bloques = [json.dumps(obj_20, ensure_ascii=False, indent=8)]

# 4. Agregar 2027-021 al 2027-031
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
        "duracionAudio": duraciones.get(c["id"], "2:35"),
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
    bloques.append(json.dumps(obj, ensure_ascii=False, indent=8))

# Ensamblamos con indentación de 6 espacios para el array
bloques_indent = ["      " + b for b in bloques]
nuevo_bloque_js = ",\n".join(bloques_indent) + ",\n"

new_html = html[:pos_20_start] + nuevo_bloque_js + html[pos_32_start:]

with open(SRC_DEV, "w", encoding="utf-8") as f:
    f.write(new_html)

print("✓ src_dev/index.html reescrito limpiamente.")

# Validación de sintaxis con Node.js
scriptStartTag = '<script>'
scriptEndTag = '</script>'
s_idx = new_html.rfind(scriptStartTag)
e_idx = new_html.rfind(scriptEndTag)
jsCode = new_html[s_idx + len(scriptStartTag):e_idx]

with open("temp_test.js", "w", encoding="utf-8") as f:
    f.write(jsCode)

res = subprocess.run(["node", "-c", "temp_test.js"], capture_output=True, text=True)
if res.returncode == 0:
    print("🎉 ¡Sintaxis de JavaScript 100% VÁLIDA (Node exit code 0)!")
else:
    print("❌ Error de sintaxis en temp_test.js:\n", res.stderr)
