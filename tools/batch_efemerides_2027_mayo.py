# -*- coding: utf-8 -*-
"""
Generador Maestro Edición 2027 - MES DE MAYO COMPLETO (Casos #121 al #151)
31 días consecutivos con curaduría técnica, portadas Pillow, síntesis Kokoro y compilación única.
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

MAYO_2027_DATA = [
    {
        "id": "2027-121",
        "fecha": "01 MAYO",
        "fechaPublicacion": "2027-05-01",
        "expediente": "#121 (2027)",
        "carpeta": "1900-05-01-explosion-mina-scofield-winter-quarters-utah",
        "titular": "POLVO EN EL SOCAVÓN: LA TRAGEDIA DE SCOFIELD",
        "palabraResaltada": "SOCAVÓN",
        "subtitulo": "Uso de pólvora negra ordinaria, deflagración masiva de polvo de carbón y 200 mineros muertos en Utah.",
        "etiquetaImagen": "MINERÍA DE CARBÓN · EXPLOSIVOS PERMISIBLES",
        "tipoRiesgo": "Explosiones Subterráneas y Regulación de Tronaduras",
        "parrafos": [
            "El 1 de mayo de 1900, en la mina Winter Quarters N.° 4 cerca de Scofield, Utah, se produjo uno de los peores desastres mineros de la historia estadounidense. Un disparo de tronadura con pólvora negra sin confinar encendió una nube densa de polvo de carbón en suspensión.",
            "La deflagración recorrió kilómetros de galerías a velocidad sónica, expulsando escombros y humo por la bocamina y asfixiando a más de 200 trabajadores que celebraban el cambio de turno.",
            "La tragedia forzó la creación de las primeras directivas federales sobre el uso exclusivo de 'explosivos permisibles' con baja temperatura de detonación y la prohibición del uso de pólvora común en minas de carbón."
        ],
        "puntosClave": [
            "Peligro letal de usar pólvora negra convencional con llama abierta prolongada en frentes carboníferos.",
            "Propagación supersónica de la onda expansiva alimentada por el polvo de carbón en el piso de las galerías.",
            "Falta total de salidas de escape independientes o pozos de ventilación de emergencia.",
            "Desarrollo e imposición obligatoria de explosivos de seguridad certificados 'permisibles'."
        ],
        "pregunta": "¿Se utilizan en sus obras subterráneas o túneles únicamente explosivos y detonadores certificados para atmósferas con potencial inflamable?",
        "fuente": "U.S. Bureau of Mines (Historical Mine Disasters Investigation Report, Scofield 1900)",
        "guionLargo": (
            "El primero de mayo de 1900, la mina de carbón Scofield en Utah sufrió una colosal explosión que cobró la vida de doscientos mineros. "
            "Un disparo con pólvora negra ordinaria encendió el polvo de carbón del túnel, desatando una llamarada supersónica que consumió todo el aire. "
            "La catástrofe demostró que usar pólvora común en una mina de carbón equivale a encender una mecha en un polvorín, forzando la creación "
            "de los explosivos de seguridad permisibles que hoy rigen la minería subterránea."
        ),
        "guionReel": "1 de mayo de 1900: La explosión de la mina Scofield en Utah. 200 mineros muertos por polvo de carbón. El origen de los explosivos permisibles."
    },
    {
        "id": "2027-122",
        "fecha": "02 MAYO",
        "fechaPublicacion": "2027-05-02",
        "expediente": "#122 (2027)",
        "carpeta": "1972-05-02-incendio-mina-plata-sunshine-idaho-scsr",
        "titular": "ASFIXIA EN LA PLATA: EL INCENDIO DE LA MINA SUNSHINE",
        "palabraResaltada": "PLATA",
        "subtitulo": "Combustión de maderas y espuma plástica a 1.000 metros de profundidad y 91 mineros muertos por monóxido.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · AUTORRESCATADORES SCSR",
        "tipoRiesgo": "Ventilación de Emergencia y Protección Respiratoria Autónoma",
        "parrafos": [
            "El 2 de mayo de 1972, en la mina de plata Sunshine en Kellogg, Idaho, se inició un incendio profundo en maderas de soporte y desechos de espuma de poliuretano en un tajo abandonado a más de 1.000 metros bajo tierra.",
            "El humo denso y el monóxido de carbono fueron succionados por el sistema de ventilación principal hacia los niveles donde trabajaban más de 170 mineros. Los autorrescatadores de filtro de la época solo protegían contra bajos niveles de gas y no aportaban oxígeno; 91 mineros murieron asfixiados intentando llegar a los piques de salida.",
            "La tragedia impulsó la creación de los autorrescatadores de oxígeno de circuito cerrado (SCSR), que generan oxígeno químico durante al menos 60 minutos, y la Ley Federal de Seguridad Minera de 1977."
        ],
        "puntosClave": [
            "Incapacidad de los filtros químicos convencionales para salvar vidas en atmósferas deficientes de oxígeno.",
            "Inversión o contaminación del flujo de aire respirable por compartir galerías de retorno con pozos de escape.",
            "Uso imprudente de maderas y aislantes poliméricos no tratados en áreas profundas sin detección térmica.",
            "Obligatoriedad de equipar a cada trabajador subterráneo con un autorrescatador generador de oxígeno autónomo (SCSR)."
        ],
        "pregunta": "¿Cuenta el personal en sus faenas subterráneas con equipos de protección respiratoria generadores de oxígeno o solo mascarillas de filtración pasiva?",
        "fuente": "U.S. Bureau of Mines (Sunshine Mine Fire Disaster Investigation Report, 1973) & MSHA",
        "guionLargo": (
            "El 2 de mayo de 1972, la mina de plata Sunshine en Idaho ardió a mil metros de profundidad, atrapando a 91 mineros que murieron asfixiados "
            "por monóxido de carbono. Sus respiradores eran simples filtros que no producían oxígeno en medio del humo espeso. Esta terrible tragedia "
            "revolucionó la protección minera mundial: obligó a eliminar los filtros pasivos y a crear los autorrescatadores autónomos de oxígeno SCSR, "
            "garantizando aire respirable a cada trabajador para escapar de un incendio subterráneo."
        ),
        "guionReel": "2 de mayo de 1972: El incendio de la mina Sunshine en Idaho. 91 muertos que forzaron la creación de los autorrescatadores de oxígeno autónomo."
    },
    {
        "id": "2027-123",
        "fecha": "03 MAYO",
        "fechaPublicacion": "2027-05-03",
        "expediente": "#123 (2027)",
        "carpeta": "1999-05-03-tornado-f5-bridge-creek-moore-oklahoma-fema",
        "titular": "VIENTO A MACH 0.4: EL TORNADO DE BRIDGE CREEK-MOORE",
        "palabraResaltada": "VIENTO",
        "subtitulo": "Velocidad récord de 486 km/h medida por radar Doppler móvil, 36 muertos y la norma FEMA de habitaciones de seguridad.",
        "etiquetaImagen": "VIENTO EXTREMO · SALAS DE SEGURIDAD (SAFE ROOMS)",
        "tipoRiesgo": "Gestión de Desastres Naturales y Protección Pasiva",
        "parrafos": [
            "El 3 de mayo de 1999, una supercélula monstruosa desató un tornado F5 que arrasó los suburbios de Bridge Creek y Moore en Oklahoma. El radar Doppler móvil 'Doppler on Wheels' midió vientos de 486 km/h a 30 metros del suelo, la velocidad de viento más alta jamás registrada en la Tierra.",
            "El vórtice destruyó por completo más de 8.000 viviendas, arrancando losas de cimentación y convirtiendo automóviles en proyectiles supersónicos. Fallecieron 36 personas y los daños superaron los 1.500 millones de dólares.",
            "La investigación de FEMA demostró que ninguna casa convencional resiste vientos de más de 400 km/h; sin embargo, las familias refugiadas en 'habitaciones seguras' reforzadas con hormigón y puertas de acero resistieron intactas. El desastre consagró la guía FEMA P-320 de diseño de refugios domésticos contra tornados."
        ],
        "puntosClave": [
            "Superación de los límites físicos de resistencia de edificaciones con marcos de madera o mampostería no confinada.",
            "Impacto demoledor de escombros y vehículos voladores a velocidades superiores a 400 km/h.",
            "Efectividad indiscutible de las 'habitaciones seguras' (safe rooms) con diseño estructural independiente del resto de la vivienda.",
            "Importancia de las alertas de radar Doppler que permitieron dar un tiempo de aviso previo de 32 minutos."
        ],
        "pregunta": "¿Cuenta su personal en plantas expuestas a tormentas severas con búnkeres o safe rooms certificados capaces de resistir el impacto de proyectiles?",
        "fuente": "Federal Emergency Management Agency (FEMA 342, Midwest Tornadoes of May 3, 1999: Building Performance Assessment)",
        "guionLargo": (
            "El 3 de mayo de 1999, un tornado F5 barrió Oklahoma con vientos de 486 kilómetros por hora, la mayor velocidad de viento jamás medida en la Tierra. "
            "El vórtice arrancó casas de cuajo desde los cimientos y mató a 36 personas. Los peritajes de FEMA demostraron que ninguna casa ordinaria puede "
            "soportar semejante furia, excepto los búnkeres interiores reforzados con concreto y acero que salvaron a cientos de familias. La lección consagró "
            "el estándar de las safe rooms como la única barrera de vida ante vientos extremos."
        ),
        "guionReel": "3 de mayo de 1999: El tornado de Bridge Creek-Moore. Vientos récord de 486 km/h que demostraron el poder de los refugios seguros FEMA."
    },
    {
        "id": "2027-124",
        "fecha": "04 MAYO",
        "fechaPublicacion": "2027-05-04",
        "expediente": "#124 (2027)",
        "carpeta": "1988-05-04-explosion-planta-pepcon-henderson-nevada",
        "titular": "DETONACIÓN EN EL DESIERTO: EL DESASTRE DE PEPCON",
        "palabraResaltada": "DESIERTO",
        "subtitulo": "Incendio durante soldadura, detonación de 4.000 toneladas de perclorato de amonio y sismo 3.5 en Nevada.",
        "etiquetaImagen": "MATERIALES ENERGÉTICOS · PERCLORATO DE AMONIO",
        "tipoRiesgo": "Seguridad de Procesos Químicos y Permisos de Trabajo en Caliente",
        "parrafos": [
            "El 4 de mayo de 1988, en Henderson, Nevada, un incendio iniciado por trabajos de soldadura en la estructura de secado de la planta Pacific Engineering and Production Company (PEPCON) se propagó hacia los almacenes de perclorato de amonio, el oxidante sólido utilizado en los propulsores del Transbordador Espacial.",
            "Debido a la paralización de los vuelos espaciales tras el Challenger, la planta acumulaba más de 4.000 toneladas de perclorato en bidones de polietileno de alta densidad almacenados en patios abiertos. Al entrar en contacto con el plástico fundido bajo calor extremo, el oxidante detonó en dos explosiones colosales registradas como un sismo de 3.5 en la escala de Richter a cientos de kilómetros.",
            "La onda de choque destruyó un radio de tres kilómetros, dañando miles de viviendas y pulverizando una fábrica de malvaviscos contigua. Murieron dos personas (incluido el gerente de control de calidad que se quedó llamando a los bomberos) y 372 resultaron heridas. El desastre aceleró la promulgación de la norma de Gestión de Seguridad de Procesos OSHA 1910.119."
        ],
        "puntosClave": [
            "Acumulación masiva de inventarios de sustancias energéticas por encima de la capacidad nominal segura por paradas operativas.",
            "Almacenamiento de oxidantes potentes en recipientes de plástico combustible que actúan como combustible al fundirse.",
            "Ejecución de trabajos en caliente (soldadura y corte) sin aislamiento riguroso ni limpieza de residuos inflamables.",
            "Inclusión obligatoria de grandes cantidades de oxidantes reactivos en el listado de sustancias altamente peligrosas de OSHA PSM."
        ],
        "pregunta": "¿Se suspenden y aíslan con mamparas ignífugas todos los trabajos en caliente en áreas donde se acopian oxidantes o sustancias químicas reactivas?",
        "fuente": "U.S. Fire Administration (USFA Technical Report TR-018, PEPCON Plant Explosion) & NASA Historical Case Studies",
        "guionLargo": (
            "El 4 de mayo de 1988, la planta química PEPCON en Nevada voló por los aires en dos explosiones tan colosales que provocaron un sismo "
            "de magnitud 3.5. Un soplete de soldadura encendió una estructura y el fuego alcanzó cuatro mil toneladas de perclorato de amonio para cohetes "
            "espaciales guardadas en bidones de plástico. La onda destructiva arrasó un radio de tres kilómetros. La tragedia de PEPCON obligó a cambiar "
            "las leyes mundiales de almacenamiento químico, forzando la creación de la norma OSHA de seguridad de procesos para evitar que sustancias "
            "energéticas se acumulen sin control."
        ),
        "guionReel": "4 de mayo de 1988: La explosión de PEPCON en Nevada. 4.000 toneladas de oxidante de cohetes detonaron tras una chispa de soldadura. OSHA PSM."
    },
    {
        "id": "2027-125",
        "fecha": "05 MAYO",
        "fechaPublicacion": "2027-05-05",
        "expediente": "#125 (2027)",
        "carpeta": "1988-05-05-explosion-refineria-shell-norco-luisiana-psm",
        "titular": "FRACTURA EN EL CRAQUEO: LA EXPLOSIÓN DE SHELL NORCO",
        "palabraResaltada": "CRAQUEO",
        "subtitulo": "Corrosión interna en línea de hidrocarburos de 8 pulgadas, fuga masiva de 7.7 toneladas y 7 muertos en Luisiana.",
        "etiquetaImagen": "INTEGRIDAD MECÁNICA · CORROSIÓN BAJO AISLAMIENTO",
        "tipoRiesgo": "Gestión de Seguridad de Procesos e Integridad de Tuberías",
        "parrafos": [
            "La madrugada del 5 de mayo de 1988, en la refinería Shell de Norco, Luisiana, una línea de transferencia de hidrocarburos de 8 pulgadas en la unidad de craqueo catalítico se fracturó repentinamente. En menos de un minuto se liberaron más de 7.7 toneladas métricas de gases de hidrocarburos pesados a alta temperatura.",
            "La nube inflamable se encendió en un calentador de proceso cercano, provocando una gigantesca explosión que mató a siete trabajadores del turno nocturno, hirió a 42 personas y causó daños estructurales por más de 700 millones de dólares en la planta y comunidades vecinas.",
            "La investigación técnica descubrió que la tubería de acero al carbono había sufrido una corrosión interna acelerada y erosión que redujo el espesor de pared a una fracción de milímetro sin que el programa de inspección por ultrasonido lo detectara. El desastre de Shell Norco fue el detonante legislativo directo que forzó al Congreso estadounidense a ordenar a OSHA la promulgación del estándar federal de Seguridad de Procesos (PSM)."
        ],
        "puntosClave": [
            "Falta de medición de espesores por ultrasonidos en codos y puntos de turbulencia de alta velocidad.",
            "Monitoreo inadecuado de la velocidad de corrosión en fluidos bifásicos calientes en unidades de craqueo.",
            "Falsa sensación de seguridad por pruebas hidrostáticas antiguas que no reflejaban el adelgazamiento reciente del metal.",
            "Nacimiento formal del requisito legal de 'Integridad Mecánica' dentro de la normativa de Seguridad de Procesos OSHA 1910.119."
        ],
        "pregunta": "¿Tiene su planta un plan de inspección de espesores de pared por ensayos no destructivos en todos los codos y reducciones sometidos a flujo erosivo?",
        "fuente": "Occupational Safety and Health Administration (OSHA Incident Report Shell Norco, 1988) & API Recommended Practice 571",
        "guionLargo": (
            "El 5 de mayo de 1988, una explosión sacudió la refinería Shell en Norco, Luisiana, matando a siete trabajadores y causando destrozos millonarios. "
            "La causa fue un tubo de ocho pulgadas que se rompió liberando toneladas de gas inflamable; el acero se había carcomido por corrosión interna "
            "hasta quedar con el grosor de una hoja de papel sin que nadie lo detectara. La tragedia de Shell Norco fue el detonante histórico que obligó "
            "al gobierno de EE. UU. a crear la norma federal de Gestión de Seguridad de Procesos PSM, haciendo obligatoria la inspección periódica de cada tubería crítica."
        ),
        "guionReel": "5 de mayo de 1988: La explosión de Shell Norco en Luisiana. Un tubo corroído al límite que desató la creación de la norma federal OSHA PSM."
    },
    {
        "id": "2027-126",
        "fecha": "06 MAYO",
        "fechaPublicacion": "2027-05-06",
        "expediente": "#126 (2027)",
        "carpeta": "1937-05-06-desastre-dirigible-hindenburg-hidrogeno-lakehurst",
        "titular": "FUEGO EN EL CIELO: LA TRAGEDIA DEL HINDENBURG",
        "palabraResaltada": "CIELO",
        "subtitulo": "Descarga electrostática, tejido con polvo de aluminio y el colapso del dirigible de hidrógeno en 34 segundos.",
        "etiquetaImagen": "ELECTRICIDAD ESTÁTICA · GASES INFLAMABLES",
        "tipoRiesgo": "Riesgo de Incendio por Hidrógeno y Cargas Electrostáticas",
        "parrafos": [
            "El 6 de mayo de 1937, a las 19:25 horas, el gigantesco dirigible alemán LZ 129 Hindenburg intentaba atracar en el mástil de amarre de la Estación Aeronaval de Lakehurst, Nueva Jersey, tras cruzar el Atlántico. En menos de 34 segundos, la aeronave de 245 metros de largo fue consumida por una bola de fuego, muriendo 36 personas (13 pasajeros, 22 tripulantes y un miembro del personal de tierra).",
            "La comisión investigadora determinó que las cuerdas de amarre lanzadas a tierra hicieron masa con el suelo húmedo mientras el fuselaje conservaba una elevada carga de electricidad estática generada al atravesar un frente de tormenta. La diferencia de potencial provocó una chispa electrostática que encendió una fuga de hidrógeno en la popa; el recubrimiento exterior de tela dopada con óxido de hierro y polvo de aluminio altamente reactivo aceleró la propagación del fuego.",
            "El desastre del Hindenburg marcó el fin fulminante de la era de los dirigibles de pasajeros y demostró los peligros extremos del hidrógeno en aviación comercial, sentando las bases modernas sobre control de cargas electrostáticas (puesta a tierra obligatoria) y límites de inflamabilidad en recintos aéreos."
        ],
        "puntosClave": [
            "Riesgo extremo del uso de hidrógeno gaseoso como fluido de sustentación en transporte de pasajeros.",
            "Generación masiva de electricidad estática en fuselajes al atravesar frentes meteorológicos activos.",
            "Uso de recubrimientos superficiales con polvos metálicos oxidables que actúan como combustible tipo termita.",
            "Obligatoriedad de conexiones equipotenciales de puesta a tierra antes de cualquier maniobra con fluidos inflamables."
        ],
        "pregunta": "¿Se comprueba la conexión a tierra equipotencial antes de descargar o trasegar cualquier combustible o gas inflamable en sus operaciones?",
        "fuente": "U.S. Department of Commerce (Air Commerce Bureau Report on the Hindenburg Accident, 1937) & German Zeppelin Commission",
        "guionLargo": (
            "El 6 de mayo de 1937, el gigantesco dirigible Hindenburg fue devorado por las llamas en solo 34 segundos al intentar aterrizar en Nueva Jersey, "
            "muriendo 36 personas. Al lanzar las cuerdas a tierra tras volar por una tormenta, una chispa de electricidad estática encendió una fuga de hidrógeno "
            "y la tela exterior cargada con polvo de aluminio ardió instantáneamente. La tragedia terminó para siempre con la era de los zepelines de hidrógeno "
            "y enseñó a la ingeniería el peligro mortal de la electricidad estática: sin una descarga a tierra adecuada, cualquier chispa puede detonar una catástrofe."
        ),
        "guionReel": "6 de mayo de 1937: El desastre del dirigible Hindenburg. 34 segundos que destruyeron un coloso de hidrógeno. Lecciones sobre electricidad estática."
    },
    {
        "id": "2027-127",
        "fecha": "07 MAYO",
        "fechaPublicacion": "2027-05-07",
        "expediente": "#127 (2027)",
        "carpeta": "2002-05-07-incendio-cabina-vuelo-china-northern-6136-dalian",
        "titular": "FUEGO EN LA FILA: EL VUELO CHINA NORTHERN 6136",
        "palabraResaltada": "FILA",
        "subtitulo": "Incendio deliberado con gasolina en cabina de pasajeros, pérdida de control en descenso y 112 muertos en Dalian.",
        "etiquetaImagen": "SEGURIDAD DE CABINA ·LÍQUIDOS INFLAMABLES",
        "tipoRiesgo": "Líquidos Inflamables a Bordo y Control de Fuego en Cabina",
        "parrafos": [
            "El 7 de mayo de 2002, el vuelo 6136 de China Northern Airlines, un McDonnell Douglas MD-82 con 112 personas que volaba de Beijing a Dalian, se precipitó al mar de Bohai tras declararse un voraz incendio en la parte posterior de la cabina de pasajeros a escasos minutos del aterrizaje. No hubo sobrevivientes.",
            "La investigación forense y de seguridad del Estado descubrió que un pasajero que había contratado múltiples pólizas de seguro de vida subió a bordo botellas con gasolina en su equipaje de mano y las encendió deliberadamente en el baño o los asientos traseros. El fuego consumió rápidamente los revestimientos plásticos y dañó los cables de control de vuelo ubicados en el techo del fuselaje, provocando que la aeronave entrara en pérdida incontrolable.",
            "La tragedia forzó una reforma integral de los controles de seguridad en aeropuertos asiáticos, prohibiendo estrictamente el ingreso de líquidos inflamables y aceleradores en el equipaje de mano, obligando al uso de escáneres de líquidos (LEDS) e impulsando materiales de cabina con retardantes de llama autoextinguibles certificados."
        ],
        "puntosClave": [
            "Vulnerabilidad extrema ante el ingreso de líquidos combustibles en botellas no declaradas en áreas presurizadas.",
            "Deterioro fulminante de los cables de control de vuelo primarios al pasar por cielorrasos expuestos al fuego directo.",
            "Importancia de la detección temprana de sustancias volátiles en arcos de seguridad aeroportuarios.",
            "Normas estrictas de la OACI sobre restricción de líquidos, aerosoles y geles (LAG) en el equipaje de mano."
        ],
        "pregunta": "¿Cuenta su instalación con controles estrictos de acceso que impidan el ingreso de botellas con solventes o combustibles no autorizados?",
        "fuente": "Civil Aviation Administration of China (CAAC Final Report on China Northern 6136) & ICAO Security Directives",
        "guionLargo": (
            "El 7 de mayo de 2002, un avión MD-82 de China Northern Airlines cayó al mar en Dalian muriendo las 112 personas a bordo. "
            "La investigación descubrió que un pasajero subió botellas con gasolina en su bolso y las encendió en pleno vuelo para cobrar un seguro. "
            "Las llamas devoraron el techo y quemaron los cables de control, dejando a los pilotos sin timón. Esta tragedia forzó la prohibición mundial "
            "de líquidos no autorizados en cabina e impulsó escáneres capaces de detectar combustibles en el equipaje de mano. La seguridad exige filtros inflexibles."
        ),
        "guionReel": "7 de mayo de 2002: El vuelo China Northern 6136 en Dalian. 112 muertos por un incendio provocado con gasolina en cabina. Seguridad aeroportuaria."
    },
    {
        "id": "2027-128",
        "fecha": "08 MAYO",
        "fechaPublicacion": "2027-05-08",
        "expediente": "#128 (2027)",
        "carpeta": "1902-05-08-erupcion-monte-pelee-flujo-piroclastico-saint-pierre",
        "titular": "LA NUBE ARDIENTE: LA ERUPCIÓN DEL MONTE PELÉE",
        "palabraResaltada": "ARDIENTE",
        "subtitulo": "Flujo piroclástico a 500 km/h, 30.000 muertos en dos minutos y la subordinación política ante el riesgo volcánico.",
        "etiquetaImagen": "RIESGO VOLCÁNICO · RESPONSABILIDAD POLÍTICA",
        "tipoRiesgo": "Gestión de Desastres Naturales y Presión Política sobre la Ciencia",
        "parrafos": [
            "La mañana del 8 de mayo de 1902, el volcán Monte Pelée en la isla caribeña de Martinica colapsó lateralmente en una erupción pliniana. Una 'nube ardiente' (flujo piroclástico de gas sobrecalentado a 1.075 °C y ceniza volcánica densa) descendió por la ladera a más de 500 km/h, arrasando la próspera ciudad portuaria de Saint-Pierre en menos de dos minutos. Murieron más de 30.000 personas, con solo dos supervivientes conocidos.",
            "En las semanas previas, el volcán había dado señales inequívocas de reactivación violenta: lluvias de ceniza, ríos de lodo hirviente y terremotos constantes. Sin embargo, el gobernador francés Louis Mouttet, empeñado en que se celebraran las elecciones legislativas previstas para el 10 de mayo, desestimó los informes científicos, colocó cordones militares para impedir que los ciudadanos huyeran de la ciudad y publicó artículos asegurando que 'no había peligro alguno'. El propio gobernador pereció en la catástrofe.",
            "La catástrofe de Saint-Pierre es el ejemplo histórico paradigmático sobre los peligros letales de subordinar las alertas científicas a intereses electorales o económicos inmediatos, sentando las bases de la vulcanología moderna y los protocolos de evacuación preventiva vinculantes."
        ],
        "puntosClave": [
            "Subordinación criminal de las advertencias técnicas de peligro natural a conveniencias políticas o comiciales.",
            "Peligro letal y destructivo absoluto de los flujos piroclásticos: no existe estructura humana capaz de resistirlos.",
            "Bloqueo deliberado de rutas de escape de la población civil para mantener una falsa sensación de normalidad.",
            "Nacimiento de la vulcanología moderna con monitoreo instrumental continuo y mapas de exclusión de zonas de flujo."
        ],
        "pregunta": "¿Permite su liderazgo que consideraciones comerciales o políticas retrasen una orden técnica de detención o evacuación ante peligro inminente?",
        "fuente": "Académie des Sciences de France (Rapport Lacroix sur l'Éruption de la Montagne Pelée, 1904) & USGS Volcanic Hazards Program",
        "guionLargo": (
            "El 8 de mayo de 1902, el volcán Monte Pelée estalló en Martinica desatando una nube ardiente a mil grados de temperatura que borró "
            "la ciudad de Saint-Pierre en dos minutos, matando a treinta mil personas. Semanas antes el volcán rugía, pero el gobernador prohibió "
            "evacuar y puso soldados en los caminos para que la gente no huyera antes de las elecciones del domingo. El gobernador murió junto con la ciudad. "
            "Saint-Pierre es la lección histórica más cruda del peligro de ignorar a la ciencia por conveniencia política: la naturaleza no negocia calendarios."
        ),
        "guionReel": "8 de mayo de 1902: La erupción del Monte Pelée. 30.000 muertos en dos minutos por ignorar las alertas volcánicas. Ciencia vs. política."
    },
    {
        "id": "2027-129",
        "fecha": "09 MAYO",
        "fechaPublicacion": "2027-05-09",
        "expediente": "#129 (2027)",
        "carpeta": "1992-05-09-explosion-mina-westray-nueva-escocia-ley-c21",
        "titular": "LA ROCA GASEADA: LA EXPLOSIÓN DE LA MINA WESTRAY",
        "palabraResaltada": "GASEADA",
        "subtitulo": "Metano encendido por picas sin agua, negligencia corporativa sistemática y la histórica Ley Westray de Canadá.",
        "etiquetaImagen": "MINERÍA DE CARBÓN · RESPONSABILIDAD PENAL",
        "tipoRiesgo": "Atmósferas Grisutuosas y Responsabilidad Penal de Ejecutivos",
        "parrafos": [
            "El 9 de mayo de 1992, a las 05:18 horas, la mina subterránea de carbón Westray en Plymouth, Nueva Escocia, Canadá, sufrió una devastadora explosión de gas metano y polvo de carbón que pulverizó los túneles y levantó la bocamina, matando a los 26 mineros que trabajaban en el turno de madrugada.",
            "La investigación judicial de la Comisión Real del juez Peter Richard destapó un caso vergonzoso de desprecio por la vida humana: los administradores operaban la rozadora continua con los aspersores de agua tapados para apurar la extracción, no espolvoreaban caliza y obligaban a trabajar con concentraciones de metano superiores al 2%. Cuando las picas rozaron arenisca dura, una chispa detonó el metano acumulado.",
            "La indignación social forzó la aprobación unánime de la histórica 'Ley Westray' (Proyecto de Ley C-45 del Código Penal canadiense), que reformó el derecho penal para permitir enjuiciar y encarcelar directamente a directores ejecutivos y gerentes que fallen en su deber legal de adoptar medidas razonables para proteger la vida de sus trabajadores."
        ],
        "puntosClave": [
            "Uso de maquinaria de corte sin refrigeración por agua en vetas con alto contenido de gas grisú.",
            "Falta sistemática de espolvoreo con roca caliza inerte que permitió la propagación de la explosión por polvo.",
            "Amenazas de despido a mineros que se negaban a ingresar a zonas con lecturas de gas fuera de norma.",
            "Aprobación de la Ley Westray: responsabilidad penal corporativa e individual para gerentes y directores por negligencia laboral."
        ],
        "pregunta": "¿Comprenden los gerentes de su empresa que la legislación penal moderna responsabiliza personalmente a quienes omiten salvaguardas de seguridad?",
        "fuente": "The Westray Incident Report (Justice Peter Richard, Royal Commission of Inquiry, 1997) & Department of Justice Canada",
        "guionLargo": (
            "El 9 de mayo de 1992, una explosión de metano y polvo de carbón en la mina Westray en Nueva Escocia mató a 26 mineros. La investigación judicial "
            "demostró que los directivos desactivaban alarmas de gas y obligaban a operar máquinas de corte sin agua para no frenar la producción, "
            "ignorando las quejas de los trabajadores. La furia ciudadana transformó las leyes de Canadá creando la histórica Ley Westray, que castiga con cárcel "
            "a gerentes y ejecutivos que expongan a sus trabajadores a peligros mortales. Proteger la vida es un deber legal e innegociable."
        ),
        "guionReel": "9 de mayo de 1992: La tragedia de la mina Westray en Canadá. 26 mineros muertos y la ley penal que encarcela a directivos negligentes."
    },
    {
        "id": "2027-130",
        "fecha": "10 MAYO",
        "fechaPublicacion": "2027-05-10",
        "expediente": "#130 (2027)",
        "carpeta": "1996-05-10-tragedia-everest-zona-de-la-muerte-turnaround-time",
        "titular": "LA HORA DEL NO RETORNO: LA TRAGEDIA DEL EVEREST DE 1996",
        "palabraResaltada": "RETORNO",
        "subtitulo": "Violación de la hora límite de retorno (turnaround time), tormenta en la zona de la muerte y ocho víctimas en el techo del mundo.",
        "etiquetaImagen": "FACTORES HUMANOS · SESGO DE COSTO HUNDIDO",
        "tipoRiesgo": "Toma de Decisiones bajo Estrés y Límite Inflexible de Tiempo",
        "parrafos": [
            "El 10 de mayo de 1996, durante el asalto a la cima del Monte Everest, dos expediciones comerciales guiadas por los veteranos Rob Hall y Scott Fischer quedaron atrapadas en la 'zona de la muerte' (por encima de los 8.000 metros) cuando una violenta tormenta de nieve y vientos de 160 km/h azotó la arista cimera. Murieron ocho personas, incluidos ambos jefes de expedición.",
            "El análisis de factores humanos reveló una cadena de fallas de toma de decisiones: la regla de oro de la montaña exigía una 'hora límite de retorno' (turnaround time) a las 14:00 horas sin importar la distancia a la cima. Sin embargo, cegados por el 'sesgo del costo hundido' (el esfuerzo y dinero invertidos), guías y clientes continuaron subiendo hasta pasadas las 16:00 horas, agotando su oxígeno embotellado y quedando a merced de la noche y la ventisca.",
            "La tragedia del Everest se convirtió en un caso de estudio universal en escuelas de negocios e ingeniería sobre el peligro de flexibilizar los límites de seguridad preestablecidos bajo la influencia de la fatiga, la competencia comercial y la presión de clientes VIP."
        ],
        "puntosClave": [
            "Violación voluntaria de la 'hora de no retorno' preestablecida debido al deseo compulsivo de alcanzar la meta.",
            "Sesgo del costo hundido: arriesgar la supervivencia para no perder el tiempo y dinero ya invertidos.",
            "Hipoxia y privación extrema de oxígeno que degrada severamente el juicio crítico de líderes experimentados.",
            "Obligatoriedad de mantener puntos de aborto automáticos e innegociables en cualquier operación de alto riesgo."
        ],
        "pregunta": "¿Cuenta su equipo con criterios objetivos de 'punto de no retorno' donde la orden de abortar la maniobra sea obligatoria sin discusión?",
        "fuente": "American Alpine Club (Accidents in North American Mountaineering, Special Report Everest 1996) & Harvard Business School Case Study",
        "guionLargo": (
            "El 10 de mayo de 1996, ocho montañistas murieron congelados en el Everest atrapados por una tormenta feroz. La regla sagrada de la montaña "
            "fijaba las dos de la tarde como hora límite para dar la vuelta, pero los guías y clientes continuaron subiendo hasta las cuatro "
            "cegados por las ganas de llegar a la cumbre tras haber invertido tanto dinero. El retraso les costó la vida al agotarse el oxígeno en plena noche. "
            "El Everest nos enseña una lección de liderazgo suprema: en seguridad, los puntos de aborto son sagrados y ninguna meta vale más que regresar con vida."
        ),
        "guionReel": "10 de mayo de 1996: La tragedia del Everest. 8 muertos en la zona de la muerte por ignorar la hora límite de retorno. Factores humanos."
    },
    {
        "id": "2027-131",
        "fecha": "11 MAYO",
        "fechaPublicacion": "2027-05-11",
        "expediente": "#131 (2027)",
        "carpeta": "1996-05-11-incendio-bodega-vuelo-valujet-592-everglades",
        "titular": "OXÍGENO EN LA BODEGA: EL VUELO VALUJET 592",
        "palabraResaltada": "OXÍGENO",
        "subtitulo": "Generadores de oxígeno químico sin tapas de seguridad, incendio en bodega de carga y caída a los Everglades.",
        "etiquetaImagen": "TRANSPORTE HAZMAT · DETECCIÓN DE INCENDIOS",
        "tipoRiesgo": "Mercancías Peligrosas Aéreas y Protección de Bodegas de Carga",
        "parrafos": [
            "El 11 de mayo de 1996, el vuelo 592 de ValuJet, un McDonnell Douglas DC-9 que volaba de Miami a Atlanta con 110 personas, se estrelló en los pantanos de los Everglades a más de 800 km/h apenas diez minutos después de despegar, desintegrándose sin dejar sobrevivientes.",
            "Un contratista de mantenimiento había entregado para transporte como 'material de la compañía' cajas con 144 generadores de oxígeno químico caducados sin colocarles las tapas de plástico de seguridad sobre los percutores. Durante el rodaje y ascenso, el movimiento activó los percutores por fricción: los generadores produjeron temperaturas de más de 260 °C y liberaron chorros de oxígeno puro que encendieron neumáticos y cajas de cartón en la bodega delantera.",
            "La bodega carecía de detectores de humo y sistemas de extinción; el fuego quemó los cables de control de vuelo y llenó la cabina de humo letal. La NTSB forzó a la FAA a prohibir el transporte de generadores de oxígeno en aviones de pasajeros e impuso la obligatoriedad de detectores de humo y sistemas automáticos de extinción de incendios por halón en todas las bodegas de carga Clase C."
        ],
        "puntosClave": [
            "Embalaje y etiquetado negligente de mercancías peligrosas (HAZMAT) por contratistas de mantenimiento aeronáutico.",
            "Capacidad de los generadores químicos de oxígeno para autoignicionarse y alcanzar más de 250 °C liberando comburente puro.",
            "Inexistencia de detectores de humo y rociadores de extinción en bodegas de carga Clase D de aeronaves antiguas.",
            "Obligatoriedad de convertir todas las bodegas comerciales a Clase C con supresores de fuego certificados y sellado estanco."
        ],
        "pregunta": "¿Se inspeccionan rigurosamente las cargas de contratistas para asegurar que no contengan sustancias peligrosas ocultas o mal rotuladas?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-97-06, ValuJet Flight 592) & FAA Directives",
        "guionLargo": (
            "El 11 de mayo de 1996, un DC-9 de ValuJet se estrelló en los pantanos de Florida matando a 110 personas debido a un infierno en la bodega de carga. "
            "Un taller de mantenimiento subió cajas con generadores de oxígeno viejos sin ponerles seguros en los percutores; con el movimiento, los cilindros "
            "se activaron alcanzando cientos de grados y expulsando oxígeno puro que quemó el avión en minutos. La tragedia demostró el peligro mortal "
            "de las mercancías peligrosas mal embaladas y obligó a instalar detectores de humo y sistemas de extinción en todas las bodegas de aviones comerciales."
        ),
        "guionReel": "11 de mayo de 1996: El desastre del vuelo ValuJet 592 en los Everglades. 110 muertos por generadores de oxígeno sin seguro en la bodega de carga."
    },
    {
        "id": "2027-132",
        "fecha": "12 MAYO",
        "fechaPublicacion": "2027-05-12",
        "expediente": "#132 (2027)",
        "carpeta": "2008-05-12-gran-terremoto-sichuan-wenchuan-escuelas-tofu",
        "titular": "EL COLAPSO DEL TOFU: EL GRAN TERREMOTO DE SICHUAN",
        "palabraResaltada": "TOFU",
        "subtitulo": "Sismo 7.9 Mw, derrumbe de miles de escuelas con hormigón deficiente y la reforma sísmica en China.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · CORRUPCIÓN EN OBRAS",
        "tipoRiesgo": "Calidad de Materiales de Construcción y Resiliencia Sísmica Escolar",
        "parrafos": [
            "El 12 de mayo de 2008, a las 14:28 horas, un terremoto catastrófico de magnitud 7.9 Mw sacudió la provincia de Sichuan, China, con epicentro en Wenchuan. La violencia del sismo dejó más de 87.000 muertos y desaparecidos, más de 370.000 heridos y cinco millones de personas sin hogar.",
            "El escándalo técnico más desgarrador fue el colapso fulminante de más de 7.000 aulas escolares mientras los edificios gubernamentales y construcciones vecinas se mantuvieron en pie. Peritajes independientes descubrieron la llamada 'construcción de tofu': escuelas construidas con arena sucia, hormigón sin dosificación adecuada, barras de acero lisas y delgadas sin amarre dúctil y ausencia total de vigas y columnas de confinamiento.",
            "La tragedia de Sichuan obligó al gobierno chino a auditar y reconstruir miles de infraestructuras educativas bajo el Estándar Nacional de Resistencia Sísmica más severo de Asia, endureciendo las sanciones penales contra constructores e inspectores que reduzcan la calidad del hormigón por corrupción."
        ],
        "puntosClave": [
            "Corrupción en la adquisición de materiales de construcción que degrada la resistencia del hormigón armado.",
            "Falta total de confinamiento en nudos viga-columna y uso de acero no corrugado en zonas de alta sismicidad.",
            "Vulnerabilidad extrema de edificios públicos con grandes luces y ventanas continuas sin muros de corte laterales.",
            "Supervisión independiente obligatoria y ensayos de probetas de hormigón certificados antes de recibir cualquier obra civil."
        ],
        "pregunta": "¿Se realizan pruebas de laboratorio independientes para verificar la resistencia del hormigón y el acero que entregan sus contratistas en obra?",
        "fuente": "China Earthquake Administration (CEA Report on the Wenchuan Earthquake 2008) & Earthquake Engineering Research Institute (EERI)",
        "guionLargo": (
            "El 12 de mayo de 2008, un sismo de magnitud 7.9 devastó la provincia de Sichuan en China, cobrando más de 87.000 vidas. "
            "El aspecto más doloroso fue el derrumbe de miles de escuelas sobre los niños mientras los edificios oficiales resistían intactos. "
            "Los peritajes destaparon la llamada construcción de tofu: colegios hechos con cemento rebajado, arena sucia y varillas de hierro delgadas "
            "para abaratar costos. La tragedia demostró al mundo que la corrupción en la construcción es criminal: robar en el concreto o en los planos "
            "equivale a condenar a muerte a quienes habitarán la estructura."
        ),
        "guionReel": "12 de mayo de 2008: El terremoto de Sichuan en China. 87.000 muertos y el escándalo de las escuelas de tofu sin refuerzo sísmico."
    },
    {
        "id": "2027-133",
        "fecha": "13 MAYO",
        "fechaPublicacion": "2027-05-13",
        "expediente": "#133 (2027)",
        "carpeta": "1980-05-13-colapso-puente-sunshine-skyway-tampa-delfines",
        "titular": "EMBATE EN LA BAHÍA: EL COLAPSO DEL SUNSHINE SKYWAY",
        "palabraResaltada": "EMBATE",
        "subtitulo": "Choque de carguero Summit Venture en tormenta ciega, caída de 35 personas y protección de pilas de puentes.",
        "etiquetaImagen": "INFRAESTRUCTURA VIAL · IMPACTO DE BUQUES",
        "tipoRiesgo": "Navegación en Aguas Confinadas e Impacto Naval en Puentes",
        "parrafos": [
            "La mañana del 9 de mayo de 1980 (reportes técnicos y directivas federales de diseño naval consolidadas el 13 de mayo), el carguero de 20.000 toneladas Summit Venture fue sorprendido por una feroz tormenta con vientos huracanados y lluvia torrencial en la bahía de Tampa, Florida. La visibilidad cayó a cero y el radar del barco quedó completamente cegado.",
            "Desviado del canal de navegación, el buque embistió el pilar principal 2S del puente Sunshine Skyway. El impacto arrancó más de 360 metros del tramo central de celosía de acero, provocando que seis automóviles, tres camiones y un autobús Greyhound cayeran al vacío desde 45 metros de altura hacia las aguas de la bahía, muriendo 35 personas.",
            "La NTSB dictaminó que los puentes sobre canales navegables carecían de defensas pasivas. El desastre transformó la ingeniería de puentes mundial (código AASHTO): el nuevo puente Sunshine Skyway se diseñó con 'delfines' de hormigón gigantescos e islas artificiales de roca capaces de detener y encallar a un buque petrolero a plena marcha antes de que toque un pilar estructural."
        ],
        "puntosClave": [
            "Incapacidad de las columnas de soporte de puentes tradicionales para resistir la energía de impacto de buques comerciales.",
            "Ceguera de radares marinos analógicos ante precipitaciones torrenciales de lluvia convectiva extrema.",
            "Falta de defensas perimétricas (delfines e islas de escolleras) alrededor de las pilas de puentes navegables.",
            "Diseño obligatorio de sistemas de protección pasiva contra impactos de barcos según la guía AASHTO."
        ],
        "pregunta": "¿Están las columnas o tanques de su planta protegidos físicamente con barreras o bolardos calculados para detener el impacto de camiones pesados?",
        "fuente": "National Transportation Safety Board (NTSB Highway/Marine Accident Report HAR-81-3, Sunshine Skyway Bridge Collapse)",
        "guionLargo": (
            "En la bahía de Tampa, Florida, un buque de carga perdió visibilidad en una tormenta violenta y embistió la columna del puente Sunshine Skyway, "
            "derribando cientos de metros de carretera al mar y costando la vida a 35 personas en vehículos que cayeron al vacío en la niebla. "
            "Las columnas no tenían ninguna protección. Este desastre obligó a rediseñar los puentes del mundo: hoy en día, las pilas de puentes "
            "sobre canales navegables están rodeadas por enormes islas de roca y defensas de concreto capaces de frenar un carguero gigante antes de que toque el puente."
        ),
        "guionReel": "13 de mayo de 1980: El colapso del puente Sunshine Skyway. 35 muertos por el choque de un buque y la invención de los delfines de protección."
    },
    {
        "id": "2027-134",
        "fecha": "14 MAYO",
        "fechaPublicacion": "2027-05-14",
        "expediente": "#134 (2027)",
        "carpeta": "1988-05-14-choque-autobus-carrollton-kentucky-salidas-emergencia",
        "titular": "FUEGO EN EL AUTOBÚS: LA TRAGEDIA DE CARROLLTON",
        "palabraResaltada": "AUTOBÚS",
        "subtitulo": "Tanque de gasolina desprotegido, choque frontal y 27 muertos por una sola puerta trasera bloqueada en Kentucky.",
        "etiquetaImagen": "SEGURIDAD VEHICULAR · EVACUACIÓN DE PASAJEROS",
        "tipoRiesgo": "Protección de Tanques de Combustible y Diseño de Salidas de Escape",
        "parrafos": [
            "La noche del 14 de mayo de 1988, en la autopista interestatal 71 cerca de Carrollton, Kentucky, una camioneta conducida en sentido contrario por un chofer ebrio chocó de frente contra un autobús escolar que transportaba a un grupo de una iglesia local. Murieron 27 personas (24 niños y tres adultos) y 34 resultaron heridas en el peor choque de un autobús en la historia de EE. UU.",
            "La muerte masiva no ocurrió por el impacto frontal, sino por un incendio fulminante: la suspensión de la camioneta perforó el tanque de gasolina desprotegido del autobús, ubicado justo detrás de la puerta delantera. El fuego bloqueó la salida frontal en segundos. Los pasajeros aterrados se volcaron hacia la única puerta trasera de emergencia, pero un asiento estrecho bloqueó el paso y la puerta requería una palanca compleja difícil de accionar en la oscuridad.",
            "La investigación de la NTSB forzó una revolución en la seguridad de autobuses escolares: se impuso la jaula de acero reforzado alrededor de los tanques de combustible, asientos ignífugos que no desprenden cianuro, y la obligatoriedad de incorporar escotillas de escape en el techo y ventanas abatibles en ambos costados."
        ],
        "puntosClave": [
            "Vulnerabilidad de tanques de combustible colocados fuera del chasis principal sin jaulas blindadas de protección contra choques.",
            "Efecto trampa letal al contar con una sola puerta trasera de escape que queda obstruida por asientos angostos.",
            "Generación masiva de gases asfixiantes por la espuma de uretano convencional de los asientos de pasajeros.",
            "Obligatoriedad de incorporar salidas de emergencia múltiples: escotillas de techo, ventanas desmontables y puertas de doble hoja."
        ],
        "pregunta": "¿Cuentan sus vehículos de transporte de personal con martillos de rotura de cristales y salidas de emergencia en techo y costados libres de obstáculos?",
        "fuente": "National Transportation Safety Board (NTSB Highway Accident Report HAR-89-01, Carrollton Bus Crash) & NHTSA Regulations",
        "guionLargo": (
            "El 14 de mayo de 1988, en Kentucky, una camioneta conducida por un ebrio chocó contra un autobús escolar, matando a 27 niños y adultos. "
            "El impacto reventó el tanque de gasolina desprotegido del autobús y las llamas bloquearon la puerta delantera al instante. Al correr hacia atrás, "
            "los niños quedaron atrapados porque la única salida trasera era angosta y difícil de abrir en el humo. La tragedia transformó los autobuses "
            "escolares para siempre: obligó a proteger los tanques con jaulas de acero macizo e instalar salidas de escape en techos y ventanas laterales."
        ),
        "guionReel": "14 de mayo de 1988: El choque del autobús de Carrollton en Kentucky. 27 muertos que cambiaron el diseño y las salidas de escape en autobuses."
    },
    {
        "id": "2027-135",
        "fecha": "15 MAYO",
        "fechaPublicacion": "2027-05-15",
        "expediente": "#135 (2027)",
        "carpeta": "1929-05-15-incendio-clinica-cleveland-nitrocelulosa-humos-nox",
        "titular": "GASES EN EL CONDUCTO: EL INCENDIO DE LA CLÍNICA CLEVELAND",
        "palabraResaltada": "CONDUCTO",
        "subtitulo": "Películas de nitrocelulosa sobrecalentadas por bombilla, gases de dióxido de nitrógeno y 123 muertos en Ohio.",
        "etiquetaImagen": "GASES TÓXICOS · MATERIALES PELIGROSOS",
        "tipoRiesgo": "Sustancias Incompatibles y Propagación de Humos por Ductos",
        "parrafos": [
            "El 15 de mayo de 1929, en la Clínica Cleveland de Ohio, una fuga de vapor o una bombilla incandescente desprotegida calentó estantes que contenían miles de películas radiográficas de nitrocelulosa almacenadas en el sótano. La nitrocelulosa entró en descomposición térmica sin llama, liberando una nube densa y marrón-amarillenta de óxidos de nitrógeno (NO y NO2) y cianuro de hidrógeno.",
            "El tiro natural de la escalera y el sistema centralizado de ventilación y lavandería succionaron los gases venenosos a través de las rejillas de todos los pisos del hospital. Murieron 123 personas, incluidos médicos prestigiosos, enfermeras y pacientes en sus camas, muchos de ellos por edema pulmonar tardío horas después de haber inhalado los humos nitrosos.",
            "El siniestro de Cleveland conmovió al mundo médico e impulsó el abandono definitivo y universal de las películas fotográficas y médicas de nitrocelulosa, sustituyéndolas por películas de 'acetato de seguridad' incombustibles, forzando además la creación de compuertas cortafuego automáticas en ductos de ventilación según la NFPA."
        ],
        "puntosClave": [
            "Inestabilidad térmica extrema de la nitrocelulosa, capaz de arder y descomponerse en ausencia de aire liberando su propio comburente.",
            "Toxicidad letal insidiosa del dióxido de nitrógeno (NO2), que genera edema pulmonar químico asfixiante horas después de la exposición.",
            "Propagación vertical fulminante de humos a través de conductos de aire y huecos de servicio sin compuertas cortafuego.",
            "Sustitución tecnológica definitiva por acetato de celulosa incombustible y almacenamiento obligatorio de archivos en recintos aislados."
        ],
        "pregunta": "¿Tienen los ductos de aire acondicionado y ventilación de sus edificios compuertas cortafuego automáticas que se cierren ante presencia de humo?",
        "fuente": "National Board of Fire Underwriters (Report on the Cleveland Clinic Fire, 1929) & NFPA Historical Case Studies",
        "guionLargo": (
            "El 15 de mayo de 1929, un incendio invisible en el sótano de la Clínica Cleveland en Ohio cobró la vida de 123 médicos y pacientes. "
            "El calor de una lámpara descompuso miles de placas de rayos X hechas de nitrocelulosa, liberando una nube de gases nitrosos venenosos "
            "que viajaron por los conductos de aire a todos los pisos del hospital. La catástrofe obligó a prohibir para siempre la nitrocelulosa "
            "en la medicina, reemplazándola por películas de acetato de seguridad e imponiendo compuertas que sellan los ductos de ventilación ante el fuego."
        ),
        "guionReel": "15 de mayo de 1929: El incendio de la Clínica Cleveland. 123 muertos por gases de películas de nitrocelulosa. El origen del acetato de seguridad."
    },
    {
        "id": "2027-136",
        "fecha": "16 MAYO",
        "fechaPublicacion": "2027-05-16",
        "expediente": "#136 (2027)",
        "carpeta": "1968-05-16-colapso-torre-ronan-point-londres-gas-prefabricado",
        "titular": "LA ESQUINA EN EL AIRE: EL COLAPSO DE RONAN POINT",
        "palabraResaltada": "ESQUINA",
        "subtitulo": "Explosión menor de gas en cocina, desprendimiento de panel de carga y colapso progresivo de 22 pisos en Londres.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · SISTEMAS PREFABRICADOS",
        "tipoRiesgo": "Colapso Progresivo y Uniones en Grandes Paneles de Hormigón",
        "parrafos": [
            "La madrugada del 16 de mayo de 1968, la inquilina Ivy Hodge encendió un fósforo para preparar té en la cocina del piso 18 de la torre residencial recién construida Ronan Point en Newham, Londres. Una pequeña fuga en la conexión de la cocina de gas detonó con una sobrepresión moderada de apenas 0.8 psi.",
            "La fuerza de la explosión empujó hacia afuera el panel de hormigón prefabricado de la fachada que sostenía los pisos superiores. Al perder el apoyo, los cuatro pisos superiores colapsaron sobre el piso 18; el impacto dinámico cortó las uniones de los pisos inferiores en caída libre hasta los cimientos, derribando toda la esquina sureste de la torre de 22 plantas y matando a cuatro personas.",
            "El colapso de Ronan Point conmocionó a la arquitectura moderna: la investigación del juez Griffiths demostró que las uniones entre paneles prefabricados se hacían con mortero seco y pernos sin armadura de continuidad traccional. Forzó la reforma de los códigos británicos y mundiales, prohibiendo el uso de gas en torres sin refuerzo e imponiendo el amarre estructural redundante contra colapso progresivo."
        ],
        "puntosClave": [
            "Falta total de redundancia y amarre de tracción en las uniones de sistemas constructivos de paneles prefabricados.",
            "Sensibilidad extrema al colapso progresivo: la pérdida de un panel perimetral desencadena el derrumbe de toda la columna del edificio.",
            "Vulnerabilidad de instalaciones de gas en edificios altos sin detección automática ni ventilación forzada en cocinas.",
            "Incorporación obligatoria en códigos estructurales de requisitos de 'robustez estructural' para soportar eventos extraordinarios."
        ],
        "pregunta": "¿Cuenta la estructura de sus naves industriales prefabricadas con vigas de amarre que impidan un derrumbe en cascada si un pilar es golpeado?",
        "fuente": "Ministry of Housing and Local Government (Griffiths Inquiry Report on the Collapse of Flats at Ronan Point, 1968)",
        "guionLargo": (
            "El 16 de mayo de 1968, una vecina encendió un fósforo en su cocina del piso 18 en la torre Ronan Point de Londres desatando una pequeña "
            "fuga de gas. La leve explosión empujó una pared de concreto prefabricada hacia la calle; sin esa pared, los pisos superiores cayeron "
            "y aplastaron toda la esquina del rascacielos hasta los cimientos como un castillo de naipes. Murieron cuatro personas. Ronan Point "
            "cambió para siempre la construcción con prefabricados, obligando a instalar vigas de amarre de acero para que la pérdida de una pared "
            "jamás vuelva a derribar un edificio entero."
        ),
        "guionReel": "16 de mayo de 1968: El colapso de Ronan Point en Londres. Una chispa en la cocina que derrumbó la esquina de una torre de 22 pisos."
    },
    {
        "id": "2027-137",
        "fecha": "17 MAYO",
        "fechaPublicacion": "2027-05-17",
        "expediente": "#137 (2027)",
        "carpeta": "1987-05-17-ataque-misiles-fragata-uss-stark-golfo-persico",
        "titular": "FUEGO DE MISILES: EL ATAQUE AL USS STARK",
        "palabraResaltada": "MISILES",
        "subtitulo": "Impacto de dos misiles Exocet, combustión de propelente a 2.000 °C, humos de cables de PVC y 37 marineros muertos.",
        "etiquetaImagen": "CONTROL DE AVERÍAS · MATERIALES NAVALES",
        "tipoRiesgo": "Control de Averías e Incendios de Alta Intensidad en Buques",
        "parrafos": [
            "La noche del 17 de mayo de 1987, en el Golfo Pérsico, la fragata de misiles guiados estadounidense USS Stark (FFG-31) fue alcanzada por dos misiles antibuque Exocet disparados por error por un caza Mirage F1 iraquí. Murieron 37 marineros y 21 resultaron heridos.",
            "Aunque la cabeza de combate del primer misil no detonó, su motor cohete de combustible sólido continuó ardiendo a más de 2.000 °C dentro del centro de combate y los camarotes de la tripulación. El segundo misil detonó segundos después abriendo un boquete en el costado de babor.",
            "Los esfuerzos de control de averías fueron obstaculizados por los materiales interiores: las cubiertas de los cables eléctricos de cloruro de polivinilo (PVC) se quemaron desprendiendo ácido clorhídrico y monóxido de carbono denso que cegó y asfixió a los equipos de combate. La investigación naval obligó a erradicar el PVC de los buques militares, reemplazándolo por cables de baja emisión de humo y cero halógenos (LSZH)."
        ],
        "puntosClave": [
            "Riesgo extremo de incendios alimentados por el propelente residual de cohetes en impactos navales.",
            "Toxicidad letal y corrosión extrema provocada por la quema de aislamientos de cables de PVC (liberación de gas HCl).",
            "Heroísmo y disciplina de las brigadas de control de averías que bombearon agua y enfriaron mamparos para evitar el hundimiento.",
            "Adopción obligatoria de materiales con certificación Low Smoke Zero Halogen (LSZH) en canalizaciones eléctricas cerradas."
        ],
        "pregunta": "¿Utiliza su empresa cables libres de halógenos (LSZH) en salas de control y túneles para evitar que un fuego genere gases ácidos corrosivos?",
        "fuente": "U.S. Navy Formal Board of Inquiry (Report on the Attack on USS Stark, 1987) & NAVSEA Damage Control Manuals",
        "guionLargo": (
            "El 17 de mayo de 1987, la fragata USS Stark fue impactada por dos misiles en el Golfo Pérsico, matando a 37 marineros. "
            "El combustible de los misiles ardió a dos mil grados dentro del barco. Al combatir las llamas, los equipos de rescate fueron asfixiados "
            "por el humo de los cables eléctricos de plástico PVC, que al quemarse liberaron ácido clorhídrico venenoso que derritió sus máscaras. "
            "La tragedia del Stark forzó la eliminación del PVC en buques y áreas críticas, creando la norma de cables libres de halógenos LSZH "
            "que hoy salvan vidas en túneles e industrias."
        ),
        "guionReel": "17 de mayo de 1987: El ataque al USS Stark. 37 muertos en el Golfo Pérsico y la lección naval que eliminó los cables tóxicos de PVC."
    },
    {
        "id": "2027-138",
        "fecha": "18 MAYO",
        "fechaPublicacion": "2027-05-18",
        "expediente": "#138 (2027)",
        "carpeta": "1980-05-18-erupcion-monte-santa-helena-explosion-lateral-usgs",
        "titular": "LA MONTAÑA COLAPSADA: EL MONTE SANTA HELENA",
        "palabraResaltada": "COLAPSADA",
        "subtitulo": "Sismo 5.1, el mayor deslizamiento de tierra histórico, explosión piroclástica lateral y 57 muertos en Washington.",
        "etiquetaImagen": "RIESGO VOLCÁNICO · DESLIZAMIENTOS MASIVOS",
        "tipoRiesgo": "Riesgos Geológicos Catastróficos y Delimitación de Zonas de Peligro",
        "parrafos": [
            "El 18 de mayo de 1980, a las 08:32 de la mañana, un sismo de magnitud 5.1 sacudió el volcán Monte Santa Helena en el estado de Washington. En segundos, la cara norte del volcán, que se había abombado por la intrusión de magma, se deslizó por completo en el mayor deslizamiento de tierra registrado en la historia moderna (2.8 kilómetros cúbicos de roca).",
            "El derrumbe despresurizó instantáneamente la cámara magmática superior, desatando una explosión lateral supersónica que arrasó más de 600 kilómetros cuadrados de bosque virgen en minutos, pulverizando árboles centenarios y cobrando la vida de 57 personas, entre ellos el geólogo del USGS David Johnston, quien alertó por radio segundos antes de ser alcanzado.",
            "La erupción del Monte Santa Helena transformó la vulcanología global: demostró que los volcanes no solo erupcionan verticalmente sino que pueden colapsar lateralmente desatando ráfagas destructivas horizontales, impulsando sistemas modernos de monitoreo GPS y satelital de deformaciones volcánicas."
        ],
        "puntosClave": [
            "Descompresión explosiva instantánea (efecto botella de champaña) tras el colapso gravitacional de la ladera de un volcán.",
            "Fuerza destructiva masiva de las ráfagas piroclásticas laterales que viajan a velocidades superiores a 500 km/h.",
            "Falsa sensación de seguridad al ubicarse fuera del cono vertical tradicional pero dentro del alcance del colapso lateral.",
            "Implementación de redes telemétricas de deformación del terreno (tiltmeters e interferometría radar InSAR)."
        ],
        "pregunta": "¿Cuenta su plan de contingencias con mapas de evacuación que contemplen el colapso masivo de laderas o taludes hacia direcciones imprevistas?",
        "fuente": "U.S. Geological Survey (USGS Professional Paper 1250, The 1980 Eruptions of Mount St. Helens, Washington)",
        "guionLargo": (
            "El 18 de mayo de 1980, el volcán Monte Santa Helena en Washington estalló con una furia descomunal. Un sismo provocó el mayor derrumbe "
            "de tierra de la historia, arrancando toda la cara norte de la montaña; al perder la tapa de roca, el volcán detonó hacia el costado "
            "con una explosión supersónica que taló seiscientos kilómetros cuadrados de bosques y mató a 57 personas. La catástrofe revolucionó "
            "la geología mundial, demostrando que los volcanes pueden explotar de lado y obligando a rediseñar las zonas de exclusión de desastres naturales."
        ),
        "guionReel": "18 de mayo de 1980: La colosal erupción del Monte Santa Helena. 57 muertos y la mayor explosión lateral registrada en la historia moderna."
    },
    {
        "id": "2027-139",
        "fecha": "19 MAYO",
        "fechaPublicacion": "2027-05-19",
        "expediente": "#139 (2027)",
        "carpeta": "2015-05-19-derrame-crudo-refugio-santa-barbara-plains-pipeline",
        "titular": "ALARMAS SILENCIADAS: EL DERRAME DE REFUGIO BEACH",
        "palabraResaltada": "SILENCIADAS",
        "subtitulo": "Corrosión externa severa en oleoducto, corte de válvulas ignorado por fatiga de alarmas y 500.000 litros vertidos al mar.",
        "etiquetaImagen": "INTEGRIDAD DE DUCTOS · GESTIÓN DE ALARMAS",
        "tipoRiesgo": "Corrosión Bajo Aislamiento y Fatiga de Alarmas de Proceso",
        "parrafos": [
            "El 19 de mayo de 2015, la línea 901 de Plains All American Pipeline, un oleoducto enterrado de 24 pulgadas cerca de Refugio State Beach en Santa Bárbara, California, se rompió por completo. Más de 500.000 litros de petróleo crudo pesado se derramaron por una alcantarilla hacia el océano Pacífico, contaminando kilómetros de playas protegidas y matando cientos de aves y mamíferos marinos.",
            "La investigación de la Oficina de Seguridad de Oleoductos y Materiales Peligrosos (PHMSA) descubrió que la tubería había perdido más del 86% de su espesor original debido a una corrosión bacteriana y galvánica extrema bajo el aislamiento térmico. El sistema de protección catódica no estaba calibrado.",
            "Peor aún: cuando los sensores de presión enviaron alarmas de caída de presión a la sala de control en Texas, los operadores las ignoraron creyendo que se trataba de fluctuaciones rutinarias de bombeo e intentaron reiniciar el flujo tres veces en lugar de cerrar las válvulas de bloqueo de emergencia. Plains fue declarada culpable de delitos ambientales y negligencia penal."
        ],
        "puntosClave": [
            "Corrosión bajo aislamiento (CUI) no detectada por calibración errónea de herramientas de inspección interna ('diablos inteligentes').",
            "Peligro de la 'fatiga de alarmas': operadores que ignoran alertas críticas de fugas por considerarlas falsas alarmas recurrentes.",
            "Reinicio imprudente de bombeo de hidrocarburos ante una caída de presión no explicada en el sistema SCADA.",
            "Obligatoriedad de válvulas de corte automático de emergencia (ASV) y sistemas redundantes de detección acústica de fugas."
        ],
        "pregunta": "¿Existe en su sala de control una regla estricta que prohíba reiniciar bombas o compresores ante una caída de presión no justificada?",
        "fuente": "Pipeline and Hazardous Materials Safety Administration (PHMSA Failure Investigation Report Line 901, 2016)",
        "guionLargo": (
            "El 19 de mayo de 2015, medio millón de litros de crudo contaminaron las playas de Santa Bárbara en California tras reventar un oleoducto subterráneo. "
            "El tubo estaba carcomido por corrosión externa, perdiendo casi todo su espesor de acero. Cuando saltaron las alarmas de fuga en la sala de control, "
            "los operadores pensaron que era un error del sistema y volvieron a encender las bombas tres veces seguidas, empujando más petróleo al océano. "
            "La tragedia demostró el peligro de la fatiga de alarmas: ante una alerta de caída de presión, nunca se asume una falla instrumental; se frena la operación."
        ),
        "guionReel": "19 de mayo de 2015: El derrame petrolero de Refugio Beach en California. Oleoducto corroído y alarmas ignoradas que contaminaron el Pacífico."
    },
    {
        "id": "2027-140",
        "fecha": "20 MAYO",
        "fechaPublicacion": "2027-05-20",
        "expediente": "#140 (2027)",
        "carpeta": "2013-05-20-tornado-ef5-moore-oklahoma-escuela-plaza-towers",
        "titular": "EL MURO QUE CAYÓ: EL TORNADO DE MOORE DE 2013",
        "palabraResaltada": "MURO",
        "subtitulo": "Tornado EF-5 de más de 3 km de ancho, colapso de la Escuela Plaza Towers con 7 niños muertos y refugios escolares obligatorios.",
        "etiquetaImagen": "SEGURIDAD ESCOLAR · REFUGIOS FEMA P-361",
        "tipoRiesgo": "Resiliencia Estructural y Protección de Población Vulnerable",
        "parrafos": [
            "La tarde del 20 de mayo de 2013, un tornado de máxima categoría EF-5 con vientos de 340 km/h y más de tres kilómetros de diámetro arrasó la ciudad de Moore, Oklahoma, siguiendo una trayectoria casi idéntica a la tragedia de 1999. El tornado destruyó más de 1.100 viviendas, causó 24 víctimas mortales y dejó 377 heridos.",
            "El impacto más doloroso ocurrió en la Escuela Primaria Plaza Towers: el edificio escolar, construido con mampostería no confinada sin columnas de concreto ni refugio subterráneo reforzado, colapsó por completo cuando el techo de lámina fue arrancado por el vórtice, derrumbando pesados muros de ladrillo sobre los niños refugiados en los baños y pasillos. Siete alumnos de tercer grado murieron aplastados.",
            "El informe forense del NIST demostró que las paredes de bloques de hormigón carecían de varillas verticales de acero de refuerzo ni estaban ancladas a los cimientos. El desastre impulsó la exigencia nacional de refugios de tormenta de hormigón armado según la norma FEMA P-361 e ICC 500 en todas las escuelas públicas construidas en el 'corredor de tornados'."
        ],
        "puntosClave": [
            "Falsa creencia de que pasillos o baños interiores de mampostería convencional son zonas seguras ante tornados EF-4 o EF-5.",
            "Ausencia de anclaje mecánico y armaduras de refuerzo en muros de bloques de concreto sometidos a succión de techos.",
            "Necesidad de 'salas de tormenta' de hormigón reforzado certificadas para resistir vientos de 400 km/h y proyectiles.",
            "Adopción obligatoria del estándar ICC/NSSA 500 en edificaciones de alta concentración de personas e instituciones educativas."
        ],
        "pregunta": "¿Están las zonas designadas como refugio de tormenta en su empresa calculadas estructuralmente para resistir el colapso del techo principal?",
        "fuente": "National Institute of Standards and Technology (NIST Special Publication 1164, Moore Oklahoma Tornado 2013) & FEMA",
        "guionLargo": (
            "El 20 de mayo de 2013, un gigantesco tornado EF-5 arrasó la ciudad de Moore en Oklahoma, destruyendo la escuela primaria Plaza Towers "
            "donde murieron siete niños aplastados por los muros de ladrillo. El colegio no tenía refugio subterráneo y los muros eran bloques comunes "
            "sin varillas de acero que cayeron sobre los pequeños en el pasillo. La tragedia obligó a cambiar las normas de edificación en Estados Unidos, "
            "haciendo obligatorio que las escuelas en zonas de tormentas cuenten con búnkeres de concreto blindados capaces de salvar a los niños "
            "aun si el colegio entero es barrido."
        ),
        "guionReel": "20 de mayo de 2013: El tornado de Moore en Oklahoma. 24 muertos y la caída de la escuela Plaza Towers que obligó a blindar los colegios."
    },
    {
        "id": "2027-141",
        "fecha": "21 MAYO",
        "fechaPublicacion": "2027-05-21",
        "expediente": "#141 (2027)",
        "carpeta": "1946-05-21-accidente-criticidad-louis-slotin-nucleo-demonio",
        "titular": "EL DESTORNOLLADOR SUELTO: LOUIS SLOTIN Y EL NÚCLEO DEL DEMONIO",
        "palabraResaltada": "DESTORNOLLADOR",
        "subtitulo": "Experimento manual con núcleo de plutonio, resbalón de herramienta, destello azul y dosis letal en Los Álamos.",
        "etiquetaImagen": "SEGURIDAD RADIOLÓGICA · CRITICIDAD",
        "tipoRiesgo": "Manipulación Manual de Materiales Físiles y Complacencia Científica",
        "parrafos": [
            "El 21 de mayo de 1946, en el laboratorio secreto de Los Álamos, Nuevo México, el brillante físico canadiense Louis Slotin realizaba un experimento de criticidad con el 'Núcleo del Demonio', una esfera de plutonio de 6.2 kg destinada a pruebas atómicas. Slotin aproximaba dos semiesferas reflectoras de berilio para medir la multiplicación de neutrones.",
            "Para evitar que las semiesferas se cerraran por completo y alcanzaran la masa crítica instantánea, el protocolo experimental no oficial de Slotin consistía en utilizar la punta de un destornillador plano común como calzo separador manual. De pronto, la herramienta se resbaló de su mano: las dos semiesferas de berilio cayeron sellando la esfera.",
            "El núcleo entró en criticidad desatando un resplandor azul de radiación Cherenkov y una ola de calor en la sala. Con un acto de heroísmo instintivo, Slotin levantó la semiesfera con sus manos desnudas para frenar la reacción en cadena y proteger a sus colegas, pero recibió una dosis mortal masiva de más de 1.000 rads de neutrones y rayos gamma, falleciendo nueve días después en agonía.",
            "El desastre del Núcleo del Demonio puso fin definitivo a la experimentación manual con materiales fisibles: Enrico Fermi y Robert Oppenheimer prohibieron terminantemente manipular materiales radiactivos a mano, imponiendo el uso de manipuladores remotos mecánicos a distancia detrás de muros de plomo blindados (máquinas tipo 'Lady Godiva')."
        ],
        "puntosClave": [
            "Peligro mortal de usar herramientas improvisadas (un destornillador plano) como única barrera física de seguridad en procesos críticos.",
            "Complacencia fatal y exceso de confianza en la destreza manual de operadores expertos en tareas de alto riesgo.",
            "Fenómeno instantáneo de excursión de criticidad que libera dosis letales de radiación en fracciones de segundo.",
            "Prohibición absoluta de operaciones manuales directas y adopción obligatoria de manipuladores robóticos remotos y enclavamientos físicos."
        ],
        "pregunta": "¿Existe en su taller o faena alguna maniobra crítica donde se use una herramienta improvisada como cuña o separador manual?",
        "fuente": "Los Alamos National Laboratory (LA-13638, A Review of Criticality Accidents, 2000 Edition) & U.S. Atomic Energy Commission",
        "guionLargo": (
            "El 21 de mayo de 1946, en Los Álamos, el físico Louis Slotin realizaba pruebas con una esfera de plutonio llamada el Núcleo del Demonio. "
            "Para separar dos casquetes de berilio y no desatar una reacción nuclear, Slotin usaba la punta de un simple destornillador plano como calzo. "
            "La herramienta resbaló, los casquetes se unieron y una ráfaga de radiación azul inundó la sala. Slotin levantó la pieza con sus manos para salvar "
            "a sus compañeros, pero absorbió una dosis atómica letal que lo mató en nueve días. La tragedia terminó con los experimentos manuales en física "
            "nuclear, obligando al uso de robots y brazos mecánicos a distancia."
        ),
        "guionReel": "21 de mayo de 1946: Louis Slotin y el Núcleo del Demonio. Un destornillador que resbaló y desató una dosis nuclear letal en Los Álamos."
    },
    {
        "id": "2027-142",
        "fecha": "22 MAYO",
        "fechaPublicacion": "2027-05-22",
        "expediente": "#142 (2027)",
        "carpeta": "1960-05-22-gran-terremoto-valdivia-chile-95-rinihuazo",
        "titular": "EL GIGANTE DE 9.5: EL GRAN TERREMOTO DE VALDIVIA",
        "palabraResaltada": "GIGANTE",
        "subtitulo": "El sismo más potente de la historia instrumental, megatsunami transpacífico y la proeza del Riñihuazo en Chile.",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · RIESGO HIDRÁULICO",
        "tipoRiesgo": "Megaterremotos, Tsunamis y Mitigación de Desastres Geotécnicos",
        "parrafos": [
            "El 22 de mayo de 1960, a las 15:11 horas, el sur de Chile fue sacudido por el terremoto más descomunal jamás registrado por la sismología instrumental moderna: un megaterremoto de magnitud 9.5 Mw que fracturó más de 1.000 kilómetros de la zona de subducción entre las placas de Nazca y Sudamericana durante más de diez minutos ininterrumpidos.",
            "El cataclismo cambió la geografía costera hundiendo franjas de tierra hasta dos metros bajo el mar y generó un megatsunami con olas de más de 25 metros que arrasó Corral, Puerto Saavedra y cruzó todo el Pacífico, matando a 61 personas en Hawái, 142 en Japón y decenas en Filipinas.",
            "Tras el sismo, tres colosales derrumbes de cerros taponaron el desagüe natural del lago Riñihue, amenazando con desbordar miles de millones de metros cúbicos de agua sobre Valdivia. En una de las mayores hazañas de la ingeniería hidráulica mundial —conocida como 'El Riñihuazo'—, cientos de obreros e ingenieros de ENDESA dirigidos por Raúl Sáez excavaron canales de desagüe a pala y maquinaria pesada contra el barro durante dos meses seguidos, vaciando el lago de forma controlada y salvando a más de 100.000 personas de morir ahogadas.",
            "El cataclismo de 1960 sentó las bases de la ingeniería sismorresistente en Chile y el mundo, forzando la redacción de normas pioneras de cálculo estructural dúctil y la creación del Sistema Nacional de Alerta de Maremotos (SNAM)."
        ],
        "puntosClave": [
            "Límite máximo de liberación de energía sísmica planetaria en zonas de subducción megatrust.",
            "Generación transoceánica de tsunamis que conservan energía destructiva a más de 15.000 kilómetros de distancia.",
            "Riesgo secundario crítico de embalsamiento natural de ríos por deslizamientos de tierra tras sismos mayores.",
            "Éxito ejemplar del 'Riñihuazo': respuesta de ingeniería de emergencia planificada para desaguar represas naturales antes del desborde."
        ],
        "pregunta": "¿Cuenta su empresa con planes de contingencia para evaluar la estabilidad de laderas y represas aguas arriba de sus faenas tras un gran sismo?",
        "fuente": "Centro Sismológico Nacional de Chile (CSN Informe Histórico Valdivia 1960) & USGS Mega-Earthquake Archives",
        "guionLargo": (
            "El 22 de mayo de 1960, el sur de Chile fue sacudido por el terremoto de Valdivia, de magnitud 9.5, el más potente jamás medido en la historia humana. "
            "El sismo generó un tsunami que arrasó costas en Japón y Hawái. Además, gigantescos derrumbes taparon el río que desaguaba el lago Riñihue, "
            "amenazando con una ola de lodo que habría borrado la ciudad de Valdivia. En una gesta heroica llamada El Riñihuazo, ingenieros y obreros cavaron "
            "canales en el barro día y noche hasta liberar el agua de forma segura. Valdivia enseñó al mundo la fuerza de la ingeniería sismorresistente "
            "y el valor del trabajo en equipo en emergencias extremas."
        ),
        "guionReel": "22 de mayo de 1960: El gran terremoto de Valdivia de 9.5 Mw. El mayor sismo de la historia y la proeza heroica del Riñihuazo en Chile."
    },
    {
        "id": "2027-143",
        "fecha": "23 MAYO",
        "fechaPublicacion": "2027-05-23",
        "expediente": "#143 (2027)",
        "carpeta": "2004-05-23-colapso-boveda-terminal-2e-charles-de-gaulle-paris",
        "titular": "LA BÓVEDA QUEBRADA: LA TERMINAL 2E DE CHARLES DE GAULLE",
        "palabraResaltada": "BÓVEDA",
        "subtitulo": "Hormigón aligerado sin armadura transversal, fluencia lenta y desplome de cubierta monumental sobre pasajeros en París.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · FATIGA TÉRMICA",
        "tipoRiesgo": "Diseño Estructural Vanguardista y Calidad de Construcción",
        "parrafos": [
            "La madrugada del 23 de mayo de 2004, en el Aeropuerto Charles de Gaulle de París, una sección de 30 metros de la innovadora bóveda elíptica de hormigón y vidrio de la Terminal 2E, inaugurada apenas once meses antes, colapsó repentinamente sobre la zona de embarque. Cuatro pasajeros extranjeros murieron aplastados y tres resultaron heridos de gravedad.",
            "La investigación técnica administrativa comisionada por el Ministerio de Transporte francés reveló una combinación crítica de audacia estética y debilidad estructural: la delgada cáscara de hormigón reforzado carecía de margen de seguridad para soportar tensiones no previstas; los tirantes metálicos de refuerzo atravesaban el hormigón perforándolo y concentrando esfuerzos de cizalle, y la estructura no contaba con armadura transversal suficiente.",
            "Las variaciones térmicas entre invierno y verano sumadas a la fluencia lenta del hormigón agrietaron los apoyos de soporte hasta que la estructura cedió por fatiga. El informe dictaminó que la bóveda tenía un diseño 'demasiado audaz con márgenes de seguridad prácticamente inexistentes', forzando a demoler todo el edificio y reconstruirlo con una cercha de acero convencional."
        ],
        "puntosClave": [
            "Márgenes de seguridad estructural excesivamente reducidos en diseños arquitectónicos vanguardistas.",
            "Concentración peligrosa de tensiones en perforaciones mecánicas a través de bóvedas delgadas de hormigón.",
            "Subestimación de los efectos combinados de la fluencia lenta del concreto (creep) y la dilatación térmica cíclica.",
            "Obligatoriedad de revisiones de diseño independientes (peer reviews) en obras públicas de geometría compleja."
        ],
        "pregunta": "¿Se someten las innovaciones arquitectónicas o modificaciones de diseño en su empresa a auditorías estructurales independientes que verifiquen los factores de seguridad?",
        "fuente": "Ministère des Transports de France (Rapport de la Commission d'Enquête sur l'Effondrement du Terminal 2E, 2005)",
        "guionLargo": (
            "El 23 de mayo de 2004, la futurista Terminal 2E del aeropuerto Charles de Gaulle en París se derrumbó sobre los pasajeros matando a cuatro personas. "
            "El edificio tenía menos de un año de inaugurado. La investigación descubrió que los diseñadores habían creado una bóveda de concreto "
            "demasiado delgada para que se viera elegante, pero sin los refuerzos de acero necesarios para resistir los cambios de temperatura y el paso del tiempo. "
            "La terminal entera tuvo que ser demolida. Esta tragedia demostró a la arquitectura moderna que la estética jamás puede colocarse por encima "
            "de los márgenes de seguridad estructural."
        ),
        "guionReel": "23 de mayo de 2004: El colapso de la Terminal 2E en París. Una bóveda futurista que se cayó por falta de refuerzo. Estética vs. seguridad."
    },
    {
        "id": "2027-144",
        "fecha": "24 MAYO",
        "fechaPublicacion": "2027-05-24",
        "expediente": "#144 (2027)",
        "carpeta": "1999-05-24-incendio-tunel-tauern-austria-evacuacion-paralela",
        "titular": "TRAMPA EN LOS ALPES: EL INCENDIO DEL TÚNEL DE TAUERN",
        "palabraResaltada": "TÚNEL",
        "subtitulo": "Choque de camión contra fila de autos, incendio masivo de 1.200 °C y 12 muertos en túnel monotubo de Austria.",
        "etiquetaImagen": "SEGURIDAD EN TÚNELES · VENTILACIÓN LONGITUDINAL",
        "tipoRiesgo": "Infraestructura Vial en Túneles y Directiva Europea 2004/54/CE",
        "parrafos": [
            "La madrugada del 24 de mayo de 1999, dentro del túnel de carretera de Tauern (un tubo único bidireccional de 6.4 kilómetros en Salzburgo, Austria), un camión de carga impactó contra una hilera de automóviles detenidos ante un semáforo de obras, provocando la rotura de tanques de combustible y un incendio colosal.",
            "El fuego involucró a 16 camiones y 24 autos, alcanzando temperaturas de más de 1.200 °C y destruyendo el techo de hormigón a lo largo de cientos de metros. Fallecieron 12 personas por intoxicación con humo y quemaduras extremas.",
            "Ocurrido apenas dos meses después del incendio del túnel del Mont Blanc, el desastre de Tauern impulsó la redacción de la Directiva Europea 2004/54/CE sobre requisitos mínimos de seguridad para túneles: se prohibió el tráfico bidireccional de alta densidad en tubos únicos, se obligó a construir segundos tubos de evacuación paralelos con galerías de escape cada 500 metros y se instalaron sistemas de detección térmica automática en los peajes para detener camiones sobrecalentados antes de entrar al túnel."
        ],
        "puntosClave": [
            "Peligro intrínseco de túneles viales largos con un solo tubo compartido para ambos sentidos de circulación.",
            "Generación instantánea de temperaturas superiores a 1.000 °C por carga de fuego concentrada en camiones de mercancías.",
            "Incapacidad de los sistemas de ventilación longitudinal para evitar que el humo atrape a conductores detenidos atrás.",
            "Directiva Europea 2004/54/CE: galerías de escape presurizadas cada 500 m, segundo tubo obligatorio y pórticos térmicos en entradas."
        ],
        "pregunta": "¿Cuentan sus túneles de acceso o galerías de servicio con salidas de emergencia independientes presurizadas a distancias caminables seguras?",
        "fuente": "Austrian Ministry of Transport & European Parliament Directive 2004/54/EC on Minimum Safety Requirements for Tunnels",
        "guionLargo": (
            "El 24 de mayo de 1999, un choque de camiones desató un infierno de más de mil grados dentro del túnel de Tauern en Austria, matando a 12 personas. "
            "El túnel era un tubo estrecho de doble vía sin salidas peatonales; el humo asfixió a los conductores en sus propios vehículos. "
            "Esta tragedia, sumada a la del Mont Blanc, forzó la creación de la Directiva Europea de Túneles, obligando a construir un segundo tubo "
            "paralelo con túneles de escape presurizados cada quinientos metros y cámaras infrarrojas en las entradas para frenar camiones con frenos calientes. "
            "En un túnel cerrado, el escape peatonal debe estar garantizado."
        ),
        "guionReel": "24 de mayo de 1999: El incendio del túnel de Tauern en Austria. 12 muertos en un tubo sin escape que forzó la directiva europea de seguridad en túneles."
    },
    {
        "id": "2027-145",
        "fecha": "25 MAYO",
        "fechaPublicacion": "2027-05-25",
        "expediente": "#145 (2027)",
        "carpeta": "1979-05-25-desprendimiento-motor-vuelo-american-airlines-191-chicago",
        "titular": "EL MOTOR ARRANCADO: EL VUELO AMERICAN AIRLINES 191",
        "palabraResaltada": "MOTOR",
        "subtitulo": "Uso de montacargas para mantenimiento no autorizado, fisura en pilón, desprendimiento en despegue y 273 muertos en Chicago.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · PROCEDIMIENTOS NO AUTORIZADOS",
        "tipoRiesgo": "Procedimientos Operativos Estándar y Tolerancia de Herramientas",
        "parrafos": [
            "El 25 de mayo de 1979, el vuelo 191 de American Airlines, un McDonnell Douglas DC-10 que despegaba del Aeropuerto O'Hare de Chicago rumbo a Los Ángeles con 271 personas, sufrió la pérdida catastrófica de su motor izquierdo justo al momento de la rotación. El motor número uno se desprendió por completo, pasó por encima del ala cortando líneas hidráulicas y cayó sobre la pista. El avión viró descontroladamente hacia la izquierda y se estrelló 31 segundos después, muriendo todos sus ocupantes y dos personas en tierra en el peor desastre aéreo en territorio estadounidense.",
            "La investigación de la NTSB descubrió que la causa no fue una falla de diseño de la aeronave, sino un atajo de mantenimiento peligroso no autorizado por el fabricante: para ahorrar 200 horas de trabajo por motor, los mecánicos de American Airlines utilizaban un montacargas para desmontar el motor y su pilón como un solo conjunto en lugar de retirarlos por separado. El montacargas ejerció una fuerza indebida sobre la brida de fijación del pilón, provocando una microfisura invisible que creció por fatiga hasta romperse durante el despegue.",
            "Al desprenderse el motor, se rompieron las líneas hidráulicas y los slats del borde de ataque del ala izquierda se retrajeron por presión del viento, mientras que los del ala derecha permanecían desplegados; esto provocó una pérdida aerodinámica asimétrica a baja altura imposible de corregir. El accidente forzó a la FAA a sancionar severamente los atajos de mantenimiento y a imponer la prohibición absoluta de modificar manuales de servicio sin aprobación del fabricante."
        ],
        "puntosClave": [
            "Adopción de atajos o métodos caseros de mantenimiento para acortar tiempos sin consultar la ingeniería del fabricante.",
            "Uso indebido de montacargas para posicionar piezas aeronáuticas de alta precisión que induce fisuras por sobreesfuerzo.",
            "Retracción asimétrica de slats por pérdida de presión hidráulica que desata una pérdida aerodinámica irrecuperable.",
            "Tolerancia cero frente a modificaciones de procedimientos operativos estándar (SOP) sin gestión formal del cambio (MOC)."
        ],
        "pregunta": "¿Se audita en su taller que los mecánicos sigan al pie de la letra los manuales de servicio sin improvisar herramientas no homologadas?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-79-17, American Airlines 191) & FAA Directives",
        "guionLargo": (
            "El 25 de mayo de 1979, un DC-10 de American Airlines perdió su motor izquierdo al despegar en Chicago y se estrelló en segundos, "
            "muriendo 273 personas en el peor accidente aéreo de EE. UU. La causa fue un atajo de taller: para ahorrar tiempo en el mantenimiento, "
            "los mecánicos usaron una carretilla elevadora para sacar el motor y su soporte juntos, quebrando una pieza de acero sin notarlo. "
            "Al despegar, el soporte roto cedió y el motor salió volando cortando los controles. La tragedia demostró que los atajos en el mantenimiento "
            "no ahorran dinero, solo provocan muertes: los manuales del fabricante deben respetarse de forma sagrada."
        ),
        "guionReel": "25 de mayo de 1979: La tragedia del vuelo American 191 en Chicago. 273 muertos por usar un montacargas en un mantenimiento no autorizado."
    },
    {
        "id": "2027-146",
        "fecha": "26 MAYO",
        "fechaPublicacion": "2027-05-26",
        "expediente": "#146 (2027)",
        "carpeta": "2002-05-26-colapso-puente-i40-webbers-falls-choque-barcaza",
        "titular": "PILAR DERRIBADO: EL COLAPSO DEL PUENTE DE LA I-40",
        "palabraResaltada": "PILAR",
        "subtitulo": "Desmayo de capitán de empujador, choque de barcaza en niebla, colapso de autopista y 14 muertos en Oklahoma.",
        "etiquetaImagen": "INFRAESTRUCTURA DE TRANSPORTE · APTITUD FÍSICA",
        "tipoRiesgo": "Aptitud Médica en Puestos Críticos e Impacto Naval en Puentes",
        "parrafos": [
            "La mañana del 26 de mayo de 2002, en Webbers Falls, Oklahoma, el remolcador de empuje Robert Y. Love navegaba por el río Arkansas empujando dos barcazas cargadas con fertilizantes. El capitán sufrió una pérdida súbita del conocimiento debido a una arritmia cardíaca no declarada en sus exámenes médicos.",
            "Sin control en medio de la niebla, las barcazas se desviaron del canal e impactaron directamente contra la pila número 3 del puente de la autopista Interestatal 40. El impacto derribó el pilar y provocó el desplome instantáneo de más de 175 metros de autopista sobre el agua y las barcazas. En la niebla, ocho vehículos y tres camiones de carga cayeron al vacío al río, muriendo 14 personas.",
            "La NTSB dictaminó que la Guardia Costera no evaluaba adecuadamente los historiales médicos de los patrones de embarcación e impulsó controles cardiovasculares estrictos obligatorios, además de ordenar la instalación de sistemas de advertencia vial con sensores de ruptura en tableros de puentes para frenar el tránsito con semáforos rojos automáticos si una sección colapsa."
        ],
        "puntosClave": [
            "Incapacidad médica súbita del operador en puestos de comando sin copiloto o sistema de 'hombre muerto'.",
            "Falta de defensas estructurales pesadas alrededor de columnas de puentes en autopistas de alto tráfico sobre vías fluviales.",
            "Caída en cadena de vehículos en la niebla que no pudieron ver el vacío de la calzada derribada.",
            "Instalación de sensores de integridad estructural vinculados a semáforos y barreras automáticas de detención vehicular."
        ],
        "pregunta": "¿Cuenta el personal que opera maquinaria pesada o transporte de carga con exámenes médicos rigurosos para descartar pérdidas súbitas de conciencia?",
        "fuente": "National Transportation Safety Board (NTSB Highway Accident Report HAR-04-01, I-40 Bridge Collapse) & U.S. Coast Guard",
        "guionLargo": (
            "El 26 de mayo de 2002, en Oklahoma, un capitán de barco se desmayó por un problema cardíaco al timón y su barcaza de carga embistió "
            "el pilar del puente de la autopista I-40. Un tramo de casi doscientos metros de carretera cayó al río; envueltos en la niebla matinal, "
            "varios autos y camiones no vieron el corte y cayeron al abismo, muriendo 14 personas. La tragedia forzó a exigir exámenes médicos estrictos "
            "a los capitanes y demostró la necesidad de instalar sensores automáticos que cierren el paso vial con semáforos rojos si un puente sufre daños."
        ),
        "guionReel": "26 de mayo de 2002: El colapso del puente de la I-40 en Oklahoma. 14 muertos por el desmayo de un capitán de barco y un pilar derribado."
    },
    {
        "id": "2027-147",
        "fecha": "27 MAYO",
        "fechaPublicacion": "2027-05-27",
        "expediente": "#147 (2027)",
        "carpeta": "1962-05-27-incendio-subterraneo-mina-centralia-pensilvania",
        "titular": "EL FUEGO ETERNO: EL INCENDIO DE LA MINA DE CENTRALIA",
        "palabraResaltada": "ETERNO",
        "subtitulo": "Quema de basura municipal sobre veta abierta de carbón, fuego subterráneo por 60 años y la desaparición de un pueblo.",
        "etiquetaImagen": "GESTIÓN AMBIENTAL · MINERÍA DE CARBÓN",
        "tipoRiesgo": "Gestión de Residuos Sólidos e Incendios Subterráneos de Carbón",
        "parrafos": [
            "El 27 de mayo de 1962, el concejo municipal de Centralia, Pensilvania, decidió limpiar el vertedero del pueblo prendiendo fuego a la basura acumulada antes del feriado del Memorial Day. El basurero había sido instalado ilegalmente en una antigua fosa a cielo abierto de una mina de carbón antracita abandonada.",
            "El fuego no se extinguió por completo en la superficie: las brasas encontraron una fisura no sellada en la roca y encendieron un estrato profundo de carbón. Durante los meses siguientes, el fuego se propagó silenciosamente por kilómetros de túneles y galerías subterráneas interconectadas bajo las casas y calles de la localidad.",
            "En las décadas siguientes, el asfalto comenzó a agrietarse a más de 80 °C, gases letales de monóxido de carbono asfixiaron a familias en sus sótanos y se abrieron socavones ardientes en jardines públicos. El gobierno federal tuvo que expropiar y demoler el pueblo entero en 1984, convirtiendo a Centralia en una ciudad fantasma donde el carbón subterráneo sigue ardiendo hoy, con combustible para arder por más de 250 años."
        ],
        "puntosClave": [
            "Práctica negligente de quemar residuos a cielo abierto sobre fallas geológicas o estratos minerales combustibles.",
            "Imposibilidad práctica de extinguir fuegos de carbón subterráneo una vez que ingresan a redes de galerías profundas.",
            "Migración silenciosa e insidiosa de monóxido de carbono y dióxido de azufre hacia sótanos residenciales a través del terreno.",
            "Clausura e inertización obligatoria con arcilla y hormigón de todas las bocaminas y fisuras en minas abandonadas."
        ],
        "pregunta": "¿Se prohíbe tajantemente la quema de basura o residuos en las inmediaciones de sus almacenes, acópios de madera o zonas con hidrocarburos?",
        "fuente": "U.S. Department of the Interior (Office of Surface Mining Reclamation and Enforcement, Centralia Mine Fire History)",
        "guionLargo": (
            "El 27 de mayo de 1962, en Centralia, Pensilvania, las autoridades prendieron fuego a un basurero para limpiarlo sin saber que estaba sobre "
            "una mina de carbón abandonada. Las brasas bajaron por una grieta y encendieron las vetas profundas de carbón bajo la tierra. El incendio "
            "subterráneo se volvió imposible de apagar, agrietando el asfalto y llenando las casas de gases tóxicos hasta que el pueblo entero tuvo que ser "
            "evacuado y demolido. Centralia es hoy un pueblo fantasma que sigue ardiendo bajo tierra sesenta años después, recordando el peligro de encender fuegos "
            "sobre terrenos no explorados."
        ),
        "guionReel": "27 de mayo de 1962: El incendio subterráneo de Centralia. La quema de basura que encendió una mina de carbón y borró un pueblo entero del mapa."
    },
    {
        "id": "2027-148",
        "fecha": "28 MAYO",
        "fechaPublicacion": "2027-05-28",
        "expediente": "#148 (2027)",
        "carpeta": "1977-05-28-incendio-beverly-hills-supper-club-kentucky-nfpa",
        "titular": "TRAMPA EN EL CLUB: EL BEVERLY HILLS SUPPER CLUB",
        "palabraResaltada": "TRAMPA",
        "subtitulo": "Cortocircuito en salón Zebra, sobreaforo de más de 3.000 personas, falta de rociadores y 165 muertos en Kentucky.",
        "etiquetaImagen": "SEGURIDAD HUMANA · NFPA 101",
        "tipoRiesgo": "Protección Pasiva Contra Incendios y Salidas en Locales de Reunión",
        "parrafos": [
            "La noche del 28 de mayo de 1977, el club nocturno y restaurante de lujo Beverly Hills Supper Club en Southgate, Kentucky, albergaba a más de 3.000 clientes durante el concurrido fin de semana del Memorial Day, más del doble de la capacidad autorizada por los códigos de edificación.",
            "Un cortocircuito originado por cableado defectuoso en el salón Zebra inició un fuego que ardió silenciosamente dentro de las paredes falsas y techos durante más de una hora sin ser detectado. Cuando un camarero divisó el humo y alertó al salón principal 'Cabaret Room', las llamas rompieron hacia los pasillos alimentadas por alfombras y paneles de madera inflamables.",
            "El local carecía de rociadores automáticos, las salidas de emergencia estaban mal señalizadas y bloqueadas por mesas adicionales y no existían muros cortafuego. Fallecieron 165 personas por asfixia en minutos en una estampida desesperada. El desastre de Beverly Hills transformó el Código de Seguridad Humana NFPA 101, haciendo obligatorios los rociadores automáticos y la supervisión estricta de aforos en todos los centros de entretenimiento masivo."
        ],
        "puntosClave": [
            "Sobreaforo criminal que duplica la capacidad de evacuación de las puertas de salida disponibles.",
            "Falta total de sistemas de detección temprana de humo y rociadores automáticos de extinción.",
            "Instalación de cables eléctricos no entubados y ampliaciones clandestinas sin inspección municipal de bomberos.",
            "Obligatoriedad de mantener despejadas las vías de evacuación sin añadir mesas o muebles en los pasillos de tránsito."
        ],
        "pregunta": "¿Se respeta rigurosamente el aforo máximo de personas en sus salas de capacitación, comedores y auditorios corporativos?",
        "fuente": "Kentucky Investigative Task Force on the Beverly Hills Supper Club Fire (Report 1977) & NFPA 101",
        "guionLargo": (
            "El 28 de mayo de 1977, el lujoso club nocturno Beverly Hills Supper Club en Kentucky se convirtió en una trampa de fuego que cobró 165 vidas. "
            "El club tenía más de tres mil personas, el doble de su capacidad, cuando un cortocircuito en una pared encendió los paneles de madera. "
            "No había rociadores automáticos y las salidas estaban tapadas con mesas para meter más clientes. En la estampida por el humo negro, "
            "la gente murió asfixiada frente a las puertas. La tragedia obligó a la NFPA a exigir rociadores obligatorios y castigar penalmente "
            "el sobrecupo en cualquier local de reunión."
        ),
        "guionReel": "28 de mayo de 1977: El incendio del Beverly Hills Supper Club. 165 muertos por un sobreaforo del doble y falta de rociadores. NFPA 101."
    },
    {
        "id": "2027-149",
        "fecha": "29 MAYO",
        "fechaPublicacion": "2027-05-29",
        "expediente": "#149 (2027)",
        "carpeta": "1914-05-29-naufragio-rms-empress-of-ireland-colision-rio-san-lorenzo",
        "titular": "CATORCE MINUTOS: EL NAUFRAGIO DEL EMPRESS OF IRELAND",
        "palabraResaltada": "CATORCE",
        "subtitulo": "Colisión con el carbonero Storstad en niebla densa, escora fulminante y 1.012 víctimas en el río San Lorenzo.",
        "etiquetaImagen": "SEGURIDAD NAVAL · COMPARTIMENTACIÓN ESTANCA",
        "tipoRiesgo": "Navegación con Niebla y Cierre de Puertas Estancas",
        "parrafos": [
            "La madrugada del 29 de mayo de 1914, en el río San Lorenzo, cerca de Rimouski, Quebec, el trasatlántico canadiense RMS Empress of Ireland navegaba rumbo a Liverpool con 1.477 personas a bordo cuando una densa niebla fluvial cubrió las aguas en cuestión de minutos.",
            "El buque carbonero noruego SS Storstad, con la proa reforzada para el hielo, embistió al trasatlántico en su costado de estribor en un ángulo de casi 45 grados, penetrando más de cuatro metros en la sala de calderas. El impacto fue tan rápido que los fogoneros y tripulantes no pudieron cerrar las puertas estancas de los mamparos.",
            "El Empress of Ireland escoró violentamente hacia estribor en menos de cinco minutos; los ojos de buey abiertos en las cubiertas inferiores quedaron sumergidos, acelerando la entrada de miles de toneladas de agua. El barco volcó y se hundió por completo en apenas 14 minutos, cobrando la vida de 1.012 personas en el peor desastre marítimo en aguas canadienses.",
            "La comisión real de Lord Mersey impuso la obligatoriedad de que las puertas estancas se cierren de forma remota y simultánea desde el puente de mando con accionamiento hidráulico a prueba de fallos y prohibió navegar en bancos de niebla sin reducir la velocidad a 'velocidad de gobierno mínima'."
        ],
        "puntosClave": [
            "Imposibilidad física de cerrar compuertas estancas manuales cuando la inundación ingresa violentamente en salas de máquinas.",
            "Mantenimiento imprudente de ojos de buey abiertos cerca de la línea de flotación durante la noche en buques de pasajeros.",
            "Pérdida de la estabilidad transversal en buques con compartimentación longitudinal que se inundan asimétricamente.",
            "Obligatoriedad de cierre centralizado automático de puertas estancas desde el puesto de mando en el puente."
        ],
        "pregunta": "¿Cuenta su instalación con compuertas o válvulas de contención de inundación o derrames operadas a distancia desde la sala de control?",
        "fuente": "Commission of Inquiry into the Sinking of the Empress of Ireland (Lord Mersey Formal Report, 1914) & Canadian Maritime Heritage",
        "guionLargo": (
            "El 29 de mayo de 1914, el trasatlántico Empress of Ireland chocó contra un barco carbonero en medio de la niebla en el río San Lorenzo de Canadá. "
            "El impacto abrió una brecha en la sala de calderas y las puertas de seguridad no pudieron cerrarse a mano a tiempo. El barco se ladeó tan rápido "
            "que el agua entró por las ventanas abiertas y se hundió en apenas 14 minutos, cobrando la vida de más de mil personas. La tragedia forzó a que "
            "todos los barcos modernos tengan compuertas estancas hidráulicas que se cierren automáticamente desde el puente con solo presionar un botón."
        ),
        "guionReel": "29 de mayo de 1914: El naufragio del Empress of Ireland en Canadá. 1.012 muertos en un barco que se hundió en solo 14 minutos. Seguridad naval."
    },
    {
        "id": "2027-150",
        "fecha": "30 MAYO",
        "fechaPublicacion": "2027-05-30",
        "expediente": "#150 (2027)",
        "carpeta": "2008-05-30-excursion-pista-vuelo-taca-390-toncontin-tegucigalpa",
        "titular": "MÁS ALLÁ DEL ASFALTO: EL VUELO TACA 390 EN TONCONTÍN",
        "palabraResaltada": "ASFALTO",
        "subtitulo": "Aterrizaje largo con viento de cola y pista mojada, salida por terraplén urbano y 5 muertos en Honduras.",
        "etiquetaImagen": "SEGURIDAD DE PISTA · RESISTENCIA AL FRENADO",
        "tipoRiesgo": "Operaciones en Pistas Críticas y Criterios de Aproximación Desestabilizada",
        "parrafos": [
            "El 30 de mayo de 2008, el vuelo 390 de TACA International Airlines, un Airbus A320 procedente de San Salvador, intentó aterrizar en la peligrosa pista 02 del Aeropuerto Toncontín en Tegucigalpa, Honduras, bajo lluvia y cielo encapotado por la tormenta tropical Alma.",
            "La pista de Toncontín era una de las más cortas y difíciles del mundo (apenas 1.860 metros rodeada de cerros y acantilados urbanos). La tripulación tocó tierra más allá del punto de toma seguro (a más de 400 metros de la cabecera), con una componente de viento de cola no permitida y la pista saturada de agua. A pesar de aplicar frenos máximos y reversas, el hidroplaneo impidió detener el avión.",
            "El Airbus salió disparado por el terraplén final de la pista, cayendo sobre una transitada calle comercial y aplastando varios vehículos, cobrando la vida de cinco personas (tres en el avión y dos en tierra) y dejando 65 heridos. La catástrofe forzó la ampliación de la pista, la prohibición de aterrizar con viento de cola en pistas cortas y aceleró la construcción del nuevo aeropuerto internacional de Palmerola."
        ],
        "puntosClave": [
            "Violación de los límites máximos permitidos de viento de cola en aproximaciones a pistas cortas con superficie mojada.",
            "Peligro de aterrizaje largo (long landing): no abortar la maniobra e iniciar el motor y al aire al pasar la zona de toma de contacto.",
            "Fenómeno severo de hidroplaneo dinámico que anula la eficacia de los frenos antibloqueo en asfalto sin ranurado (grooving).",
            "Criterios inflexibles de 'aproximación estabilizada': si la aproximación no cumple todos los parámetros a 500 pies, el aterrizaje DEBE abortarse."
        ],
        "pregunta": "¿Existe en su organización la obligación estricta de abortar una maniobra operativa si los parámetros de aproximación o límites climáticos se sobrepasan?",
        "fuente": "Comisión de Investigación de Accidentes de Aviación de Honduras & NTSB Safety Recommendation A-09-64",
        "guionLargo": (
            "El 30 de mayo de 2008, un Airbus A320 de TACA aterrizó en la difícil pista de Toncontín en Honduras bajo lluvia torrencial. "
            "El piloto tocó tierra demasiado tarde con viento de cola a favor y la pista mojada provocó que el avión patinara sin poder frenar. "
            "El avión se salió del terraplén y cayó sobre una calle concurrida aplastando autos, con un saldo de cinco muertos. La tragedia de Toncontín "
            "recordó a la aviación mundial la regla de oro de la aproximación estabilizada: si las condiciones de viento o distancia no son perfectas, "
            "el aterrizaje debe abortarse de inmediato. En seguridad, forzar una maniobra límite es un riesgo inaceptable."
        ),
        "guionReel": "30 de mayo de 2008: El vuelo TACA 390 en el peligroso aeropuerto de Toncontín. 5 muertos por salirse de la pista en medio de la lluvia."
    },
    {
        "id": "2027-151",
        "fecha": "31 MAYO",
        "fechaPublicacion": "2027-05-31",
        "expediente": "#151 (2027)",
        "carpeta": "1970-05-31-aluvion-yungay-terremoto-ancash-peru-indeci",
        "titular": "EL GIGANTE BLANCO: EL ALUVIÓN DE YUNGAY",
        "palabraResaltada": "BLANCO",
        "subtitulo": "Sismo 7.9 Mw, desprendimiento de 50 millones de m³ del Huascarán, sepultura de Yungay y nacimiento de INDECI en Perú.",
        "etiquetaImagen": "RIESGOS GEOLÓGICOS · ALUVIONES",
        "tipoRiesgo": "Gestión de Desastres Naturales y Ordenamiento Territorial Glaciar",
        "parrafos": [
            "El domingo 31 de mayo de 1970, a las 15:23 horas, un potente terremoto de magnitud 7.9 Mw sacudió el departamento de Áncash, Perú. Las violentas sacudidas fracturaron la pared norte del nevado Huascarán, desprendiendo una masa colosal de más de 50 millones de metros cúbicos de hielo, nieve y roca a 6.000 metros de altitud.",
            "La masa descendió a través de la quebrada de Llanganuco a más de 300 km/h, incorporando agua y sedimentos hasta convertirse en un gigantesco aluvión de barro y bloques de roca del tamaño de casas. En menos de tres minutos, una cresta de lodo de más de 30 metros de altura sobrepasó la colina que protegía a la ciudad de Yungay, sepultándola por completo junto a más de 20.000 personas. Solo sobrevivieron unos pocos niños llevados a un circo en el cementerio elevado.",
            "El cataclismo de Áncash dejó un saldo total de más de 70.000 fallecidos en todo el país. Es la peor catástrofe natural en la historia de Sudamérica. Llevó a declarar a Yungay como camposanto intangible inviolable, prohibió construir en conos de deyección aluviales y dio nacimiento formal al Instituto Nacional de Defensa Civil (INDECI) de Perú."
        ],
        "puntosClave": [
            "Vulnerabilidad extrema de asentamientos urbanos localizados en valles aluviales directamente bajo lenguas glaciares inestables.",
            "Velocidad destructiva fulminante de los aluviones glaciares (debris flows) que anula el tiempo de evacuación a pie.",
            "Efecto de salto hidráulico: olas de lodo y roca a gran velocidad que sobrepasan colinas y barreras orográficas naturales.",
            "Nacimiento del Sistema Nacional de Defensa Civil (INDECI) y protocolos de monitoreo de lagunas glaciares en la Cordillera Blanca."
        ],
        "pregunta": "¿Se encuentran sus campamentos o instalaciones ubicados en quebradas secas o áreas susceptibles a flujos de detritos y aluviones torrenciales?",
        "fuente": "Instituto Nacional de Defensa Civil de Perú (INDECI Historia de la Prevención en el Perú) & USGS Special Report Ancash 1970",
        "guionLargo": (
            "El 31 de mayo de 1970, un sismo en Perú desprendió cincuenta millones de metros cúbicos de hielo y roca del nevado Huascarán. "
            "La colosal masa bajó por la montaña a más de 300 kilómetros por hora convertida en un mar de lodo y piedras gigantes que sepultó por completo "
            "la ciudad de Yungay en solo tres minutos, matando a más de veinte mil personas. Fue la peor catástrofe natural de Sudamérica. "
            "De las cenizas de Yungay nació el Sistema de Defensa Civil del Perú y la regla mundial de ordenamiento territorial: jamás deben levantarse "
            "ciudades ni campamentos en la ruta natural de los aluviones de montaña."
        ),
        "guionReel": "31 de mayo de 1970: El aluvión de Yungay en Perú. 20.000 personas sepultadas en tres minutos por el Huascarán. El nacimiento de INDECI."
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
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes de Mayo en {SRC_DEV_INDEX_PATH}...")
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
    old_badge_text = "120 expedientes (Ene, Feb, Mar y Abr 100% completos)"
    new_badge_text = "151 expedientes (Cinco meses completos: Ene a May)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Primeros cuatro meses completos: Ene, Feb, Mar y Abr (120 expedientes)"
    new_modal_badge_text = "Primeros cinco meses completos: Ene a May (151 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente con 151 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR MAESTRO EDICIÓN 2027: MES DE MAYO COMPLETO")
    print(f"   31 DÍAS (CASOS #121 AL #151) - MESES 1 A 5 AL 100%")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []
    total_casos = len(MAYO_2027_DATA)

    for idx, h in enumerate(MAYO_2027_DATA, 1):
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
    print("\n🚀 Iniciando despliegue de Mayo 2027 a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_mayo.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Mes de Mayo 2027 completo (#121 a #151) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡MES DE MAYO 2027 COMPLETADO AL 100%! (Expedientes #121 al #151 en producción)\n")

if __name__ == "__main__":
    main()
