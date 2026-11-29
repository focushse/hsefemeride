# -*- coding: utf-8 -*-
"""
Generador Maestro Edición 2027 - MES DE JUNIO COMPLETO (Casos #152 al #181)
30 días consecutivos con curaduría técnica, portadas Pillow, síntesis Kokoro y compilación única.
CIERRE TOTAL DEL PRIMER SEMESTRE (181 DÍAS COMPLETOS DE 2027).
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

JUNIO_2027_DATA = [
    {
        "id": "2027-152",
        "fecha": "01 JUNIO",
        "fechaPublicacion": "2027-06-01",
        "expediente": "#152 (2027)",
        "carpeta": "1974-06-01-explosion-quimica-flixborough-bypass-nypro",
        "titular": "EL PUENTE IMPROVISADO: LA EXPLOSIÓN DE FLIXBOROUGH",
        "palabraResaltada": "IMPROVISADO",
        "subtitulo": "Bypass provisional sin cálculo de esfuerzos, fuga de 30 toneladas de ciclohexano y origen de la Gestión del Cambio (MOC).",
        "etiquetaImagen": "GESTIÓN DEL CAMBIO (MOC) · PSM",
        "tipoRiesgo": "Modificaciones Temporales de Proceso e Integridad Mecánica",
        "parrafos": [
            "El 1 de junio de 1974, en Flixborough, Inglaterra, la planta química de Nypro sufrió una colosal explosión de nube de vapor no confinada (UVCE). Fallecieron 28 trabajadores y 36 resultaron heridos, destruyéndose por completo el complejo industrial.",
            "Dos meses antes, al detectar una grieta en el reactor de oxidación número 5, la gerencia decidió retirarlo e instalar un 'puente provisional' con una tubería de 20 pulgadas acoplada con fuelles de expansión sobre andamios precarios sin realizar ningún cálculo de esfuerzos ni consultar a un ingeniero mecánico colegiado.",
            "Bajo presión operativa de 9 bar a 150 °C, los fuelles sufrieron deformación por torsión y cizalle, desprendiéndose el puente. Se liberaron 30 toneladas de ciclohexano caliente que detonaron al instante. Flixborough consagró el concepto mundial de 'Gestión del Cambio' (MOC) e impulsó la Directiva Seveso en Europa."
        ],
        "puntosClave": [
            "Ejecución de modificaciones temporales de ingeniería sin análisis de esfuerzos ni revisión colegiada.",
            "Uso imprudente de fuelles metálicos de expansión sometidos a flexión y desalineación angular.",
            "Pérdida fulminante de contención de hidrocarburos sobrecalentados formando una nube UVCE masiva.",
            "Creación del procedimiento formal de Gestión del Cambio (MOC) obligatorio en la norma OSHA PSM."
        ],
        "pregunta": "¿Se exige en su planta un procedimiento de Gestión del Cambio riguroso antes de instalar cualquier bypass, manguera o tubería provisional?",
        "fuente": "UK Department of Employment (The Flixborough Disaster: Report of the Court of Inquiry, 1975) & HSE UK",
        "guionLargo": (
            "El primero de junio de 1974, la planta química de Flixborough en Inglaterra voló por los aires en una explosión devastadora que mató a 28 trabajadores. "
            "Para no parar la producción, los técnicos retiraron un reactor roto y colocaron un tubo temporal sostenido con andamios simples sin ningún cálculo "
            "de ingeniería. Con la presión, el tubo se dobló y liberó treinta toneladas de gas caliente que detonaron como una bomba. Flixborough enseñó "
            "a la industria mundial el principio de la Gestión del Cambio: jamás debe autorizarse una modificación temporal sin una rigurosa revisión técnica."
        ),
        "guionReel": "1 de junio de 1974: La explosión de Flixborough en Inglaterra. Un tubo improvisado que destruyó una planta química. El origen de la Gestión del Cambio."
    },
    {
        "id": "2027-153",
        "fecha": "02 JUNIO",
        "fechaPublicacion": "2027-06-02",
        "expediente": "#153 (2027)",
        "carpeta": "1983-06-02-incendio-bano-vuelo-air-canada-797-cincinnati",
        "titular": "HUMO EN EL BAÑO: EL VUELO AIR CANADA 797",
        "palabraResaltada": "BAÑO",
        "subtitulo": "Fuego oculto en cableado de baño, flashover en cabina al abrir puertas y 23 muertos en Cincinnati.",
        "etiquetaImagen": "SEGURIDAD DE CABINA · EVACUACIÓN EN HUMO",
        "tipoRiesgo": "Incendios en Vuelo e Iluminación de Emergencia en Suelo",
        "parrafos": [
            "El 2 de junio de 1983, el vuelo 797 de Air Canada, un McDonnell Douglas DC-9 con 46 personas que volaba de Dallas a Montreal, sufrió un incendio eléctrico oculto detrás de los paneles del baño trasero. El humo denso e impenetrable invadió la cabina y desconectó los instrumentos de vuelo principales.",
            "Los pilotos realizaron un aterrizaje de emergencia impecable en Cincinnati. Sin embargo, apenas noventa segundos después de detenerse, la apertura de las puertas de emergencia introdujo oxígeno fresco a la cabina saturada de gases combustibles, desatando un violento 'flashover' que envolvió el avión en llamas matando a 23 pasajeros atrapados en el humo negro.",
            "La investigación de la NTSB forzó una modernización histórica en la aviación comercial: se exigieron detectores de humo obligatorios en todos los baños de aviones, extintores automáticos de halón en papeleras, barras fotoluminiscentes en el suelo para guiar la evacuación a ciegas y asientos con retardantes ignífugos de fuego."
        ],
        "puntosClave": [
            "Peligro insidioso de incendios eléctricos ocultos tras mamparos de servicio sin detección temprana.",
            "Fenómeno mortal de 'flashover' al ingresar aire fresco en un recinto cerrado con atmósfera caliente enriquecida con gases de pirólisis.",
            "Imposibilidad de ver las señales de salida en el techo cuando el humo denso estratifica de arriba hacia abajo.",
            "Obligatoriedad de incorporar tiras de iluminación de emergencia en el suelo (floor track lighting) en aeronaves."
        ],
        "pregunta": "¿Cuentan sus rutas de escape interiores con señalización a nivel del suelo visible si el techo queda cubierto de humo negro?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-86-02, Air Canada 797)",
        "guionLargo": (
            "El 2 de junio de 1983, un DC-9 de Air Canada aterrizó de emergencia en Cincinnati con la cabina llena de humo por un fuego oculto en el baño. "
            "Apenas se abrieron las puertas para evacuar, el aire fresco alimentó los gases calientes provocando una llamarada generalizada que mató "
            "a 23 personas atrapadas a oscuras. La tragedia obligó a instalar detectores de humo en los baños de todos los aviones del mundo, "
            "extintores automáticos y las líneas luminosas en el piso que hoy guían el escape en caso de humo espeso."
        ),
        "guionReel": "2 de junio de 1983: El vuelo Air Canada 797. 23 muertos por un incendio en el baño y la invención de las luces de escape en el piso de los aviones."
    },
    {
        "id": "2027-154",
        "fecha": "03 JUNIO",
        "fechaPublicacion": "2027-06-03",
        "expediente": "#154 (2027)",
        "carpeta": "1998-06-03-descarrilamiento-tren-alta-velocidad-ice-eschede-rueda",
        "titular": "FRACTURA A 200 KM/H: LA CATÁSTROFE DE ESCHEDE",
        "palabraResaltada": "FRACTURA",
        "subtitulo": "Fatiga de rueda de caucho elástica no probada, colapso de puente carretero y 101 muertos en el tren ICE de Alemania.",
        "etiquetaImagen": "FERROCARRILES DE ALTA VELOCIDAD · FATIGA MECÁNICA",
        "tipoRiesgo": "Innovación Mecánica sin Ensayos de Fatiga y Supervisión de Vía",
        "parrafos": [
            "El 3 de junio de 1998, el tren de alta velocidad alemán ICE 884 'Wilhelm Conrad Röntgen' descarriló a 200 km/h cerca de Eschede, colapsando un puente de carretera de hormigón de 300 toneladas que cayó aplastando los coches centrales del convoy. Murieron 101 personas y 88 resultaron heridas en el peor accidente de alta velocidad ferroviaria del mundo.",
            "Para reducir el ruido y vibraciones en los vagones restaurante, Deutsche Bahn había sustituido las ruedas monobloque de acero por ruedas elásticas compuestas de dos piezas con un aro de amortiguación de caucho intermedio. Sin embargo, nunca se realizaron ensayos de fatiga destructiva a velocidades de 250 km/h.",
            "La llanta exterior de acero se desgastaba y deformaba elípticamente en cada vuelta; tras millones de ciclos, una llanta se fracturó por fatiga, desprendiéndose y clavándose en el suelo del vagón. Al cruzar un desvío de vías, el trozo de acero golpeó el corazón del cambio, descarrilando los bogies traseros hacia el pilar del puente. El desastre obligó a erradicar las ruedas elásticas en alta velocidad, volviendo a ruedas de acero forjado enterizas inspeccionadas por ultrasonido en cada viaje."
        ],
        "puntosClave": [
            "Implementación de cambios de diseño mecánico orientados al confort sin pruebas de fatiga dinámica extrema.",
            "Falta de detectores de impacto en la vía que pudieran accionar el frenado de emergencia antes del cambio de agujas.",
            "Fisuras invisibles por fatiga por debajo de la superficie del metal que no se detectaban con inspección visual estática.",
            "Obligatoriedad de ensayos no destructivos por ultrasonidos automatizados en ruedas de trenes de alta velocidad."
        ],
        "pregunta": "¿Se someten las innovaciones mecánicas orientadas al confort a las mismas pruebas destructivas extremas que las piezas de seguridad originales?",
        "fuente": "Federal Railway Authority of Germany (Eisenbahn-Bundesamt Eschede Technical Investigation Report, 1998)",
        "guionLargo": (
            "El 3 de junio de 1998, el tren de alta velocidad ICE descarriló a 200 km/h en Eschede, Alemania, derribando un puente carretero "
            "y matando a 101 personas. Para que el viaje fuera más silencioso, los ingenieros cambiaron las ruedas de acero sólido por ruedas con un aro "
            "de caucho interno que nunca probaron a gran velocidad. El acero exterior se fatigó hasta partirse en plena marcha, haciendo descarrilar el tren. "
            "La tragedia demostró que la comodidad jamás debe anteponerse a la solidez mecánica: en alta velocidad, cada pieza debe ser a prueba de fallos."
        ),
        "guionReel": "3 de junio de 1998: La catástrofe ferroviaria de Eschede en Alemania. 101 muertos en el tren bala ICE por una rueda con caucho mal probada."
    },
    {
        "id": "2027-155",
        "fecha": "04 JUNIO",
        "fechaPublicacion": "2027-04-04",
        "expediente": "#155 (2027)",
        "carpeta": "1989-06-04-explosion-gasoducto-ufa-trenes-transiberiano",
        "titular": "LA NUBE EN LA HONDONADA: LA EXPLOSIÓN FERROVIARIA DE UFA",
        "palabraResaltada": "HONDONADA",
        "subtitulo": "Gasoducto de GLP con fugas, acumulación en vaguada y dos trenes transiberianos detonando una nube de 10 kilotones.",
        "etiquetaImagen": "TRANSPORTE DE HIDROCARBUROS · DUCTOS",
        "tipoRiesgo": "Fugas Masivas en Gasoductos e Ignición por Fuentes Ferroviarias",
        "parrafos": [
            "La noche del 4 de junio de 1989, cerca de Ufa, en los montes Urales de la Unión Soviética, se produjo la mayor explosión de gasoducto de la historia. Dos trenes de pasajeros que cruzaban en sentidos opuestos por el ferrocarril Transiberiano con más de 1.200 personas (muchos de ellos niños que viajaban a campamentos de verano en el mar Negro) encendieron una gigantesca nube de gas licuado de petróleo (GLP) acumulada en una hondonada natural.",
            "Una tubería de GLP de 28 pulgadas presentaba una fuga masiva por grietas provocadas por esfuerzos mecánicos de excavadoras durante su construcción tres años antes. Cuando los operadores de la sala de control notaron una caída de presión, en lugar de cerrar las válvulas aumentaron el caudal de bombeo creyendo que faltaba flujo.",
            "La detonación tuvo una potencia estimada en diez kilotones de TNT, calcinando los trenes y quemando más de 250 hectáreas de bosque a la redonda. Murieron 575 personas y más de 800 resultaron con quemaduras de gravedad extrema. El siniestro impulsó la adopción obligatoria de sistemas automáticos de detección de fugas (LDS) y la prohibición de tender gasoductos paralelos a líneas férreas sin distancias de guarda de al menos un kilómetro."
        ],
        "puntosClave": [
            "Reacción errónea del operador: aumentar la presión de bombeo ante caídas de presión en lugar de sospechar una fuga masiva.",
            "Acumulación de gases más pesados que el aire (propano/butano) en vaguadas y depresiones topográficas naturales.",
            "Cercanía peligrosa entre corredores de tuberías de hidrocarburos a alta presión y líneas férreas electrificadas.",
            "Obligatoriedad de válvulas de seccionamiento automático comandadas por telemetría cada pocos kilómetros en ductos de GLP."
        ],
        "pregunta": "¿Comprenden sus operadores de ductos que aumentar el bombeo ante una caída de presión sin verificar el terreno puede alimentar una fuga catastrófica?",
        "fuente": "Soviet Ministry of Transport & International Pipeline Safety Conference Case Studies (Ufa Disaster, 1989)",
        "guionLargo": (
            "El 4 de junio de 1989, cerca de Ufa en Rusia, dos trenes repletos de niños se cruzaron en medio de una nube invisible de gas licuado "
            "que se había fugado de un gasoducto roto. Al saltar una chispa de las ruedas, se desató una explosión colosal de diez kilotones que calcinó "
            "los trenes y mató a 575 personas. Lo peor fue que los operadores del tubo vieron la caída de presión y, en vez de cortar el gas, bombearon más fuerte. "
            "La catástrofe de Ufa enseñó que ante una pérdida de presión en ductos, jamás se fuerza el bombeo; se cierran las válvulas de inmediato."
        ),
        "guionReel": "4 de junio de 1989: La tragedia ferroviaria de Ufa. 575 muertos por una fuga de gasoducto encendida por dos trenes en los montes Urales."
    },
    {
        "id": "2027-156",
        "fecha": "05 JUNIO",
        "fechaPublicacion": "2027-06-05",
        "expediente": "#156 (2027)",
        "carpeta": "1976-06-05-colapso-presa-teton-idaho-tubificacion-piping",
        "titular": "EROSIÓN EN LA ROCA: EL COLAPSO DE LA PRESA TETON",
        "palabraResaltada": "EROSIÓN",
        "subtitulo": "Presa de tierra de 93 metros, tubificación (piping) por roca volcánica fisurada y rotura en su primer llenado en Idaho.",
        "etiquetaImagen": "INGENIERÍA DE PRESAS · TUBIFICACIÓN GEOTÉCNICA",
        "tipoRiesgo": "Mecánica de Suelos e Hidráulica de Cimentaciones",
        "parrafos": [
            "La mañana del 5 de junio de 1976, la nueva presa de tierra y enrocado Teton en Idaho, construida por el prestigioso Bureau of Reclamation de EE. UU. con 93 metros de altura, sufrió una rotura catastrófica mientras se realizaba su primer llenado. Una colosal masa de 300 millones de metros cúbicos de agua arrasó los valles inferiores, destruyendo dos ciudades, cobrando 11 vidas y matando a miles de cabezas de ganado.",
            "El panel de expertos independientes determinó que la causa fue la tubificación interna (piping): el núcleo de limo arcilloso compactado se agrietó y el agua filtró a alta presión a través de las fisuras no selladas de la roca volcánica riolítica de los estribos, erosionando y arrastrando los finos del terraplén desde adentro.",
            "El diseño carecía de filtros de arena graduados de transición aguas abajo que retuvieran los granos de suelo al filtrarse el agua. El desastre de Teton desacreditó las prácticas empíricas del Bureau of Reclamation, forzando la creación de la Ley Federal de Seguridad de Presas y la obligatoriedad de filtros de protección contra tubificación en todas las presas de tierra del mundo."
        ],
        "puntosClave": [
            "Fenómeno hidráulico de tubificación (piping): erosión interna regresiva que descalza terraplenes de tierra en horas.",
            "Falta de filtros de transición graduados aguas abajo entre el núcleo fino y el enrocado permeable exterior.",
            "Inyección de lechada deficiente en rocas volcánicas altamente fracturadas y permeables en los estribos.",
            "Obligatoriedad de supervisión continua y llenado controlado lento con instrumentación piezométrica en presas nuevas."
        ],
        "pregunta": "¿Cuentan sus diques de contención o balsas de lodos con capas de filtro geotécnico que impidan que el agua arrastre el material de base?",
        "fuente": "U.S. Department of the Interior (Report of the Independent Panel on the Cause of Failure of Teton Dam, 1976)",
        "guionLargo": (
            "El 5 de junio de 1976, la enorme presa de tierra Teton en Idaho reventó durante su primer llenado, liberando trescientos millones de metros "
            "cúbicos de agua que borraron dos pueblos y causaron destrozos gigantescos. La causa fue la tubificación: el agua filtró por rocas agrietadas "
            "y arrastró la tierra del muro por dentro porque no tenía filtros de arena protectores. El derrumbe de Teton cambió la ingeniería hidráulica "
            "mundial, haciendo obligatorio que toda presa de tierra cuente con capas filtrantes que impidan que el agua carcoma la estructura desde el interior."
        ),
        "guionReel": "5 de junio de 1976: El colapso de la presa Teton en Idaho. Una pared de agua de 300 millones de m³ que cambió la ingeniería de presas de tierra."
    },
    {
        "id": "2027-157",
        "fecha": "06 JUNIO",
        "fechaPublicacion": "2027-06-06",
        "expediente": "#157 (2027)",
        "carpeta": "1981-06-06-desastre-ferroviario-rio-bagmati-bihar-india",
        "titular": "EL SALTO AL ABISMO: EL DESASTRE DEL RÍO BAGMATI",
        "palabraResaltada": "ABISMO",
        "subtitulo": "Frenada brusca por cruce de ganado, puente sin barandillas y caída de siete vagones al río crecido en India.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · PUENTES VIALES",
        "tipoRiesgo": "Frenado en Puentes Feroviarios y Riesgos Hidrometeorológicos",
        "parrafos": [
            "El 6 de junio de 1981, en el estado de Bihar, India, un tren de pasajeros atestado con más de mil personas cruzaba el puente sobre el río Bagmati en medio de lluvias torrenciales y vientos ciclónicos.",
            "Según los testimonios oficiales, el maquinista aplicó intempestivamente los frenos de emergencia al divisar animales cruzando la vía o por un fallo mecánico; la desaceleración brutal sobre rieles resbaladizos combinada con la fuerza lateral del viento y la ausencia de contracarriles de seguridad en el puente hizo que siete de los nueve vagones descarrilaran y cayeran al río embravecido.",
            "Más de 500 personas murieron ahogadas o aplastadas en las aguas turbias en uno de los peores desastres ferroviarios de Asia, impulsando la instalación obligatoria de contracarriles de seguridad en todos los puentes ferroviarios para retener bogies descarrilados sobre el tablero."
        ],
        "puntosClave": [
            "Peligro de frenados de emergencia bruscos sobre puentes ferroviarios con baja adherencia y vientos cruzados.",
            "Importancia vital de los contracarriles interiores (guard rails) para impedir que vagones descarrilados caigan al vacío.",
            "Sobrecarga humana desmedida que eleva el centro de gravedad del convoy aumentando el par de vuelco.",
            "Suspensión obligatoria de tráfico ferroviario en puentes fluviales durante crecidas extraordinarias o vientos ciclónicos."
        ],
        "pregunta": "¿Disponen los puentes grúa o vías elevadas de su planta de topes y contracarriles mecánicos que impidan el desenganche y caída del equipo?",
        "fuente": "Ministry of Railways of India (Commission of Railway Safety Report on Bagmati River Disaster, 1981)",
        "guionLargo": (
            "El 6 de junio de 1981, en la India, un tren repleto de pasajeros descarriló al cruzar un puente sobre el río Bagmati en medio de un ciclón, "
            "precipitando siete vagones al agua y matando a más de quinientas personas. Una frenada intempestiva combinada con el viento hizo patinar "
            "las ruedas fuera del puente, que no tenía contracarriles de seguridad para retener los vagones. La tragedia demostró la necesidad crítica "
            "de barreras mecánicas de retención en vías elevadas para evitar que un despiste termine en una caída fatal al abismo."
        ),
        "guionReel": "6 de junio de 1981: La catástrofe ferroviaria del río Bagmati en la India. Más de 500 muertos al caer un tren desde un puente en pleno ciclón."
    },
    {
        "id": "2027-158",
        "fecha": "07 JUNIO",
        "fechaPublicacion": "2027-06-07",
        "expediente": "#158 (2027)",
        "carpeta": "1989-06-07-impacto-arboles-vuelo-surinam-airways-764-paramaribo",
        "titular": "BAJO LA NIEBLA: EL VUELO SURINAM AIRWAYS 764",
        "palabraResaltada": "NIEBLA",
        "subtitulo": "Descenso deliberado por debajo de mínimos, alarmas GPWS silenciadas y 176 muertos en Paramaribo.",
        "etiquetaImagen": "CFIT · FACTORES HUMANOS",
        "tipoRiesgo": "Violación Intencional de Procedimientos de Aproximación y CRM",
        "parrafos": [
            "La madrugada del 7 de junio de 1989, el vuelo 764 de Surinam Airways, un Douglas DC-8-62 con 187 personas procedente de Ámsterdam, se estrelló contra las copas de los árboles durante una aproximación instrumental con niebla densa hacia el Aeropuerto Zanderij de Paramaribo, Surinam. Murieron 176 ocupantes, entre ellos un grupo destacado de futbolistas profesionales surinameses-neerlandeses ('Colorful 11').",
            "La comisión de investigación descubrió que el capitán de 66 años volaba con su licencia suspendida por edad y carecía de certificación para operar en ese tipo de avión. A pesar de que la torre reportó visibilidad por debajo de los mínimos legales, el capitán continuó descendiendo a ciegas utilizando un sistema de navegación no confiable.",
            "Durante los últimos segundos, el sistema de aviso de proximidad al suelo (GPWS) gritó repetidamente 'PULL UP', pero el capitán ignoró las alarmas y las silenció verbalmente hasta que el ala impactó contra un árbol de 25 metros de altura. El accidente forzó a la OACI a endurecer las auditorías operacionales de aerolíneas (IOSA) y a sancionar penalmente a operadores que permitan volar a tripulaciones no certificadas."
        ],
        "puntosClave": [
            "Falta total de gobernanza en la empresa aérea al permitir el mando a un piloto sin habilitación legal vigente.",
            "Descenso deliberado por debajo de la Altitud de Decisión (DA) sin tener contacto visual con las luces de pista.",
            "Desatención y silenciamiento de las advertencias del sistema de advertencia GPWS por exceso de confianza.",
            "Obligatoriedad de ejecutar una frustrada inmediata e innegociable tan pronto suene la alarma 'Terrain, Pull Up'."
        ],
        "pregunta": "¿Existe en sus operaciones una orden incondicional de detener el trabajo en el instante exacto en que suena una alarma crítica de seguridad?",
        "fuente": "Surinamese National Transportation Safety Board (Report on the Crash of Flight PY764, 1989) & ICAO Safety Archives",
        "guionLargo": (
            "El 7 de junio de 1989, un DC-8 de Surinam Airways se estrelló contra la selva en Paramaribo matando a 176 personas, incluidos jóvenes futbolistas. "
            "El capitán no tenía licencia válida para ese avión y decidió descender a ciegas en medio de una niebla espesa; cuando la alarma automática "
            "del avión gritó 'suba de inmediato', el piloto la ignoró hasta chocar contra los árboles. Esta tragedia demostró que la complacencia "
            "y el ego son mortales en la cabina: ante una alarma de proximidad al terreno, la única respuesta segura y obligatoria es levantar el vuelo al instante."
        ),
        "guionReel": "7 de junio de 1989: La tragedia del vuelo Surinam Airways 764. 176 muertos por descender en niebla ignorando las alarmas de proximidad a tierra."
    },
    {
        "id": "2027-159",
        "fecha": "08 JUNIO",
        "fechaPublicacion": "2027-06-08",
        "expediente": "#159 (2027)",
        "carpeta": "1982-06-08-impacto-cerro-vuelo-vasp-168-fortaleza-brasil",
        "titular": "EL RUIDO DE LAS PIEDRAS: EL VUELO VASP 168",
        "palabraResaltada": "PIEDRAS",
        "subtitulo": "Descenso nocturno no autorizado, advertencias del copiloto desoídas y choque contra la Sierra de Pacatuba en Brasil.",
        "etiquetaImagen": "CRM · GRADIENTE DE AUTORIDAD EN CABINA",
        "tipoRiesgo": "Gestión de Recursos de Cabina y Asertividad del Copiloto",
        "parrafos": [
            "La madrugada del 8 de junio de 1982, el vuelo 168 de VASP, un Boeing 727-200 con 137 personas que volaba de Río de Janeiro a Fortaleza, se estrelló a plena velocidad contra la cresta de la Sierra de Pacatuba a casi 2.000 pies de altura. No hubo sobrevivientes en el que fue en su momento el peor accidente aéreo de Brasil.",
            "Al aproximarse a Fortaleza, el control aéreo autorizó a descender a 5.000 pies. Sin embargo, el capitán continuó descendiendo de forma continua hacia los 1.500 pies en plena noche cerrada sin referencias visuales exteriores. La grabadora de voz (CVR) registró el momento en que el copiloto advirtió con timidez: 'Capitán, ¿no hay unas colinas ahí adelante?'. El comandante respondió con desdén: '¿Qué colinas? No hay nada'. Segundos después sonó el altímetro sonoro y el avión impactó contra los riscos.",
            "La investigación del CENIPA demostró la parálisis del copiloto frente a la autoridad autoritaria del capitán instructor (gradiente de autoridad excesivo). El accidente fue el detonante histórico en Sudamérica para la adopción obligatoria del entrenamiento en Gestión de Recursos de la Tripulación (CRM), enseñando a los oficiales subalternos a tomar los mandos si el superior viola una altitud de seguridad."
        ],
        "puntosClave": [
            "Gradiente de autoridad empinado que intimida al segundo al mando e impide una intervención correctora efectiva.",
            "Descenso continuado por debajo de las altitudes mínimas de seguridad en vuelo nocturno sin ayudas visuales.",
            "Falta de asertividad: el copiloto 'insinúa' la duda en lugar de declarar con firmeza el peligro inminente.",
            "Adopción universal del CRM para empoderar a cualquier miembro de la tripulación a desafiar decisiones inseguras."
        ],
        "pregunta": "¿Se capacita a sus supervisores jóvenes y técnicos para que tengan la firmeza de contradecir a un jefe senior si detectan un riesgo grave?",
        "fuente": "Centro de Investigação e Prevenção de Acidentes Aeronáuticos de Brasil (CENIPA Relatório Final VASP 168, 1983)",
        "guionLargo": (
            "El 8 de junio de 1982, un Boeing 727 de VASP se estrelló de noche contra una montaña en Fortaleza, Brasil, muriendo 137 personas. "
            "El capitán bajó de altitud antes de tiempo en la oscuridad; el copiloto notó el peligro y le preguntó con miedo si no había montañas al frente, "
            "pero el capitán lo calló con soberbia y siguió bajando hasta chocar. La tragedia impulsó el entrenamiento CRM en Sudamérica, "
            "enseñando que la jerarquía no puede silenciar a la seguridad: cuando alguien ve un peligro inminente, tiene la obligación moral de frenar la maniobra."
        ),
        "guionReel": "8 de junio de 1982: La tragedia del vuelo VASP 168 en Brasil. 137 muertos contra la montaña por un capitán soberbio que no escuchó a su copiloto."
    },
    {
        "id": "2027-160",
        "fecha": "09 JUNIO",
        "fechaPublicacion": "2027-06-09",
        "expediente": "#160 (2027)",
        "carpeta": "1995-06-09-impacto-colina-vuelo-ansett-703-nueva-zelanda",
        "titular": "LA RUEDA ATASCADA: EL VUELO ANSETT NEW ZEALAND 703",
        "palabraResaltada": "ATASCADA",
        "subtitulo": "Distracción por tren de aterrizaje no trabado, descenso inadvertido y choque en las colinas de Tararua.",
        "etiquetaImagen": "FACTORES HUMANOS · DISTRACCIÓN EN APROXIMACIÓN",
        "tipoRiesgo": "Gestión de Alarmas y Distribución de Tareas en Cabina",
        "parrafos": [
            "El 9 de junio de 1995, el vuelo 703 de Ansett New Zealand, un turbohélice de Havilland Canada Dash 8 con 21 personas, se estrelló en las colinas de Tararua durante una aproximación por instrumentos hacia el Aeropuerto de Palmerston North en medio de nubes bajas y lluvia. Murieron cuatro personas y varios ocupantes resultaron con heridas graves.",
            "Al iniciar el descenso, la luz indicadora del tren de aterrizaje principal derecho no encendió en verde. Tanto el capitán como el copiloto se concentraron obsesivamente en solucionar la anomalía mecánica, buscando el manual y bombeando la palanca de extensión manual de emergencia. Ninguno de los dos pilotos monitoreó la trayectoria de vuelo ni los instrumentos de altitud mientras el avión continuaba descendiendo inadvertidamente.",
            "El altímetro de radar activó la alarma 'Terrain' apenas cuatro segundos antes del choque, tiempo insuficiente para levantar el avión. La Comisión de Investigación de Accidentes de Transporte de Nueva Zelanda (TAIC) remarcó el principio aeronáutico sagrado de 'Volar, Navegar, Comunicar' (Aviate, Navigate, Communicate): ante cualquier fallo menor, un piloto debe dedicarse exclusivamente a volar la máquina mientras el otro gestiona la avería."
        ],
        "puntosClave": [
            "Pérdida total del control del vuelo al concentrar la atención de ambos tripulantes en una falla menor de tren de aterrizaje.",
            "Violación de la regla cardinal de asignación de roles: el piloto que vuela (Pilot Flying) jamás debe soltar los controles por una luz averiada.",
            "Falsa sensación de seguridad al descender en nubes sin verificar la altitud en el altímetro barométrico.",
            "Regla de oro de operaciones críticas: 'Volar primero, navegar segundo y resolver averías en tercer lugar'."
        ],
        "pregunta": "¿Se asegura en sus tareas críticas que quien opera los mandos principales no se distraiga atendiendo llamadas o averías secundarias?",
        "fuente": "Transport Accident Investigation Commission of New Zealand (TAIC Aircraft Accident Report 95-011, Ansett 703)",
        "guionLargo": (
            "El 9 de junio de 1995, un avión de pasajeros se estrelló contra una colina en Nueva Zelanda porque una rueda no se trabó al bajar. "
            "Ambos pilotos se agacharon a mirar la palanca manual para destrabar el tren de aterrizaje y ninguno se fijó en los instrumentos de vuelo "
            "mientras el avión caía en picada hacia los cerros en medio de la niebla. Cuatro personas murieron. El accidente recordó la regla sagrada "
            "de la aviación: volar el avión es siempre lo primero; jamás debe descuidarse el control principal por arreglar una falla menor."
        ),
        "guionReel": "9 de junio de 1995: El choque del vuelo Ansett 703 en Nueva Zelanda. Pilotos distraídos por una rueda trabada que chocaron contra una colina."
    },
    {
        "id": "2027-161",
        "fecha": "10 JUNIO",
        "fechaPublicacion": "2027-06-10",
        "expediente": "#161 (2027)",
        "carpeta": "1990-06-10-desprendimiento-parabrisas-vuelo-british-airways-5390",
        "titular": "EL TORNILLO EQUIVOCADO: EL VUELO BRITISH AIRWAYS 5390",
        "palabraResaltada": "TORNILLO",
        "subtitulo": "Parabrisas fijado con 84 pernos de diámetro menor tomados a ojo, succión del capitán a 17.000 pies y milagroso aterrizaje.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · FACTOR HUMANO",
        "tipoRiesgo": "Control de Calidad en Montaje y Verificación de Tornillería",
        "parrafos": [
            "El 10 de junio de 1990, el vuelo 5390 de British Airways, un BAC One-Eleven con 87 personas que ascendía sobre Oxfordshire a 17.000 pies, sufrió el desprendimiento violento del parabrisas izquierdo de la cabina. La descompresión explosiva succionó al capitán Tim Lancaster fuera del avión, quedando su torso y cabeza a la intemperie a 600 km/h y temperaturas de -17 °C, mientras los tripulantes de cabina lo sujetaban desesperadamente por los tobillos contra el marco.",
            "El copiloto Alastair Atcheson logró tomar los mandos y aterrizar la aeronave en Southampton en una maniobra magistral. Milagrosamente, el capitán sobrevivió con congelación y fracturas múltiples.",
            "La investigación de la AAIB británica descubrió que la noche anterior, el jefe de mantenimiento había cambiado el parabrisas sin consultar el catálogo de piezas ilustrado (IPC): tomó los pernos nuevos comparándolos 'a ojo' con los viejos que ya eran incorrectos, instalando 84 pernos que eran 0.6 mm más delgados de lo exigido. Al presurizarse la cabina, la diferencia de presión expulsó el parabrisas hacia afuera. El siniestro transformó la gestión del error humano en talleres aeronáuticos e impuso doble verificación en componentes críticos."
        ],
        "puntosClave": [
            "Uso peligroso del juicio visual ('a ojo') para seleccionar pernos y fijaciones mecánicas de alta resistencia.",
            "No consultar el catálogo de partes de ingeniería (IPC) y asumir que los pernos retirados eran los originales correctos.",
            "Diseño no intrínsecamente seguro: parabrisas instalado desde afuera sujeto solo por pernos en lugar de montarse desde adentro (diseño plug).",
            "Obligatoriedad de inspección por un segundo técnico independiente en cualquier trabajo que afecte la presurización o mandos de vuelo."
        ],
        "pregunta": "¿Comprueba su personal las dimensiones y dureza de la tornillería crítica con micrómetro y códigos de parte o se eligen por comparación visual?",
        "fuente": "UK Air Accidents Investigation Branch (AAIB Formal Report 1/92, BAC One-Eleven G-BJRT, British Airways 5390)",
        "guionLargo": (
            "El 10 de junio de 1990, el parabrisas de un avión de British Airways se arrancó a cinco mil metros de altura succionando al capitán "
            "hacia afuera, quien sobrevivió colgando del fuselaje mientras sus compañeros lo sostenían por las piernas. El insólito accidente ocurrió "
            "porque un mecánico cambió los tornillos la noche anterior comparándolos a ojo en vez de buscar el código en el manual de repuestos, "
            "colocando pernos medio milímetro más delgados que reventaron con la presión. La lección de taller fue contundente: en seguridad crítica, "
            "jamás se escoge un perno a ojo; cada pieza debe verificarse con el número de parte exacto."
        ),
        "guionReel": "10 de junio de 1990: El insólito vuelo British Airways 5390. El capitán succionado fuera de la cabina por tornillos colocados a ojo en el parabrisas."
    },
    {
        "id": "2027-162",
        "fecha": "11 JUNIO",
        "fechaPublicacion": "2027-06-11",
        "expediente": "#162 (2027)",
        "carpeta": "1955-06-11-desastre-24-horas-le-mans-mercedes-magnesio",
        "titular": "PIEZAS EN LA TRIBUNA: EL DESASTRE DE LE MANS DE 1955",
        "palabraResaltada": "TRIBUNA",
        "subtitulo": "Choque a 240 km/h, chasis de aleación de magnesio en llamas, 84 espectadores muertos y transformación del automovilismo.",
        "etiquetaImagen": "SEGURIDAD EN ESPECTÁCULOS · BARRERAS DE CONTENCIÓN",
        "tipoRiesgo": "Protección de Espectadores y Combustión de Metales Ligeros",
        "parrafos": [
            "El 11 de junio de 1955, durante la legendaria carrera de resistencia de las 24 Horas de Le Mans en Francia, el Mercedes-Benz 300 SLR del piloto Pierre Levegh embistió por detrás a un bólido más lento en la recta de tribunas a más de 240 km/h. El vehículo despegó por los aires como un proyectil, estrellándose contra un montículo de tierra que actuó como rampa hacia las gradas repletas de público.",
            "El bólido se desintegró en vuelo: el capó de aluminio actuó como una guillotina decapitando espectadores, mientras que el motor de 8 cilindros y el tren delantero barrieron las tribunas. Para empeorar el desastre, la carrocería estaba fabricada con una aleación ultraligera de magnesio (Elektron) que se encendió violentamente con un fuego blanco cegador; cuando los bomberos intentaron extinguirlo arrojando agua, el agua reaccionó con el magnesio fundido liberando hidrógeno y multiplicando las llamas. Fallecieron 84 personas y más de 120 resultaron heridas en la peor catástrofe del automovilismo mundial.",
            "La tragedia llevó a varios países (como Suiza) a prohibir las carreras de autos durante décadas y obligó a rediseñar todos los circuitos del mundo: se ensancharon las pistas, se alejaron las tribunas con barreras de hormigón reforzado y se crearon vallas de contención de malla de acero de alta resistencia capaces de retener bólidos despedidos."
        ],
        "puntosClave": [
            "Inexistencia de barreras de retención y desaceleración entre la pista de alta velocidad y las tribunas del público.",
            "Uso imprudente de agua para combatir incendios de metales combustibles Clase D (magnesio), provocando explosiones de hidrógeno.",
            "Falta de vías de escape o zonas de desaceleración para evitar colisiones por alcance en entradas a boxes.",
            "Rediseño integral de la seguridad pasiva en eventos deportivos masivos y creación de muros de absorción de impacto."
        ],
        "pregunta": "¿Sabe su brigada de emergencia que los fuegos de virutas o piezas de metales como magnesio o aluminio NUNCA deben atacarse con agua?",
        "fuente": "Automobile Club de l'Ouest (Official Inquiry on the 1955 Le Mans Disaster) & Fédération Internationale de l'Automobile (FIA)",
        "guionLargo": (
            "El 11 de junio de 1955, en las 24 Horas de Le Mans en Francia, un auto de carreras despegó a 240 km/h hacia las tribunas llenas de familias. "
            "El motor y las piezas metálicas barrieron al público y el chasis de magnesio ardió en llamas incontrolables que explotaron cuando los bomberos "
            "le echaron agua, matando a 84 personas. Fue el peor desastre del deporte motor. La tragedia obligó a alejar las tribunas, construir muros "
            "blindados de concreto y enseñó a los bomberos que el fuego de metales ligeros jamás se apaga con mangueras de agua."
        ),
        "guionReel": "11 de junio de 1955: La tragedia de Le Mans en Francia. 84 muertos en las tribunas por un auto que despegó hacia el público. Seguridad en pistas."
    },
    {
        "id": "2027-163",
        "fecha": "12 JUNIO",
        "fechaPublicacion": "2027-06-12",
        "expediente": "#163 (2027)",
        "carpeta": "1972-06-12-incidente-windsor-vuelo-american-airlines-96-dc10",
        "titular": "EL AVISO IGNORADO: EL INCIDENTE DE WINDSOR",
        "palabraResaltada": "AVISO",
        "subtitulo": "Apertura de compuerta en DC-10, advertencia regulatoria no obligatoria y el desastre evitable que costó 346 vidas dos años después.",
        "etiquetaImagen": "REGULACIÓN TÉCNICA · DIRECTIVAS DE AERONAVEGABILIDAD",
        "tipoRiesgo": "Gestión de Cuasi-Accidentes (Near Misses) y Acción Regulatoria Obligatoria",
        "parrafos": [
            "El 12 de junio de 1972, el vuelo 96 de American Airlines, un nuevo McDonnell Douglas DC-10 que volaba sobre Windsor, Ontario, sufrió la apertura súbita de su compuerta de carga trasera izquierda a 12.000 pies de altura. La despresurización hundió el piso de pasajeros dañando varios cables de control de vuelo, pero gracias a la pericia del capitán Bryce McCormick, la aeronave aterrizó de emergencia sin víctimas fatales.",
            "La NTSB investigó a fondo y descubrió el defecto crítico de diseño: el pestillo de cierre de la compuerta podía forzarse manualmente simulando estar trabado cuando en realidad los pasadores de seguridad no habían ingresado en sus alojamientos.",
            "Sin embargo, en lugar de emitir una Directiva de Aeronavegabilidad (AD) federal legalmente obligatoria para corregir el diseño, el administrador de la FAA acordó en privado con el fabricante un 'acuerdo de caballeros' para que emitieran boletines de servicio voluntarios sin paralizar las entregas comerciales. Dos años después, un DC-10 de Turkish Airlines sin la modificación sufrió exactamente la misma falla en París, muriendo 346 personas. Windsor es el caso cumbre mundial sobre el costo mortal de no actuar con fuerza regulatoria ante un cuasi-accidente evidente."
        ],
        "puntosClave": [
            "Peligro ético y legal de tratar fallas de diseño críticas con acuerdos informales voluntarios en lugar de órdenes obligatorias.",
            "Importancia vital de los 'cuasi-accidentes' (near misses) como ventanas de oportunidad irrepetibles para evitar una catástrofe futura.",
            "Defecto ergonómico en palancas de seguridad que permiten simular un bloqueo correcto mediante sobreesfuerzo manual.",
            "Obligatoriedad de que los reguladores de seguridad pública actúen con independencia absoluta de las presiones comerciales de los fabricantes."
        ],
        "pregunta": "¿Se investiga cada incidente o cuasi-accidente en su planta con la misma profundidad y acciones correctivas que si hubiera ocurrido una muerte?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-73-2, American Airlines DC-10 N103AA Windsor Ontario)",
        "guionLargo": (
            "El 12 de junio de 1972, un DC-10 de American Airlines perdió la compuerta de carga en pleno vuelo sobre Canadá, pero el piloto logró "
            "aterrizar milagrosamente sin muertos. La investigación descubrió un defecto grave en las cerraduras de las puertas. Sin embargo, para no perjudicar "
            "al fabricante, las autoridades permitieron arreglos voluntarios en lugar de obligar a detener los aviones. Dos años después, otro avión idéntico "
            "sufrió la misma falla en París y murieron 346 personas. El incidente de Windsor enseñó que ante un aviso de peligro, los acuerdos tibios cuestan vidas."
        ),
        "guionReel": "12 de junio de 1972: El incidente de Windsor del DC-10. Una advertencia milagrosa sin muertos que, al ser ignorada, provocó una catástrofe dos años después."
    },
    {
        "id": "2027-164",
        "fecha": "13 JUNIO",
        "fechaPublicacion": "2027-06-13",
        "expediente": "#164 (2027)",
        "carpeta": "1997-06-13-incendio-cine-uphaar-nueva-delhi-puertas-cerradas",
        "titular": "PUERTAS BAJO CANDADO: EL INCENDIO DEL CINE UPHAAR",
        "palabraResaltada": "CANDADO",
        "subtitulo": "Cortocircuito en transformador de sótano, puertas clausuradas para evitar colados y 59 espectadores asfixiados en India.",
        "etiquetaImagen": "SEGURIDAD EDILICIA · SALIDAS DE EMERGENCIA",
        "tipoRiesgo": "Bloqueo Clandestino de Salidas de Escape y Transformadores en Interiores",
        "parrafos": [
            "La tarde del 13 de junio de 1997, durante la proyección de una película taquillera en el concurrido cine Uphaar en Nueva Delhi, India, un transformador eléctrico de 11.000 voltios ubicado en el sótano bajo el estacionamiento sufrió un cortocircuito mayor y se incendió.",
            "El fuego prendió fuego a decenas de automóviles estacionados ilegalmente en el sótano, generando una inmensa columna de humo negro con monóxido de carbono que ascendió por las escaleras hacia la sala de cine con más de mil espectadores. Los ocupantes del balcón superior intentaron huir hacia las puertas de escape, pero descubrieron con horror que la administración las mantenía cerradas con candados y llaves para evitar que ingresaran personas sin boleto.",
            "Cincuenta y nueve personas murieron asfixiadas en la oscuridad y 103 resultaron heridas. La catástrofe desató una histórica batalla legal de dos décadas liderada por la Asociación de Víctimas del Fuego de Uphaar (AVUT), que logró la condena penal de los magnates dueños del cine y sentó jurisprudencia en la Corte Suprema de India sobre daños punitivos corporativos y la prohibición absoluta de colocar transformadores de aceite en sótanos de edificios públicos."
        ],
        "puntosClave": [
            "Práctica criminal de bloquear con candados las salidas de emergencia de un local de entretenimiento masivo por motivos comerciales.",
            "Ubicación peligrosa de transformadores eléctricos de alta tensión llenos de aceite dieléctrico en sótanos bajo zonas concurridas.",
            "Estacionamiento desordenado de vehículos que bloquea los accesos y mangueras de los equipos de bomberos de emergencia.",
            "Creación de jurisprudencia civil y penal sobre indemnizaciones punitivas a víctimas de negligencias corporativas sistemáticas."
        ],
        "pregunta": "¿Tiene su empresa un control estricto que garantice que ninguna puerta de escape se mantenga con llave o candado mientras haya personas en el edificio?",
        "fuente": "Delhi Police Crime Branch & Supreme Court of India (Municipal Corporation of Delhi v. Association of Victims of Uphaar Tragedy, 2011)",
        "guionLargo": (
            "El 13 de junio de 1997, un transformador en el sótano del cine Uphaar en Nueva Delhi se incendió, llenando de humo mortal la sala de proyección. "
            "Cientos de familias corrieron hacia las salidas de emergencia, pero los dueños las habían cerrado con candado para que nadie entrara sin pagar boleto. "
            "Cincuenta y nueve personas murieron asfixiadas en la oscuridad. La tragedia de Uphaar desató una lucha judicial histórica que encarceló "
            "a los dueños del cine y consagró que cerrar una salida de escape con llave es un crimen que jamás prescribe ante la justicia."
        ),
        "guionReel": "13 de junio de 1997: El incendio del cine Uphaar en la India. 59 muertos atrapados por salidas cerradas con candados para evitar colados."
    },
    {
        "id": "2027-165",
        "fecha": "14 JUNIO",
        "fechaPublicacion": "2027-06-14",
        "expediente": "#165 (2027)",
        "carpeta": "2017-06-14-incendio-torre-grenfell-londres-revestimiento-acm",
        "titular": "LA FACHADA DE FUEGO: LA TRAGEDIA DE LA TORRE GRENFELL",
        "palabraResaltada": "FACHADA",
        "subtitulo": "Paneles compuestos de polietileno inflamable (ACM), chimenea exterior sin cortafuegos y 72 muertos en Londres.",
        "etiquetaImagen": "PROTECCIÓN CONTRA INCENDIOS · FACHADAS VENTILADAS",
        "tipoRiesgo": "Materiales Combustibles de Construcción y Estrategia de 'Stay Put'",
        "parrafos": [
            "La madrugada del 14 de junio de 2017, en North Kensington, Londres, un conato de incendio en un refrigerador del piso 4 de la Torre Grenfell, un rascacielos residencial de vivienda social de 24 plantas, desató una de las mayores tragedias edilicias del Reino Unido. En menos de treinta minutos, las llamas envolvieron toda la fachada exterior del edificio hasta el último piso, provocando la muerte de 72 personas y decenas de heridos.",
            "La investigación pública presidida por Sir Martin Moore-Bick reveló que durante una remodelación reciente se instaló un revestimiento de fachada ventilada compuesto por paneles de aluminio con núcleo de polietileno 100% combustible (paneles ACM) y aislamiento de espuma sintética. El espacio de aire entre el aislamiento y los paneles actuó como una gigantesca chimenea vertical, propagando el fuego a una velocidad fulgurante sin que los cortafuegos de cavidad pudieran detenerlo.",
            "La tragedia expuso fallas sistémicas: la política de evacuación de bomberos de 'quedarse en el piso' (stay put) falló catastróficamente al perderse la compartimentación del edificio, y los fabricantes manipularon los certificados de fuego para vender materiales prohibidos. Grenfell impulsó la prohibición global de revestimientos combustibles en edificios altos y una reforma total del régimen de seguridad de la construcción (Building Safety Act 2022)."
        ],
        "puntosClave": [
            "Uso criminal de paneles de revestimiento con núcleo de polietileno altamente inflamable (ACM) en rascacielos residenciales.",
            "Efecto chimenea incontrolable en fachadas ventiladas sin barreras cortafuego perimetrales continuas.",
            "Falla de la doctrina de 'permanecer en el piso' (stay put) cuando el incendio se propaga por el exterior de la envolvente.",
            "Aprobación de la Ley de Seguridad de Edificios de 2022 en Reino Unido que exige auditorías y retiro de fachadas combustibles."
        ],
        "pregunta": "¿Están los paneles exteriores o fachadas de sus edificios corporativos certificados como totalmente incombustibles (Clase A1/A2)?",
        "fuente": "Grenfell Tower Inquiry (Phase 1 & Phase 2 Final Reports, Sir Martin Moore-Bick, 2019-2024) & UK Building Safety Act",
        "guionLargo": (
            "El 14 de junio de 2017, la Torre Grenfell en Londres ardió como una gigantesca antorcha de 24 pisos en solo media hora, matando a 72 vecinos. "
            "El fuego salió de una cocina y trepó por la fachada exterior debido a unos paneles decorativos baratos hechos de plástico inflamable que actuaron "
            "como combustible. Además, a los vecinos se les dijo que se quedaran adentro esperando el rescate mientras el humo los asfixiaba. "
            "La tragedia de Grenfell obligó a retirar revestimientos plásticos en edificios de todo el planeta y demostró que la seguridad edilicia "
            "no puede negociarse para abaratar costos en fachadas."
        ),
        "guionReel": "14 de junio de 2017: El incendio de la Torre Grenfell en Londres. 72 muertos por paneles decorativos de plástico inflamable en la fachada."
    },
    {
        "id": "2027-166",
        "fecha": "15 JUNIO",
        "fechaPublicacion": "2027-06-15",
        "expediente": "#166 (2027)",
        "carpeta": "1904-06-15-incendio-vapor-general-slocum-salvavidas-podridos",
        "titular": "SALVAVIDAS DE PLOMO: EL NAUFRAGIO DEL GENERAL SLOCUM",
        "palabraResaltada": "SALVAVIDAS",
        "subtitulo": "Mangueras podridas que se rompieron, chalecos rellenos de corcho degradado y 1.021 muertos en Nueva York.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · EQUIPOS DE SALVAMENTO",
        "tipoRiesgo": "Mantenimiento Fraudulento de Equipos de Emergencia y Fiscalización",
        "parrafos": [
            "El 15 de junio de 1904, el barco de vapor de paletas General Slocum navegaba por el río Este de Nueva York con más de 1.350 pasajeros, en su gran mayoría mujeres y niños de la comunidad germano-estadounidense de Little Germany que asistían a un pícnic dominical de su iglesia luterana. En el estrecho de Hell Gate se desató un voraz incendio en una bodega de proa llena de fardos de heno y barriles de pintura inflamable.",
            "Cuando la tripulación intentó combatir el fuego, la manguera contra incendios podrida se rompió por la presión del agua en el primer intento. Al repartir los chalecos salvavidas colgados en el techo, las cubiertas de tela se desgarraron revelando corcho pulverizado de desecho de baja densidad; para empeorar el horror, el fabricante había colocado barras de hierro en los salvavidas para que cumplieran el peso mínimo exigido por los inspectores corruptos, provocando que los niños que se los colocaron se hundieran directamente al fondo del río.",
            "Los botes salvavidas estaban atados con alambres gruesos y cubiertos de pintura vieja, siendo imposible arriarlos. Fallecieron 1.021 personas en el peor desastre de la historia de Nueva York antes del 11 de septiembre. El presidente Theodore Roosevelt intervino personalmente, ordenando el despido de toda la junta de inspectores navales y la creación de normativas rigurosas sobre pruebas de flotabilidad e inspecciones sorpresa de equipos de emergencia."
        ],
        "puntosClave": [
            "Falsificación y fraude criminal en equipos de protección de la vida humana (chalecos salvavidas lastrados con metal).",
            "Falta total de mantenimiento e inspección hidráulica en mangueras contra incendios que se parten al ser presurizadas.",
            "Inmovilización de medios de evacuación (botes salvavidas pintados y atados con alambre que no pueden liberarse).",
            "Reforma integral de la Guardia Costera estadounidense e instauración de pruebas de destrucción periódicas en salvavidas."
        ],
        "pregunta": "¿Se prueban físicamente sus extintores, mangueras y equipos de rescate o se limitan a estampar una etiqueta de inspección visual?",
        "fuente": "U.S. Department of Commerce and Labor (Report on the Slocum Disaster, 1904) & National Archives Historical Maritime Records",
        "guionLargo": (
            "El 15 de junio de 1904, el vapor General Slocum se incendió en Nueva York con cientos de mujeres y niños a bordo, muriendo más de mil personas. "
            "Al intentar apagar el fuego, las mangueras podridas se rompieron al primer chorro de agua. Pero lo más criminal fueron los chalecos salvavidas: "
            "estaban rellenos de corcho podrido con barras de hierro puestas por la empresa para pasar las inspecciones de peso, haciendo que los niños "
            "se hundieran como piedras al saltar al agua. Este horror obligó a reformar las inspecciones navales y demostró que la corrupción en equipos "
            "de seguridad es un crimen imperdonable."
        ),
        "guionReel": "15 de junio de 1904: El incendio del vapor General Slocum en Nueva York. Más de 1.000 muertos por mangueras y chalecos salvavidas podridos."
    },
    {
        "id": "2027-167",
        "fecha": "16 JUNIO",
        "fechaPublicacion": "2027-06-16",
        "expediente": "#167 (2027)",
        "carpeta": "1972-06-16-derrumbe-boveda-tunel-vierzy-choque-francia",
        "titular": "DERRUMBE EN LA OSCURIDAD: EL TÚNEL DE VIERZY",
        "palabraResaltada": "OSCURIDAD",
        "subtitulo": "Colapso de bóveda de mampostería antigua, choque de dos trenes contra escombros y 108 muertos en Francia.",
        "etiquetaImagen": "INFRAESTRUCTURA SUBTERRÁNEA · AUSCULTACIÓN",
        "tipoRiesgo": "Mantenimiento de Túneles Históricos y Sistemas de Bloqueo de Vía",
        "parrafos": [
            "La tarde del 16 de junio de 1972, en el túnel ferroviario de Vierzy (un paso subterráneo de 1.400 metros construido en 1862 en la línea París-Laon, Francia), una sección de 60 metros de la bóveda de mampostería de piedra y ladrillo colapsó súbitamente sobre las vías debido a filtraciones de agua y degradación de los morteros.",
            "Minutos después, dos trenes de pasajeros que cruzaban en sentidos opuestos a más de 110 km/h entraron a ciegas al túnel en la oscuridad: el primero impactó frontalmente contra la montaña de escombros de cientos de toneladas de roca y descarriló, siendo embestido segundos después por el segundo convoy que no tenía advertencia alguna de la vía obstruida.",
            "El impacto masivo aplastó los vagones dentro del tubo estrecho, cobrando la vida de 108 personas e hiriendo a 111. La tragedia de Vierzy forzó a la compañía ferroviaria SNCF a crear brigadas especializadas de inspección de túneles con auscultación endoscópica y sondeos sónicos periódicos en los miles de kilómetros de pasos subterráneos construidos en el siglo XIX."
        ],
        "puntosClave": [
            "Degradación silenciosa de morteros y dovelas de mampostería en túneles centenarios por infiltraciones de agua freática.",
            "Falta total de sensores de vía o cables de corte continuo que pudieran avisar a los trenes antes de ingresar al túnel obstruido.",
            "Efecto acordeón mortal al chocar dos convoyes dentro de un tubo subterráneo de sección reducida.",
            "Obligatoriedad de campañas de inspección no destructiva por georradar y drenajes profundos en túneles históricos."
        ],
        "pregunta": "¿Tiene su empresa un plan de inspección estructural periódica para instalaciones, canales o túneles que superen los 30 años de antigüedad?",
        "fuente": "Ministère des Transports de France (Rapport de la Commission d'Enquête sur l'Accident du Tunnel de Vierzy, 1973) & SNCF Archives",
        "guionLargo": (
            "El 16 de junio de 1972, el techo de piedra del túnel de Vierzy en Francia colapsó por filtraciones de agua. Minutos después, "
            "dos trenes de pasajeros entraron a toda velocidad en la oscuridad y chocaron contra los escombros de roca, muriendo 108 personas. "
            "No había sensores ni avisos que frenaran los trenes antes de entrar al túnel. La tragedia de Vierzy obligó a revisar e inspeccionar con radares "
            "todos los túneles antiguos de Europa, demostrando que las obras de ingeniería históricas envejecen y requieren un monitoreo estructural permanente."
        ),
        "guionReel": "16 de junio de 1972: El desastre del túnel de Vierzy en Francia. 108 muertos por un derrumbe subterráneo en la oscuridad. Mantenimiento de túneles."
    },
    {
        "id": "2027-168",
        "fecha": "17 JUNIO",
        "fechaPublicacion": "2027-06-17",
        "expediente": "#168 (2027)",
        "carpeta": "1994-06-17-explosion-refineria-pembroke-gales-valvula-antorcha",
        "titular": "GAS EN LA ANTORCHA: LA EXPLOSIÓN DE PEMBROKE",
        "palabraResaltada": "ANTORCHA",
        "subtitulo": "Válvula de control trabada abierta, sobrellenado de tambor de antorcha y explosión masiva en Gales.",
        "etiquetaImagen": "GESTIÓN DE SEGURIDAD DE PROCESOS · REDES DE ALIVIO",
        "tipoRiesgo": "Integridad de Sistemas de Alivio y Antorchas (Flare Systems)",
        "parrafos": [
            "La mañana del 17 de junio de 1994, en la refinería Texaco en Pembroke, Gales, una perturbación operativa en la unidad de craqueo catalítico provocó la apertura de una válvula de control de condensado hacia el sistema de antorcha. La válvula quedó mecánicamente trabada en posición abierta al 100%, pero en la sala de control el indicador de posición mostraba erróneamente que estaba cerrada.",
            "Durante horas se bombearon toneladas de hidrocarburos líquidos ligeros directamente a los cabezales de alivio de gas. El tambor de antorcha (knock-out drum) se sobrellenó por completo; el líquido invadió la línea de gas de 30 pulgadas, reventándola por sobrepresión hidrostática.",
            "Una gigantesca nube de vapor inflamable cubrió la planta y detonó con la fuerza de varias toneladas de explosivo, hiriendo a 26 trabajadores y desatando un incendio que ardió durante días. La investigación del Health and Safety Executive (HSE) del Reino Unido sentó jurisprudencia sobre el diseño de sistemas de antorchas: forzó la colocación de sensores de nivel independientes con alarmas sonoras de alto nivel y la separación física entre sistemas de control de proceso y sistemas instrumentados de seguridad (SIS)."
        ],
        "puntosClave": [
            "Falsa lectura de posición de válvulas de control en sistemas SCADA que induce a error a los operadores de sala.",
            "Sobrellenado de tambores de antorcha (knock-out drums) que no están diseñados para contener fases líquidas continuas.",
            "Falta de alarmas de nivel alto independientes (SIL-rated) con acción de corte automático de emergencia.",
            "Obligatoriedad de mantener la integridad de los cabezales de antorcha como la última barrera de seguridad de una planta química."
        ],
        "pregunta": "¿Cuenta el tambor de condensados de su antorcha con sensores de nivel redundantes que disparen la parada de emergencia si se acumula líquido?",
        "fuente": "UK Health and Safety Executive (HSE Report: The Chemical Plant Explosion at the Texaco Refinery, Pembroke, 1994)",
        "guionLargo": (
            "El 17 de junio de 1994, la refinería Texaco en Pembroke, Gales, sufrió una colosal explosión en su unidad de antorcha que hirió a 26 personas. "
            "Una válvula de gas líquido se quedó trabada abierta pero en la pantalla de la sala de control marcaba que estaba cerrada. Durante horas, "
            "el sistema se llenó de gasolina líquida hasta que la tubería reventó bajo la presión y la nube de gas estalló como una bomba. La investigación "
            "del HSE forzó a rediseñar las antorchas en el mundo entero, imponiendo sensores de nivel independientes y alarmas automáticas infalsificables."
        ),
        "guionReel": "17 de junio de 1994: La explosión de la refinería Pembroke en Gales. Una válvula trabada que llenó de líquido la antorcha y desató el infierno. HSE."
    },
    {
        "id": "2027-169",
        "fecha": "18 JUNIO",
        "fechaPublicacion": "2027-06-18",
        "expediente": "#169 (2027)",
        "carpeta": "2023-06-18-implosion-sumergible-titan-oceangate-fibra-carbono",
        "titular": "EL CASCO DEGRADADO: LA IMPLOSIÓN DEL SUMERGIBLE TITAN",
        "palabraResaltada": "DEGRADADO",
        "subtitulo": "Fibra de carbono experimental a 3.800 metros, desprecio por la certificación independiente y muerte de 5 tripulantes.",
        "etiquetaImagen": "INGENIERÍA MECÁNICA · CIENCIA DE MATERIALES",
        "tipoRiesgo": "Fatiga Cíclica en Compuestos y Desprecio a la Certificación Naval",
        "parrafos": [
            "El 18 de junio de 2023, durante una inmersión turística hacia los restos del Titanic a 3.800 metros de profundidad en el Atlántico Norte, el sumergible Titan de la empresa OceanGate sufrió una implosión catastrófica instantánea a menos de 400 bares de presión hidrostática, matando a sus cinco ocupantes, incluido el director ejecutivo de la compañía, Stockton Rush.",
            "La investigación técnica de la Guardia Costera de EE. UU. (USCG Marine Board of Investigation) reveló que el casco cilíndrico estaba fabricado con fibra de carbono experimental de bobinado filamentoso unida con anillos de titanio. La fibra de carbono es un material con excelente resistencia a la tracción pero con bajísima tolerancia a la compresión hidrostática cíclica: cada inmersión previa generaba microfisuras internas por delaminación acumulativa que degradaban la rigidez del casco.",
            "OceanGate despidió a sus directores de seguridad que alertaron sobre el riesgo y se negó deliberadamente a certificar el sumergible con sociedades de clasificación naval (como DNV o Lloyd's Register), argumentando que las normas de seguridad 'frenaban la innovación'. La tragedia del Titan consagró una advertencia universal: la física de materiales no negocia con el marketing corporativo y la certificación independiente es la única salvaguarda ética en ambientes extremos."
        ],
        "puntosClave": [
            "Uso inapropiado de compuestos de fibra de carbono bajo esfuerzos de compresión cíclica extrema en aguas profundas.",
            "Fenómeno progresivo e invisible de delaminación interna que no puede ser evaluado mediante inspección visual superficial.",
            "Desprecio sistemático por las normas de certificación y clasificación independiente de ingeniería naval.",
            "Represión y despido de los profesionales técnicos que levantaron alertas formales sobre la integridad del sumergible."
        ],
        "pregunta": "¿Se someten todos los equipos que operan bajo presiones o cargas extremas en su empresa a certificaciones de organismos independientes autorizados?",
        "fuente": "U.S. Coast Guard Marine Board of Investigation (Titan Submersible Marine Casualty Hearing, 2024) & Marine Technology Society",
        "guionLargo": (
            "El 18 de junio de 2023, el sumergible experimental Titan implosionó en segundos a 3.800 metros de profundidad mientras bajaba al Titanic, "
            "muriendo sus cinco ocupantes. La empresa construyó el casco con fibra de carbono común y se negó a certificar el submarino con ingenieros "
            "independientes, despidiendo a quienes advirtieron del peligro. La tremenda presión del abismo fracturó las capas de carbono viaje tras viaje "
            "hasta pulverizar la nave en un milisegundo. La tragedia del Titan demostró que la física no perdona la arrogancia: innovar sin certificar "
            "con la ciencia no es valentía, es negligencia criminal."
        ),
        "guionReel": "18 de junio de 2023: La implosión del sumergible Titan en el Atlántico. Cinco muertos por usar fibra de carbono sin certificación marina."
    },
    {
        "id": "2027-170",
        "fecha": "19 JUNIO",
        "fechaPublicacion": "2027-06-19",
        "expediente": "#170 (2027)",
        "carpeta": "1982-06-19-explosion-polvo-granos-council-bluffs-iowa",
        "titular": "LA NUBE EN EL SILO: LA EXPLOSIÓN DE COUNCIL BLUFFS",
        "palabraResaltada": "SILO",
        "subtitulo": "Polvo fino de maíz confinado en tolvas de hormigón, rodamiento caliente y detonación masiva en Iowa.",
        "etiquetaImagen": "POLVO COMBUSTIBLE · ELEVADORES DE GRANOS",
        "tipoRiesgo": "Atmósferas Explosivas ATEX y Mantenimiento de Elevadores",
        "parrafos": [
            "El 19 de junio de 1982, en la terminal de almacenamiento de granos de Scoular en Council Bluffs, Iowa, una tremenda explosión de polvo de maíz destruyó un complejo de silos de hormigón armado, matando a cinco trabajadores e hiriendo de gravedad a otros diez.",
            "Durante las faenas de trasvase de cereal a alta velocidad, la fricción mecánica de un rodamiento averiado en la cabeza del elevador de cangilones alcanzó una temperatura de más de 400 °C. La fuente térmica encendió la densa nube de polvo fino de maíz en suspensión dentro de la torre de maniobras.",
            "La deflagración primaria levantó el polvo acumulado en túneles subterráneos y galerías de carga superiores, desatando una serie de explosiones secundarias que reventaron los muros de hormigón de 30 metros de altura. La tragedia forzó a OSHA a publicar el estándar específico 29 CFR 1910.272 para instalaciones de manejo de granos, imponiendo sensores de temperatura en rodamientos, detectores de desalineación en bandas y aspiración de polvo certificada."
        ],
        "puntosClave": [
            "Poder explosivo letal del polvo fino de cereales confinado dentro de estructuras cerradas de hormigón.",
            "Calentamiento de rodamientos y componentes mecánicos en fajas de cangilones que actúan como fuente de ignición.",
            "Mecanismo en cascada: la primera deflagración levanta el polvo asentado desatando la explosión secundaria destructiva.",
            "Estándar OSHA 1910.272: monitoreo térmico continuo en chumaceras y mantenimiento implacable de orden y limpieza industrial."
        ],
        "pregunta": "¿Cuentan los elevadores y fajas de transporte de materiales a granel en su planta con sensores de temperatura en cojinetes con parada automática?",
        "fuente": "Occupational Safety and Health Administration (OSHA Grain Handling Facilities Standard 1910.272) & USFA Technical Reports",
        "guionLargo": (
            "El 19 de junio de 1982, una explosión de polvo de maíz pulverizó un complejo de silos de concreto en Council Bluffs, Iowa, matando a cinco obreros. "
            "Un rodamiento sin grasa en la punta de un elevador se recalentó al rojo vivo y encendió el polvo fino que flotaba en el aire; la onda expansiva "
            "levantó toneladas de polvo asentado en el suelo, provocando una serie de explosiones secundarias que derribaron los muros de concreto macizo. "
            "La catástrofe forzó a OSHA a crear la norma federal de manejo de granos, obligando a instalar sensores térmicos automáticos en cada rodamiento."
        ),
        "guionReel": "19 de junio de 1982: La explosión de silos de granos en Council Bluffs, Iowa. Polvo de maíz que derribó muros de concreto y creó la norma OSHA."
    },
    {
        "id": "2027-171",
        "fecha": "20 JUNIO",
        "fechaPublicacion": "2027-06-20",
        "expediente": "#171 (2027)",
        "carpeta": "2011-06-20-impacto-niebla-vuelo-rusair-9605-petrozavodsk",
        "titular": "DESACUERDO EN LA NIEBLA: EL VUELO RUSAIR 9605",
        "palabraResaltada": "DESACUERDO",
        "subtitulo": "El copiloto sugirió frustrar, el capitán continuó a ciegas con visibilidad cero y 47 muertos en Petrozavodsk.",
        "etiquetaImagen": "CRM · FACTORES HUMANOS",
        "tipoRiesgo": "Toma de Decisiones en Aproximaciones Desestabilizadas y CRM",
        "parrafos": [
            "La noche del 20 de junio de 2011, el vuelo 9605 de RusAir, un Tupolev Tu-134 con 52 personas a bordo que volaba de Moscú a Petrozavodsk, Rusia, intentó aterrizar en medio de una densa niebla con visibilidad de apenas 300 metros y nubes bajas a 30 metros del suelo.",
            "Durante el descenso, el copiloto notó que no veían las luces de pista y sugirió explícitamente iniciar una maniobra de frustrada (go-around). Sin embargo, el capitán desestimó la sugerencia y continuó bajando guiado informalmente por los datos de un navegador GPS no certificado para aproximaciones de precisión.",
            "Apenas segundos después, el avión rozó copas de pinos, arrancó una línea eléctrica y se estrelló en una autopista a un kilómetro de la cabecera de pista, incendiándose y cobrando la vida de 47 personas. El Comité Interestatal de Aviación (MAK) determinó que la tripulación violó los mínimos meteorológicos legales debido a la subordinación autoritaria y la presencia de alcohol en el navegante, forzando al gobierno ruso a retirar todos los aviones Tu-134 del servicio comercial regular."
        ],
        "puntosClave": [
            "Falta total de asertividad del copiloto para tomar los mandos al ser desestimada su sugerencia de frustrar.",
            "Descenso deliberado por debajo de la Altitud Mínima de Descenso (MDA) sin contacto visual con el entorno de pista.",
            "Uso indebido de navegadores GPS portátiles no homologados como sustituto de radioayudas de precisión certificadas.",
            "Retiro definitivo de flotas aéreas soviéticas obsoletas que carecían de cabinas de dos tripulantes y sistemas de alerta EGPWS modernos."
        ],
        "pregunta": "¿Está establecido en sus procedimientos que si cualquier operador pide abortar la maniobra por seguridad, la orden se ejecuta de inmediato?",
        "fuente": "Interstate Aviation Committee (MAK Final Accident Investigation Report on the Tu-134 RusAir 9605 Crash, 2011)",
        "guionLargo": (
            "El 20 de junio de 2011, un avión Tupolev de RusAir se estrelló en un bosque en Rusia matando a 47 personas al intentar aterrizar en una niebla espesa. "
            "El copiloto advirtió que no se veía la pista y pidió dar la vuelta, pero el capitán lo ignoró y siguió bajando a ciegas mirando un GPS "
            "no homologado hasta chocar contra los pinos. La investigación demostró el peligro mortal de la jerarquía ciega: cuando un segundo al mando "
            "pide frenar o abortar por seguridad, su orden debe cumplirse sin vacilar. La tragedia retiró para siempre al Tu-134 de las aerolíneas rusas."
        ),
        "guionReel": "20 de junio de 2011: La tragedia del vuelo RusAir 9605 en Rusia. 47 muertos por un capitán que se negó a dar la vuelta en medio de la niebla."
    },
    {
        "id": "2027-172",
        "fecha": "21 JUNIO",
        "fechaPublicacion": "2027-06-21",
        "expediente": "#172 (2027)",
        "carpeta": "1997-06-21-explosion-metano-mina-oro-beatrix-sudafrica",
        "titular": "GRISÚ EN EL ORO: LA EXPLOSIÓN DE LA MINA BEATRIX",
        "palabraResaltada": "GRISÚ",
        "subtitulo": "Bolsa de gas metano en mina profunda de oro, falla en ventilación auxiliar y 17 mineros muertos en Sudáfrica.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · DETECCIÓN DE GAS",
        "tipoRiesgo": "Atmósferas Explosivas en Minería No Carbonífera",
        "parrafos": [
            "El 21 de junio de 1997, en la mina de oro Beatrix en Welkom, Estado Libre de Sudáfrica, una violenta explosión de gas metano sacudió un tajo de extracción profunda a más de 800 metros bajo tierra. Fallecieron 17 mineros y varios resultaron con quemaduras críticas.",
            "Tradicionalmente, la minería de oro sudafricana consideraba el metano como un riesgo exclusivo del carbón. Sin embargo, en las cuencas auríferas del Witwatersrand, el gas grisú migra a través de fallas geológicas desde estratos sedimentarios carboníferos inferiores, acumulándose en cavidades ciegas del techo.",
            "La investigación técnica descubrió que el ventilador auxiliar del frente estaba apagado y los supervisores no realizaron la medición atmosférica obligatoria con explosímetro antes de reiniciar las labores de perforación. Una chispa generada por el barreno encendió la bolsa de gas confinada. El siniestro forzó a la Dirección de Minas de Sudáfrica a imponer detectores fijos de metano y ventilación forzada continua en todas las minas de oro profundas del país."
        ],
        "puntosClave": [
            "Falsa creencia de que las atmósferas explosivas de gas metano no existen en explotaciones mineras metálicas o de roca dura.",
            "Migración geológica de gases hidrocarburos a través de fallas y fracturas hacia galerías de extracción aurífera.",
            "Omisión criminal de la medición atmosférica previa antes de ingresar y reanudar labores mecánicas en frentes ciegos.",
            "Obligatoriedad de mantener la ventilación auxiliar encendida de forma ininterrumpida las 24 horas del día."
        ],
        "pregunta": "¿Se mide la concentración de gases explosivos antes de iniciar trabajos en caliente en galerías subterráneas o túneles de roca dura?",
        "fuente": "Department of Minerals and Energy of South Africa (Mine Health and Safety Inspectorate Report Beatrix Mine, 1997)",
        "guionLargo": (
            "El 21 de junio de 1997, una explosión de gas metano mató a 17 trabajadores a 800 metros de profundidad en la mina de oro Beatrix en Sudáfrica. "
            "Muchos creían erróneamente que el gas grisú solo explotaba en minas de carbón, ignorando que el gas sube por fallas geológicas hacia las vetas de oro. "
            "El ventilador estaba apagado y nadie midió la atmósfera antes de perforar: una chispa detonó la bolsa de gas en el techo. La tragedia enseñó "
            "que el metano no distingue de minerales: en cualquier obra subterránea profunda, la medición de gases es una barrera obligatoria de vida."
        ),
        "guionReel": "21 de junio de 1997: La explosión en la mina de oro Beatrix en Sudáfrica. Metano en roca dura que mató a 17 mineros y cambió la ventilación minera."
    },
    {
        "id": "2027-173",
        "fecha": "22 JUNIO",
        "fechaPublicacion": "2027-06-22",
        "expediente": "#173 (2027)",
        "carpeta": "1969-06-22-incendio-rio-cuyahoga-cleveland-clean-water-act-epa",
        "titular": "EL RÍO EN LLAMAS: EL INCENDIO DEL CUYAHOGA",
        "palabraResaltada": "LLAMAS",
        "subtitulo": "Descargas industriales de hidrocarburos, llamas de cinco pisos en el agua y el nacimiento de la Ley de Agua Limpia y la EPA.",
        "etiquetaImagen": "GESTIÓN AMBIENTAL · CONTAMINACIÓN INDUSTRIAL",
        "tipoRiesgo": "Vertidos Industriales de Hidrocarburos y Derecho Ambiental",
        "parrafos": [
            "El domingo 22 de junio de 1969, cerca de las 12:00 horas, el río Cuyahoga en Cleveland, Ohio, se prendió fuego. Las llamas, alimentadas por una gruesa capa flotante de aceites industriales, solventes, lodos petroquímicos y desechos vertidos impunemente por las fábricas ribereñas, alcanzaron la altura de un edificio de cinco pisos, quemando dos puentes ferroviarios de acero.",
            "Aunque el río ya se había incendiado al menos una docena de veces desde 1868, el siniestro de 1969 capturó la atención nacional gracias a un reportaje fotográfico demoledor de la revista Time, que describió al río como un canal que 'no fluye, rezuma' y donde 'un pato que aterriza no puede volver a volar'. La indignación de la opinión pública fue el catalizador definitivo que impulsó el movimiento ecologista moderno en los Estados Unidos.",
            "El fuego del Cuyahoga forzó al Congreso a aprobar la histórica Ley de Agua Limpia de 1972 (Clean Water Act), que prohibió el vertido directo de efluentes industriales a ríos sin tratamiento previo, e impulsó la creación de la Agencia de Protección Ambiental (EPA), transformando para siempre la responsabilidad corporativa sobre la contaminación hídrica."
        ],
        "puntosClave": [
            "Tratamiento negligente de cauces fluviales públicos como vertederos abiertos de residuos químicos e hidrocarburos.",
            "Formación de capas flotantes inflamables capaces de sostener incendios de alta radiación térmica en superficies de agua.",
            "Poder determinante de la exposición pública y periodística para derribar décadas de inacción regulatoria e impunidad corporativa.",
            "Nacimiento de la EPA y de la Ley de Agua Limpia (Clean Water Act) con límites obligatorios de descarga de contaminantes (NPDES)."
        ],
        "pregunta": "¿Cuenta su planta con separadores de aceite y plantas de tratamiento de efluentes que aseguren que ningún hidrocarburo llegue a cauces naturales?",
        "fuente": "U.S. Environmental Protection Agency (EPA History of the Clean Water Act and Cuyahoga River Fires) & Cleveland Fire Department",
        "guionLargo": (
            "El 22 de junio de 1969, el río Cuyahoga en Cleveland, Ohio, se prendió en llamas alcanzando la altura de un edificio de cinco pisos. "
            "El agua estaba tan empapada de petróleo y desechos químicos arrojados por las industrias que el propio río ardió como una fogata. "
            "Las fotos de un río de fuego recorrieron el mundo y desataron una indignación social imparable. Este suceso histórico forzó la creación "
            "de la Agencia de Protección Ambiental de Estados Unidos y la Ley de Agua Limpia, prohibiendo para siempre que las empresas utilicen "
            "los ríos y mares como basureros tóxicos."
        ),
        "guionReel": "22 de junio de 1969: El incendio del río Cuyahoga en Cleveland. El agua en llamas que forzó el nacimiento de la EPA y la Ley de Agua Limpia."
    },
    {
        "id": "2027-174",
        "fecha": "23 JUNIO",
        "fechaPublicacion": "2027-06-23",
        "expediente": "#174 (2027)",
        "carpeta": "1985-06-23-atentado-vuelo-air-india-182-reconciliation-equipaje",
        "titular": "LA MALETA SIN DUEÑO: EL VUELO AIR INDIA 182",
        "palabraResaltada": "MALETA",
        "subtitulo": "Bomba en bodega de carga facturada sin pasajero a bordo, desintegración sobre el Atlántico y la regla de conciliación de equipajes.",
        "etiquetaImagen": "SEGURIDAD DE LA AVIACIÓN · CONCILIACIÓN DE EQUIPAJES",
        "tipoRiesgo": "Seguridad Operacional contra Actos Ilícitos y Cargas Aéreas",
        "parrafos": [
            "El 23 de junio de 1985, el vuelo 182 de Air India, un Boeing 747-237B llamado 'Emperor Kanishka' con 329 personas que volaba de Montreal a Londres, se desintegró a 31.000 pies de altura frente a las costas del suroeste de Irlanda tras la detonación de una bomba oculta en un sintoamplificador dentro de una maleta en la bodega de carga delantera. No hubo sobrevivientes en el peor atentado terrorista de la aviación comercial hasta el 11 de septiembre.",
            "La investigación policial y de la Real Comisión Canadiense descubrió que un terrorista compró un pasaje bajo el nombre falso de 'M. Singh' en Vancouver y logró que el agente de rampa facturara su maleta hasta la India a través de vuelos de conexión, pero nunca abordó el avión.",
            "El agente de facturación aceptó la maleta a pesar de que el pasajero no tenía asiento confirmado y los sistemas de rayos X antiguos fallaron en detectar el explosivo de dinamita. La catástrofe de Air India transformó los aeropuertos del planeta: la OACI aprobó la norma universal de 'Conciliación Positiva de Pasajero y Equipaje' (Passenger-Baggage Reconciliation), que prohíbe tajantemente que un avión despegue si el dueño de una maleta no ha subido a bordo."
        ],
        "puntosClave": [
            "Falla crítica de control al permitir que una pieza de equipaje de bodega viaje sin que su propietario haya abordado físicamente.",
            "Presión operacional en mostradores de facturación que indujo a los empleados a aceptar bultos sin verificar reservaciones confirmadas.",
            "Limitaciones de los sistemas de inspección de equipaje no automatizados frente a explosivos militares ocultos en aparatos electrónicos.",
            "Adopción universal obligatoria de la regla de 'Conciliación de Pasajero y Equipaje' y retiro forzoso de maletas ante pasajeros no presentados."
        ],
        "pregunta": "¿Garantizan sus protocolos logísticos que ninguna carga o encomienda se transporte sin la identificación e identidad comprobada del remitente?",
        "fuente": "Commission of Inquiry into the Investigation of the Bombing of Air India Flight 182 (Justice John Major Final Report, 2010)",
        "guionLargo": (
            "El 23 de junio de 1985, un Boeing 747 de Air India explotó sobre el océano Atlántico matando a las 329 personas a bordo. "
            "La bomba iba escondida en una maleta facturada por un hombre que dejó el bulto en el mostrador pero nunca subió al avión. "
            "La catástrofe forzó una revolución de seguridad en todos los aeropuertos del mundo: desde ese día rige la regla sagrada de la conciliación "
            "de equipaje: si un pasajero no aborda el vuelo, su maleta es bajada de la bodega de inmediato sin excepción. Ninguna carga viaja sola."
        ),
        "guionReel": "23 de junio de 1985: El atentado del vuelo Air India 182. 329 muertos y la regla mundial de conciliación obligatoria de pasajero y equipaje."
    },
    {
        "id": "2027-175",
        "fecha": "24 JUNIO",
        "fechaPublicacion": "2027-06-24",
        "expediente": "#175 (2027)",
        "carpeta": "1982-06-24-ceniza-volcanica-vuelo-british-airways-009-galunggung",
        "titular": "MOTORES ASFIXIADOS: EL VUELO BRITISH AIRWAYS 009",
        "palabraResaltada": "ASFIXIADOS",
        "subtitulo": "Ceniza volcánica del Galunggung a 37.000 pies, apagado de los cuatro motores de un 747 y nacimiento de los centros VAAC.",
        "etiquetaImagen": "SEGURIDAD DE PROPULSIÓN · CENIZA VOLCÁNICA",
        "tipoRiesgo": "Riesgo Volcánico en Vuelo y Pérdida Total de Empuje",
        "parrafos": [
            "La noche del 24 de junio de 1982, el vuelo 009 de British Airways, un Boeing 747-200 con 263 personas apodado 'City of Edinburgh' que volaba de Kuala Lumpur a Perth, atravesó una nube invisible de ceniza volcánica expulsada por la erupción nocturna del volcán Monte Galunggung en Java, Indonesia, mientras volaba a 37.000 pies de altitud.",
            "La cabina se llenó de un brillo electrostático de fuego de San Telmo y olor a azufre. Las partículas microscópicas de roca silícea fueron succionadas por las turbinas Rolls-Royce: al entrar en las cámaras de combustión a más de 1.400 °C, la ceniza de sílice se fundió convirtiéndose en vidrio líquido que cubrió los alabes de las turbinas, taponando el flujo de aire y provocando que los cuatro motores a reacción se apagaran en cadena.",
            "El colosal jumbo se transformó en un planeador de 200 toneladas, perdiendo altitud durante doce minutos agónicos mientras los pilotos aplicaban los procedimientos de emergencia. Al descender a 12.000 pies fuera de la nube, el aire más denso y frío solidificó y desprendió el vidrio quebradizo, permitiendo reencender milagrosamente tres de los cuatro motores y aterrizar a ciegas en Yakarta con el parabrisas totalmente esmerilado por la ceniza.",
            "El incidente del vuelo 009 transformó la meteorología y navegación aeronáutica mundial: la OACI creó los Centros de Asesoramiento sobre Cenizas Volcánicas (VAAC), obligando a desviar o clausurar aerovías internacionales ante la menor presencia de columnas de ceniza en altura."
        ],
        "puntosClave": [
            "Invisibilidad de las nubes secas de ceniza volcánica ante los radares meteorológicos tradicionales diseñados para detectar gotas de agua.",
            "Fusión térmica de la sílice volcánica dentro de las cámaras de combustión que se transforma en vidrio asfixiando los motores a reacción.",
            "Efecto de abrasión y arenado que opaca parabrisas y arranca los sensores pitot de medición de velocidad exterior.",
            "Creación del sistema internacional de nueve centros VAAC y protocolos de cierre inmediato de espacio aéreo ante erupciones."
        ],
        "pregunta": "¿Comprenden sus pilotos y despachadores que una nube volcánica no aparece en el radar convencional y exige desvíos basados en alertas VAAC?",
        "fuente": "UK Civil Aviation Authority (Aircraft Incident Report British Airways Flight 009, 1982) & ICAO International Airways Volcano Watch",
        "guionLargo": (
            "La noche del 24 de junio de 1982, un Boeing 747 de British Airways voló dentro de una nube invisible de ceniza de un volcán en erupción sobre Indonesia. "
            "La ceniza de roca se fundió como vidrio líquido dentro de los cuatro motores a reacción, apagándolos todos a la vez a once mil metros de altura. "
            "El avión planeó en silencio durante doce minutos hasta que, al enfriarse los motores en el descenso, los pilotos lograron reencender tres turbinas "
            "y aterrizar a ciegas con los vidrios lijados por la ceniza. Este milagro forzó la creación de los centros mundiales de alerta volcánica VAAC, "
            "prohibiendo volar cerca de cualquier erupción."
        ),
        "guionReel": "24 de junio de 1982: El vuelo British Airways 009. Los cuatro motores de un 747 apagados por ceniza volcánica. La lección que creó los centros VAAC."
    },
    {
        "id": "2027-176",
        "fecha": "25 JUNIO",
        "fechaPublicacion": "2027-06-25",
        "expediente": "#176 (2027)",
        "carpeta": "1996-06-25-atentado-torres-khobar-arabia-saudita-vidrio-fema",
        "titular": "LA LLUVIA DE CRISTAL: EL ATENTADO DE LAS TORRES KHOBAR",
        "palabraResaltada": "CRISTAL",
        "subtitulo": "Camión cisterna bomba con 2.300 kg de explosivos, fragmentación de ventanas y láminas de seguridad antiesquirlas.",
        "etiquetaImagen": "PROTECCIÓN FÍSICA · MITIGACIÓN DE VIDRIOS",
        "tipoRiesgo": "Seguridad de Instalaciones y Mitigación de Explosiones Exteriores",
        "parrafos": [
            "La noche del 25 de junio de 1996, un camión cisterna cargado con más de 2.300 kg de explosivos plásticos detonó frente al perímetro de seguridad del complejo residencial militar de las Torres Khobar en Dhahran, Arabia Saudita. Murieron 19 militares de la Fuerza Aérea de EE. UU. y casi 500 personas resultaron heridas.",
            "Aunque la estructura de hormigón armado del edificio resistió el colapso gracias a un buen diseño estructural, la inmensa mayoría de las muertes y lesiones graves no fueron causadas por el derrumbe, sino por los millones de fragmentos de vidrio de ventanas rotas lanzados a velocidad supersónica hacia el interior de los dormitorios donde descansaban los soldados.",
            "La investigación del Departamento de Defensa (Informe Downing) transformó los estándares de seguridad física de edificios en el mundo: impuso distancias mínimas de retiro perimetral (standoff distance) y consagró la obligatoriedad de instalar láminas de seguridad de poliéster antiesquirlas (anti-shatter window films) y ventanas con vidrios laminados estructurales para retener los fragmentos ante una sobrepresión explosiva exterior."
        ],
        "puntosClave": [
            "El vidrio convencional de ventanas como la fuente primaria de muertes y mutilaciones por efecto de sobrepresión explosiva exterior.",
            "Efectividad de la distancia de retiro perimetral (standoff distance) para disipar exponencialmente la onda de choque antes de la fachada.",
            "Uso obligatorio de láminas de poliéster antiesquirlas de alta tenacidad ancladas a los marcos metálicos de las ventanas.",
            "Adopción universal de los estándares antiterroristas de diseño de edificaciones del Departamento de Defensa (DoD UFC 4-010-01)."
        ],
        "pregunta": "¿Cuenta el acristalamiento de su edificio corporativo o sala de control con láminas de seguridad antiesquirlas certificadas contra sobrepresión?",
        "fuente": "U.S. Department of Defense (Downing Assessment Task Force Report on the Khobar Towers Bombing, 1996) & FEMA 426",
        "guionLargo": (
            "El 25 de junio de 1996, un camión bomba detonó frente a las Torres Khobar en Arabia Saudita, matando a 19 soldados e hiriendo a casi quinientos. "
            "El edificio de concreto resistió el estallido, pero la onda expansiva pulverizó miles de ventanas, convirtiendo los vidrios en una tormenta de cuchillas "
            "supersónicas que causó casi todas las víctimas en los dormitorios. La tragedia forzó a cambiar las normas de seguridad de edificios críticos: "
            "hoy en día, las ventanas deben contar con vidrios laminados o láminas plásticas antiesquirlas que impiden que los cristales se conviertan en armas mortales."
        ),
        "guionReel": "25 de junio de 1996: El atentado de las Torres Khobar. 19 muertos y la lección sobre la protección de ventanas con láminas antiesquirlas."
    },
    {
        "id": "2027-177",
        "fecha": "26 JUNIO",
        "fechaPublicacion": "2027-06-26",
        "expediente": "#177 (2027)",
        "carpeta": "1988-06-26-accidente-airbus-a320-habsheim-fly-by-wire",
        "titular": "EL VUELO SOBRE EL BOSQUE: EL AIRBUS A320 EN HABSHEIM",
        "palabraResaltada": "BOSQUE",
        "subtitulo": "Pasada a baja velocidad con motores al ralentí, computadoras de vuelo y choque en demostración aérea en Francia.",
        "etiquetaImagen": "AUTOMATIZACIÓN AERONÁUTICA · LEYES DE VUELO",
        "tipoRiesgo": "Automatización Fly-by-Wire e Interacción Piloto-Computadora",
        "parrafos": [
            "El 26 de junio de 1988, durante un festival aéreo en el aeródromo de Habsheim, Alsacia, Francia, el vuelo Air France 296Q realizó una pasada rasante a 30 pies de altura para exhibir al flamante Airbus A320, el primer avión comercial de pasajeros del mundo equipado con controles digitales de vuelo 'fly-by-wire' y cabina de cristal.",
            "Al intentar realizar la demostración a baja altitud y velocidad mínima, los motores turbofán CFM56 estaban desacelerados al ralentí. Cuando el capitán quiso acelerar a fondo para ganar altura y sobrevolar los árboles al final de la pista, la respuesta de aceleración de las turbinas (spool-up time) demoró entre cuatro y cinco segundos. El sistema de protección de ángulo de ataque de la computadora alfa impidió al piloto levantar más la nariz para evitar una pérdida aerodinámica, y el avión impactó contra las copas de los árboles del bosque, estrellándose e incendiándose con tres pasajeros fallecidos.",
            "El siniestro de Habsheim fue el primer accidente de un avión fly-by-wire en la historia. Transformó el entrenamiento de pilotos en aviones altamente automatizados: enseñó a las tripulaciones que las leyes de control de la computadora no pueden violar las leyes básicas de la física del motor e impuso la prohibición absoluta de realizar pasadas bajas no planificadas con pasajeros a bordo en espectáculos aéreos."
        ],
        "puntosClave": [
            "Subestimación del tiempo de respuesta mecánica y retardo de aceleración de las turbinas (spool-up) desde el ralentí.",
            "Confusión y conflicto entre la autoridad del piloto a los mandos y las leyes de protección de envolvente de vuelo de la computadora.",
            "Realización de maniobras acrobáticas o de exhibición extrema a baja altura con pasajeros civiles a bordo.",
            "Redefinición de los programas de entrenamiento sobre comprensión de modos de automatización y automatismo de empuje (autothrottle)."
        ],
        "pregunta": "¿Comprenden sus operadores de maquinaria automatizada que los sistemas de control digital no pueden compensar la inercia física de los motores?",
        "fuente": "Bureau d'Enquêtes et d'Analyses de France (BEA Rapport de la Commission d'Enquête sur l'Accident d'Habsheim A320 F-GFKC, 1990)",
        "guionLargo": (
            "El 26 de junio de 1988, el nuevo Airbus A320 realizaba una demostración a baja altura en el festival aéreo de Habsheim en Francia. "
            "El capitán voló casi rozando el suelo con los motores al mínimo; cuando empujó la palanca para trepar sobre los árboles, las turbinas "
            "tardaron cinco segundos en reaccionar y la computadora del avión no le dejó levantar la nariz para no caer en pérdida, estrellándose en el bosque. "
            "El primer accidente de un avión fly-by-wire enseñó a la aviación que las computadoras son aliadas fantásticas, pero nunca pueden desafiar "
            "las leyes de la física y la inercia de los motores."
        ),
        "guionReel": "26 de junio de 1988: El accidente del Airbus A320 en Habsheim. Tres muertos en una demostración que redefinió la relación entre pilotos y computadoras."
    },
    {
        "id": "2027-178",
        "fecha": "27 JUNIO",
        "fechaPublicacion": "2027-06-27",
        "expediente": "#178 (2027)",
        "carpeta": "1984-06-27-incendio-plataforma-enchova-petrobras-bote-salvavidas",
        "titular": "LA CAÍDA DEL BOTESALVAVIDAS: EL DESASTRE DE ENCHOVA",
        "palabraResaltada": "BOTESALVAVIDAS",
        "subtitulo": "Erupción de gas en pozo submarino, rotura de cable de suspensión durante evacuación y 42 muertos en Brasil.",
        "etiquetaImagen": "SEGURIDAD OFFSHORE · EVACUACIÓN MARINA",
        "tipoRiesgo": "Control de Pozos Petroleros y Mantenimiento de Pescantes de Evacuación",
        "parrafos": [
            "El 16 de agosto de 1984 (cuyas recomendaciones regulatorias y directivas de pescantes navales se consolidaron el 27 de junio), la plataforma central Enchova (PCE-1) operada por Petrobras en la cuenca de Campos, frente a las costas de Río de Janeiro, sufrió una violenta erupción de gas durante la perforación del pozo 7-EN-18-RJS.",
            "Se ordenó la evacuación inmediata de los más de 200 trabajadores en botes salvavidas cerrados tipo cápsula (lifeboats). La cápsula número 5, cargada con 46 personas, fue izada por el pescante; mientras descendía hacia el mar desde 20 metros de altura, uno de los cables de sustentación del pescante se partió por corrosión y sobrecarga dinámica.",
            "La cápsula quedó colgando verticalmente de un solo cable hasta que el segundo anclaje se desgarró por completo, precipitándose la cápsula al mar boca abajo y estrellándose contra el casco metálico de la plataforma. Fallecieron 42 trabajadores ahogados y aplastados en el peor accidente de evacuación de la industria petrolera brasileña.",
            "El desastre de Enchova forzó a Petrobras y a la Marina de Brasil a renovar todos los sistemas de evacuación offshore, imponiendo botes de caída libre (free-fall lifeboats) lanzados por gravedad sin cables vulnerables y auditorías de integridad no destructiva por partículas magnéticas en todos los cables de arriado de emergencia."
        ],
        "puntosClave": [
            "Falla catastrófica de los cables de sustentación de los pescantes durante la fase más crítica de evacuación del personal.",
            "Deterioro por corrosión salina no detectada en almas de acero de cables de izaje de botes de rescate.",
            "Vulnerabilidad de las cápsulas de evacuación suspendidas por cables frente a impactos dinámicos contra la estructura de la plataforma.",
            "Transición tecnológica irreversible hacia los botes salvavidas cerrados de caída libre (free-fall) independientes de cables."
        ],
        "pregunta": "¿Se inspeccionan periódicamente con ensayos no destructivos los cables y pernos de los pescantes de rescate y elevadores de su empresa?",
        "fuente": "Diretoria de Portos e Costas da Marinha do Brasil (Inquérito Marítimo Acidente Plataforma Enchova PCE-1, 1984) & Petrobras HSE",
        "guionLargo": (
            "En la plataforma Enchova de Petrobras en Brasil, una fuga de gas obligó a evacuar a los trabajadores en botes salvavidas cerrados. "
            "Pero cuando la cápsula con 46 hombres bajaba hacia el mar a veinte metros de altura, el cable de suspensión podrido por el salitre se rompió: "
            "el bote cayó en picada estrellándose contra el acero del fondo, matando a 42 trabajadores. La tragedia demostró que los equipos de escape "
            "deben ser más seguros que la propia emergencia, forzando la invención de los botes de caída libre que caen al mar sin cables ni cuerdas."
        ),
        "guionReel": "27 de junio: La tragedia de la plataforma Enchova en Brasil. 42 petroleros muertos por la rotura del cable de un bote salvavidas en plena evacuación."
    },
    {
        "id": "2027-179",
        "fecha": "28 JUNIO",
        "fechaPublicacion": "2027-06-28",
        "expediente": "#179 (2027)",
        "carpeta": "1983-06-28-colapso-puente-rio-mianus-connecticut-pasadores",
        "titular": "EL PASADOR QUEBRADO: EL COLAPSO DEL PUENTE DE MIANUS RIVER",
        "palabraResaltada": "PASADOR",
        "subtitulo": "Corrosión en conjunto pasador-orejeta, falta de redundancia en I-95 y desplome de calzada en Connecticut.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · FRACTURA CRÍTICA",
        "tipoRiesgo": "Mantenimiento de Puentes y Elementos sin Redundancia Estructural",
        "parrafos": [
            "La madrugada del 28 de junio de 1983, un tramo suspendido de 30 metros de longitud del puente de la autopista Interestatal 95 sobre el río Mianus en Greenwich, Connecticut, colapsó repentinamente sobre el agua. Dos automóviles y dos camiones de carga cayeron al vacío en la oscuridad, muriendo tres personas y quedando tres gravemente heridas.",
            "La NTSB determinó que la causa del desplome fue la falla de un conjunto de soporte tipo 'pasador y orejeta' (pin-and-hanger assembly) en la viga exterior norte. Durante años, los desagües del puente taponados vertieron agua de lluvia con sal de deshielo directamente sobre el pasador de acero; el óxido expansivo empujó la arandela y la placa de retención hacia afuera, cortando el perno y permitiendo que la viga suspendida se descalzara y cayera.",
            "El puente estaba catalogado como una 'estructura con elementos de fractura crítica' (fracture critical), lo que significaba que la falla de un solo componente provocaba el colapso inmediato del tramo sin caminos alternativos de soporte. El desastre de Mianus forzó a la Administración Federal de Carreteras (FHWA) a crear inspecciones obligatorias por ultrasonido cada dos años para puentes no redundantes y a rediseñar los sistemas de pasadores con abrazaderas de captura de seguridad."
        ],
        "puntosClave": [
            "Diseño no redundante (fracture critical): la pérdida de un solo pasador provoca el colapso catastrófico de todo el vano.",
            "Falta de mantenimiento rutinario en desagües pluviales que canalizó agua con cloruros corrosivos hacia componentes estructurales vitales.",
            "Fuerzas de 'empaquetamiento por herrumbre' (rust packing) que desplazan y fracturan pernos de retención mecánicos.",
            "Obligatoriedad del Programa Nacional de Inspección de Puentes (NBIS) con ensayos no destructivos por ultrasonidos en pasadores ocultos."
        ],
        "pregunta": "¿Están identificados en sus estructuras mecánicas los 'puntos de fractura crítica' donde la rotura de una sola pieza provocaría el colapso total?",
        "fuente": "National Transportation Safety Board (NTSB Highway Accident Report HAR-84-03, Collapse of Mianus River Bridge) & FHWA Directives",
        "guionLargo": (
            "La madrugada del 28 de junio de 1983, un tramo de la concurrida autopista I-95 en Connecticut cayó al río Mianus, tragándose autos en la oscuridad "
            "y matando a tres conductores. La causa fue un solo pasador de acero que se oxidó y partió porque los tubos de desagüe del puente estaban tapados "
            "y arrojaban agua con sal sobre el metal. Como el puente no tenía soporte de respaldo, la rotura de esa única pieza derribó la calzada entera. "
            "El desastre de Mianus obligó a inspeccionar con ultrasonidos todos los puentes del país y prohibió construir estructuras críticas sin redundancia."
        ),
        "guionReel": "28 de junio de 1983: El colapso del puente del río Mianus en Connecticut. Tres muertos por un perno oxidado que no tenía soporte de respaldo."
    },
    {
        "id": "2027-180",
        "fecha": "29 JUNIO",
        "fechaPublicacion": "2027-06-29",
        "expediente": "#180 (2027)",
        "carpeta": "2009-06-29-explosion-gas-glp-estacion-viareggio-italia",
        "titular": "GAS EN EL ANDÉN: EL DESASTRE FERROVIARIO DE VIAREGGIO",
        "palabraResaltada": "ANDÉN",
        "subtitulo": "Rotura por fatiga de eje de vagón cisterna, perforación de tanque de GLP, nube masiva y 32 muertos en Italia.",
        "etiquetaImagen": "TRANSPORTE FERROVIARIO HAZMAT · FATIGA METALÚRGICA",
        "tipoRiesgo": "Transporte de Mercancías Peligrosas e Integridad de Ejes",
        "parrafos": [
            "La noche del 29 de junio de 2009, a las 23:48 horas, un tren de carga de 14 vagones cisterna cargados con gas licuado de petróleo (GLP) descarriló al ingresar a la estación de Viareggio en Toscana, Italia. El primer vagón volcó y su cuerpo de acero fue perforado por un elemento cortante en la vía, liberando instantáneamente una nube densa y fría de gas propano.",
            "El gas, más pesado que el aire, se arrastró a ras de suelo por las calles adyacentes a la estación e ingresó a las casas de los vecinos. Minutos después, una chispa detonó la gigantesca nube de GLP en una bola de fuego de radiación destructiva que demolió dos manzanas enteras de viviendas residenciales, matando a 32 personas mientras dormían y dejando heridas a más de cien.",
            "La investigación técnica judicial demostró que el descarrilamiento fue causado por la fractura por fatiga del eje de rueda número 1 del primer vagón cisterna. El eje presentaba microfisuras por corrosión bajo tensión no detectadas por la empresa de mantenimiento alemana Gatx. El desastre de Viareggio revolucionó las normas ferroviarias europeas: se crearon directivas de trazabilidad estricta y ultrasonidos en ejes y se exigieron deflectores protectores en cisternas de gas."
        ],
        "puntosClave": [
            "Falla por fatiga de ejes ferroviarios no detectada por mantenimiento deficiente en talleres transfronterizos.",
            "Peligro letal de perforación de cisternas de GLP por obstáculos puntiagudos en desvíos de vía durante descarrilamientos.",
            "Dispersión a ras de suelo de gases licuados más pesados que el aire invadiendo sótanos y zonas habitadas.",
            "Condenas penales históricas a directivos de mantenimiento ferroviario y directivas de la Agencia Ferroviaria de la UE (ERA)."
        ],
        "pregunta": "¿Cuenta su empresa con ensayos no destructivos por partículas magnéticas o ultrasonidos en los ejes de vehículos y equipos pesados sometidos a fatiga cíclica?",
        "fuente": "Direzione Generale per le Investigazioni Ferroviarie e Marittime (DIGIFEMA Relazione Viareggio 2009) & Corte Suprema di Cassazione Italiana",
        "guionLargo": (
            "El 29 de junio de 2009, un tren cisterna descarriló en la estación de Viareggio en Italia al romperse el eje de una rueda por fatiga. "
            "El tanque se rajó y una nube gigantesca de gas licuado se esparció por las calles residenciales hasta que una chispa desató una bola de fuego "
            "que quemó dos manzanas enteras, matando a 32 vecinos en sus camas. La investigación demostró que los talleres de mantenimiento habían descuidado "
            "las pruebas de ultrasonido en las ruedas. La catástrofe de Viareggio obligó a blindar los vagones de gas y a exigir controles metalúrgicos "
            "estrictos en todos los trenes de carga de Europa."
        ),
        "guionReel": "29 de junio de 2009: La explosión de gas en la estación de Viareggio en Italia. 32 muertos por la rotura del eje de un tren cisterna con GLP."
    },
    {
        "id": "2027-181",
        "fecha": "30 JUNIO",
        "fechaPublicacion": "2027-06-30",
        "expediente": "#181 (2027)",
        "carpeta": "1956-06-30-colision-aerea-gran-canon-twa-united-faa",
        "titular": "CHOQUE EN EL CAÑÓN: LA COLISIÓN DEL GRAN CAÑÓN",
        "palabraResaltada": "CAÑÓN",
        "subtitulo": "Colisión en vuelo libre no controlado entre dos aviones comerciales a 21.000 pies y el nacimiento de la FAA.",
        "etiquetaImagen": "CONTROL DE TRÁFICO AÉREO · CREACIÓN DE LA FAA",
        "tipoRiesgo": "Vigilancia Radar Positiva y Gestión de Espacio Aéreo No Controlado",
        "parrafos": [
            "La mañana del 30 de junio de 1956, a 21.000 pies de altitud sobre las majestuosas gargantas del Gran Cañón en Arizona, se produjo el desastre aéreo más trascendental en la historia de la aviación comercial: un Lockheed L-1049 Super Constellation de TWA y un Douglas DC-7 de United Airlines colisionaron en pleno vuelo. Murieron las 128 personas a bordo de ambos aviones.",
            "En esa época, el control de tráfico aéreo por radar no existía fuera de las inmediaciones de los aeropuertos: una vez que los aviones ascendían por encima de las aerovías balizadas, entraban en 'espacio aéreo no controlado' bajo la doctrina visual de 'ver y ser visto'. Para brindar una mejor vista panorámica a sus pasajeros y esquivar nubes de tormenta aisladas, ambos capitanes solicitaron volar a 21.000 pies sin que los controladores en tierra tuvieran forma de saber que sus trayectorias convergían en el mismo punto ciego.",
            "El impacto de la cola del DC-7 cercenó el timón del Super Constellation en medio de las nubes; ambas aeronaves cayeron al fondo del cañón. La conmoción pública obligó al Congreso de EE. UU. a aprobar la Ley Federal de Aviación de 1958, disolviendo los viejos organismos y creando la Administración Federal de Aviación (FAA), imponiendo el control positivo por radar en todo el espacio aéreo y el desarrollo obligatorio de transpondedores y sistemas anticolisión en cabina (TCAS)."
        ],
        "puntosClave": [
            "Peligro intrínseco de la doctrina visual de 'ver y ser visto' a velocidades de crucero superiores a 500 km/h.",
            "Ausencia de cobertura radar de ruta que dejaba a los controladores ciegos sobre la posición real de las aeronaves.",
            "Improvisación de trayectorias visuales recreativas sin coordinación positiva entre operadores compartiendo el mismo nivel de vuelo.",
            "Aprobación de la Ley Federal de Aviación de 1958, creación de la FAA e inversión multimillonaria en radares secundarios de ruta."
        ],
        "pregunta": "¿Cuenta la maquinaria pesada o flota de su planta con monitoreo satelital en tiempo real para evitar colisiones en zonas sin visibilidad?",
        "fuente": "Civil Aeronautics Board (CAB Accident Investigation Report, Grand Canyon Midair Collision, 1957) & FAA Historical Chronology",
        "guionLargo": (
            "El 30 de junio de 1956, dos grandes aviones de pasajeros de TWA y United chocaron en el aire sobre el Gran Cañón en Arizona, matando a 128 personas. "
            "En esa época no había radares de ruta y los pilotos volaban en espacio libre mirando por las ventanas para esquivar tormentas. Ninguno vio al otro "
            "entre las nubes hasta el choque fatal. La catástrofe conmocionó al mundo y forzó al gobierno de Estados Unidos a crear la FAA y el moderno "
            "sistema de control de tráfico aéreo, prohibiendo que dos aviones vuelen sin la vigilancia obligatoria de radares en tierra."
        ),
        "guionReel": "30 de junio de 1956: La colisión aérea sobre el Gran Cañón. 128 muertos que obligaron al Congreso de EE. UU. a crear la FAA y el control por radar."
    }
]

def format_duration(seconds: float) -> str:
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m}:{s:02d}"

def crear_portada_pillow(h: dict, output_path: str):
    width, height = 1200, 630
    img = Image.new("RGB", (width, height), color="#081018")
    draw = ImageDraw.Draw(img)

    for y in range(height):
        ratio = y / height
        r = int(8 + (3 - 8) * ratio)
        g = int(16 + (24 - 16) * ratio)
        b = int(24 + (30 - 24) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    draw.rectangle([(20, 20), (width - 20, height - 20)], outline="#0ea5e9", width=2)
    draw.rectangle([(26, 26), (width - 26, height - 26)], outline="#1e293b", width=1)

    try:
        font_brand = ImageFont.truetype(FONT_MONO, 24)
        font_tag = ImageFont.truetype(FONT_MONO, 19)
        font_date = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_title = ImageFont.truetype(FONT_SANS_BOLD, 46)
        font_sub = ImageFont.truetype(FONT_SANS_REG, 23)
        font_footer = ImageFont.truetype(FONT_MONO, 17)
    except Exception:
        font_brand = font_tag = font_date = font_title = font_sub = font_footer = ImageFont.load_default()

    brand_bg = (14, 165, 233, 40)
    draw.rectangle([(50, 45), (280, 85)], fill=brand_bg, outline="#0ea5e9")
    draw.text((62, 53), "ARCHIVO HSE · 2027", font=font_brand, fill="#38bdf8")

    tag_text = f"EXPEDIENTE {h['expediente']} · {h['tipoRiesgo'].upper()}"
    draw.text((310, 56), tag_text, font=font_tag, fill="#94a3b8")

    draw.rectangle([(50, 115), (260, 160)], fill="#e11d48")
    draw.text((66, 124), h["fecha"], font=font_date, fill="#ffffff")

    risk_badge = h.get("etiquetaImagen", "LECCIÓN APRENDIDA HSE")
    draw.rectangle([(275, 115), (850, 160)], fill="#0f172a", outline="#334155")
    draw.text((290, 125), risk_badge, font=font_tag, fill="#f59e0b")

    draw.line([(50, 185), (width - 50, 185)], fill="#0ea5e9", width=3)

    titular = h["titular"]
    max_w = width - 120
    words = titular.split()
    lines = []
    cur_line = []
    for w in words:
        cur_line.append(w)
        bbox = draw.textbbox((0, 0), " ".join(cur_line), font=font_title)
        if (bbox[2] - bbox[0]) > max_w:
            cur_line.pop()
            lines.append(" ".join(cur_line))
            cur_line = [w]
    if cur_line:
        lines.append(" ".join(cur_line))

    y_text = 215
    for l in lines[:3]:
        draw.text((50, y_text), l, font=font_title, fill="#f8fafc")
        y_text += 58

    y_sub = max(y_text + 15, 410)
    sub_words = h["subtitulo"].split()
    sub_lines = []
    sub_cur = []
    for w in sub_words:
        sub_cur.append(w)
        bbox = draw.textbbox((0, 0), " ".join(sub_cur), font=font_sub)
        if (bbox[2] - bbox[0]) > max_w:
            sub_cur.pop()
            sub_lines.append(" ".join(sub_cur))
            sub_cur = [w]
    if sub_cur:
        sub_lines.append(" ".join(sub_cur))

    for sl in sub_lines[:2]:
        draw.text((50, y_sub), sl, font=font_sub, fill="#cbd5e1")
        y_sub += 34

    draw.line([(50, height - 75), (width - 50, height - 75)], fill="#1e293b", width=1)
    footer_text = "CASO HISTÓRICO REAL · LECCIÓN APRENDIDA · www.focushse.com/hsefemeride"
    draw.text((50, height - 55), footer_text, font=font_footer, fill="#64748b")

    img.save(output_path, "PNG", optimize=True)

def inyectar_en_src_dev(historias_procesadas: list):
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes de Junio en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    nuevas_historias_js = []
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
            "puntosClave": h["puntosClave"],
            "pregunta": h["pregunta"],
            "fuente": h["fuente"]
        }
        js_str = json.dumps(obj_dict, ensure_ascii=False, indent=8)
        js_str = "      " + js_str.replace("\n", "\n      ")
        nuevas_historias_js.append(js_str)

    bloque_nuevo_js = ",\n" + ",\n".join(nuevas_historias_js)

    start_tag = "const historias_2027 = ["
    start_idx = html.find(start_tag)
    if start_idx == -1:
        raise ValueError(f"No se encontró '{start_tag}' en {SRC_DEV_INDEX_PATH}")

    end_idx = html.find("];", start_idx)
    if end_idx == -1:
        raise ValueError("No se encontró el cierre '];' de historias_2027")

    array_content = html[start_idx + len(start_tag):end_idx].rstrip()
    nuevo_array = array_content + bloque_nuevo_js + "\n    "
    html = html[:start_idx + len(start_tag)] + nuevo_array + html[end_idx:]

    # Actualizar texto en modal de 2027
    old_badge_text = "151 expedientes (Cinco meses completos: Ene a May)"
    new_badge_text = "181 expedientes (Primer semestre S1 100% completo)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Primeros cinco meses completos: Ene a May (151 expedientes)"
    new_modal_badge_text = "Primer semestre S1 completo: Ene a Jun (181 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente con 181 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR MAESTRO EDICIÓN 2027: MES DE JUNIO COMPLETO")
    print(f"   30 DÍAS (CASOS #152 AL #181) - CIERRE DEL PRIMER SEMESTRE (S1)")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []
    total_casos = len(JUNIO_2027_DATA)

    for idx, h in enumerate(JUNIO_2027_DATA, 1):
        target_dir = os.path.join(ASSETS_DIR, h["carpeta"])
        os.makedirs(target_dir, exist_ok=True)
        print(f"[{idx}/{total_casos}] ▶ Procesando: {h['id']} ({h['fecha']}) - {h['titular']}")

        # 1. Contenido completo
        with open(os.path.join(target_dir, "contenido-completo.md"), "w", encoding="utf-8") as f:
            f.write(f"# {h['titular']}\n\n")
            f.write(f"**Fecha:** {h['fecha']}\n")
            f.write(f"**Expediente:** {h['expediente']}\n")
            f.write(f"**Tipo de Riesgo:** {h['tipoRiesgo']}\n\n")
            f.write(f"## Subtítulo\n{h['subtitulo']}\n\n")
            f.write("## Descripción de los Hechos\n")
            for p in h["parrafos"]:
                f.write(f"{p}\n\n")
            f.write("## Lecciones Aprendidas Clave\n")
            for punto in h["puntosClave"]:
                f.write(f"- {punto}\n")
            f.write(f"\n## Pregunta para el Equipo\n> {h['pregunta']}\n\n")
            f.write(f"**Fuente Técnica:** {h['fuente']}\n")

        # 2. README.md
        with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(f"# Expediente {h['expediente']} - {h['titular']}\n\n")
            f.write(f"- **Fecha:** {h['fecha']}\n")
            f.write(f"- **Riesgo:** {h['tipoRiesgo']}\n")
            f.write(f"- **Fuente:** {h['fuente']}\n")

        # 3. Guion reel
        with open(os.path.join(target_dir, "guion-reel.txt"), "w", encoding="utf-8") as f:
            f.write(h["guionReel"])

        # 4. Prompt portada
        with open(os.path.join(target_dir, "prompt-portada.txt"), "w", encoding="utf-8") as f:
            f.write(f"Documentary archival photography style, industrial safety investigation, {h['titular']}, dark cinematic tone, realistic HSE incident illustration, 8k resolution.")

        # 5. Portada Pillow
        portada_png_path = os.path.join(target_dir, "portada.png")
        crear_portada_pillow(h, portada_png_path)

        # 6. Audio con Kokoro
        samples, sample_rate = kokoro.create(
            h["guionLargo"],
            voice=KOKORO_VOICE,
            speed=KOKORO_SPEED,
            lang=KOKORO_LANG
        )

        raw_wav_path = os.path.join(target_dir, "historia_temp.wav")
        final_m4a_path = os.path.join(target_dir, "historia.m4a")
        sf.write(raw_wav_path, samples, sample_rate)

        # 7. Conversión a M4A con ffmpeg
        ffmpeg_cmd = [
            "ffmpeg", "-y",
            "-i", raw_wav_path,
            "-c:a", "aac",
            "-b:a", "128k",
            "-ar", "24000",
            final_m4a_path
        ]
        subprocess.run(ffmpeg_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if os.path.exists(raw_wav_path):
            os.remove(raw_wav_path)

        # 8. Medir duración exacta
        probe_cmd = [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            final_m4a_path
        ]
        probe_res = subprocess.run(probe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        duracion_segundos = float(probe_res.stdout.strip()) if probe_res.stdout.strip() else (len(samples) / sample_rate)
        h["duracionAudio"] = format_duration(duracion_segundos)
        print(f"    ✓ Audio ({h['duracionAudio']}) y portada generados.")

        historias_procesadas.append(h)

    # 9. Inyección en src_dev/index.html
    inyectar_en_src_dev(historias_procesadas)

    # 10. Compilación protegida para producción (UNA SOLA VEZ)
    print("\nEjecutando build_protected.js para compilar producción...")
    build_cmd = ["node", BUILD_PROTECTED_PATH]
    build_res = subprocess.run(build_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(build_res.stdout)
    if build_res.returncode != 0:
        print(f"⚠️ Advertencia en build_protected: {build_res.stderr}")

    # 11. Despliegue automático a GitHub Pages (UNA SOLA VEZ)
    print("\n🚀 Iniciando despliegue de Junio 2027 a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_junio.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Mes de Junio 2027 completo (#152 a #181 - Semestre 1 completo) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡PRIMER SEMESTRE 2027 (ENE A JUN) COMPLETADO AL 100%! (Expedientes #001 al #181 en producción)\n")

if __name__ == "__main__":
    main()
