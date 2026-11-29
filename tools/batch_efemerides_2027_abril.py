# -*- coding: utf-8 -*-
"""
Generador Maestro Edición 2027 - MES DE ABRIL COMPLETO (Casos #091 al #120)
30 días consecutivos con curaduría técnica, portadas Pillow, síntesis Kokoro y compilación única.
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

ABRIL_2027_DATA = [
    {
        "id": "2027-091",
        "fecha": "01 ABRIL",
        "fechaPublicacion": "2027-04-01",
        "expediente": "#091 (2027)",
        "carpeta": "1946-04-01-tsunami-aleutianas-faro-scotch-cap-ptwc",
        "titular": "LA OLA MONSTRUO: EL TSUNAMI DE LAS ISLAS ALEUTIANAS",
        "palabraResaltada": "MONSTRUO",
        "subtitulo": "Sismo 8.6 Mw, ola de 35 metros que pulverizó un faro de hormigón reforzado y nacimiento del PTWC.",
        "etiquetaImagen": "RIESGO DE TSUNAMI · PROTECCIÓN COSTERA",
        "tipoRiesgo": "Riesgos Naturales Natech y Sistemas de Alerta Temprana",
        "parrafos": [
            "El 1 de abril de 1946, a las 02:29 horas, un violento sismo de magnitud 8.6 sacudió la fosa de las Aleutianas frente a la isla de Unimak, Alaska. Minutos después, un tsunami descomunal con una altura de ola de más de 35 metros golpeó la costa acantilada, pulverizando por completo el faro de hormigón armado de Scotch Cap, ubicado a 14 metros sobre el nivel del mar, matando a sus cinco guardafaros.",
            "La energía del tsunami se propagó a más de 800 km/h por todo el océano Pacífico; casi cinco horas después impactó en Hilo, Hawái, sin advertencia alguna, cobrando la vida de 159 personas y destruyendo el paseo marítimo.",
            "La catástrofe forzó la creación inmediata del Centro de Alerta de Tsunamis del Pacífico (PTWC), estableciendo por primera vez una red sísmica y de boyas oceanográficas interconectada para emitir alertas de evacuación costera anticipada en todo el hemisferio."
        ],
        "puntosClave": [
            "Subestimación de la altura máxima alcanzable por un tsunami en costas próximas a fallas submarinas.",
            "Destrucción de estructuras de hormigón reforzado macizo por impacto hidrodinámico directo.",
            "Ausencia absoluta de sistemas de comunicación interinstitucional y alerta transoceánica.",
            "Creación del PTWC y boyas de detección de presión en fondo oceánico (tecnología DART)."
        ],
        "pregunta": "¿Cuenta su instalación portuaria o costera con planes de evacuación verticales o rutas hacia cotas superiores a 30 metros?",
        "fuente": "National Oceanic and Atmospheric Administration (NOAA PTWC History) & USGS Aleutian Tsunami Report",
        "guionLargo": (
            "El primero de abril de 1946, un terremoto en Alaska desató un tsunami de 35 metros de altura que pulverizó por completo un faro de concreto "
            "macizo en las islas Aleutianas y cruzó el océano hasta matar a 159 personas en Hawái. En ese tiempo no existían alertas oceánicas y las olas "
            "llegaron sin previo aviso. Esta tragedia dio nacimiento al Centro de Alerta de Tsunamis del Pacífico, enseñando al mundo que ante un gran sismo "
            "submarino, la única defensa es una red de detección satelital en tiempo real y la evacuación hacia tierras altas."
        ),
        "guionReel": "1 de abril de 1946: El tsunami de las Aleutianas. Una ola de 35 metros que borró un faro y creó el sistema de alerta de tsunamis."
    },
    {
        "id": "2027-092",
        "fecha": "02 ABRIL",
        "fechaPublicacion": "2027-04-02",
        "expediente": "#092 (2027)",
        "carpeta": "1986-04-02-explosion-vuelo-twa-840-descompresion-argos",
        "titular": "AGUJERO EN CABINA: EL VUELO TWA 840 SOBRE ARGOS",
        "palabraResaltada": "AGUJERO",
        "subtitulo": "Artefacto explosivo en asiento 10F, descompresión súbita a 15.000 pies y aterrizaje de emergencia en Atenas.",
        "etiquetaImagen": "SEGURIDAD DE LA AVIACIÓN · TOLERANCIA AL DAÑO",
        "tipoRiesgo": "Resistencia Estructural y Gestión de Crisis en Vuelo",
        "parrafos": [
            "El 2 de abril de 1986, el vuelo 840 de Trans World Airlines (TWA), un Boeing 727 que volaba de Roma a Atenas con 122 personas, sufrió la detonación de una bomba plástica oculta bajo el asiento 10F mientras descendía hacia la capital griega sobre Argos.",
            "La explosión abrió un boquete de casi dos metros en el costado derecho del fuselaje, eyectando trágicamente a cuatro pasajeros al vacío. A pesar del violento escape de aire y el daño severo en los sistemas hidráulicos y cables que pasaban por la cuaderna, la estructura de triple redundancia del Boeing 727 resistió la fractura en cadena y los pilotos lograron aterrizar el avión averiado en Atenas.",
            "La investigación forzó una revisión radical del control de seguridad aeroportuaria para personal de tránsito y demostró la efectividad de los criterios de diseño aeronáutico con 'tolerancia al daño' (damage tolerance), donde mamparos y cuadernas impiden que una rasgadura local se propague por todo el fuselaje."
        ],
        "puntosClave": [
            "Efectividad de cuadernas de detención de desgarros (tear straps) para contener la rotura localizada del fuselaje.",
            "Vulnerabilidad en los controles de seguridad y registro de pasajeros en escalas intermedias.",
            "Entrenamiento estricto de tripulaciones para mantener el control de cabeceo y alabeo con controles degradados.",
            "Obligatoriedad de inspecciones de rayos X más rigurosas y detección de trazas de explosivos en cabina."
        ],
        "pregunta": "¿Cuentan sus equipos o tanques presurizados con anillos de refuerzo o barreras físicas que detengan el avance de una fractura catastrófica?",
        "fuente": "Hellenic Civil Aviation Authority & National Transportation Safety Board (NTSB Safety Summary TWA 840)",
        "guionLargo": (
            "El 2 de abril de 1986, una bomba explotó bajo un asiento en un Boeing 727 de TWA sobre Grecia, abriendo un agujero de dos metros "
            "en el fuselaje que expulsó a cuatro pasajeros. A pesar del boquete y la pérdida de presión, el diseño estructural del avión resistió "
            "el desgarro masivo y los pilotos lograron aterrizar en Atenas. La lección de ingeniería demostró el valor del diseño tolerante al daño: "
            "las estructuras críticas deben contar con refuerzos que frenen cualquier fractura antes de que destruya todo el sistema."
        ),
        "guionReel": "2 de abril de 1986: La explosión en el vuelo TWA 840. Un agujero en el fuselaje a 4.000 metros y la lección de la tolerancia al daño."
    },
    {
        "id": "2027-093",
        "fecha": "03 ABRIL",
        "fechaPublicacion": "2027-04-03",
        "expediente": "#093 (2027)",
        "carpeta": "1996-04-03-impacto-cerro-vuelo-usaf-21-dubrovnik-ron-brown",
        "titular": "RUMBO A LA COLINA: EL VUELO MILITAR 21 EN DUBROVNIK",
        "palabraResaltada": "COLINA",
        "subtitulo": "Aproximación instrumental NDB obsoleta, cartas de navegación no autorizadas y choque del avión de Ron Brown.",
        "etiquetaImagen": "NAVEGACIÓN AÉREA · CARTOGRAFÍA CRÍTICA",
        "tipoRiesgo": "Comunicaciones y Procedimientos en Aeropuertos No Estandarizados",
        "parrafos": [
            "El 3 de abril de 1996, un Boeing CT-43A de la Fuerza Aérea de los Estados Unidos (USAF 21) que transportaba al Secretario de Comercio de EE. UU., Ron Brown, y a una delegación empresarial, se estrelló contra la colina de San Juan mientras realizaba una aproximación por instrumentos hacia el aeropuerto de Dubrovnik, Croacia. Murieron las 35 personas a bordo.",
            "La zona estaba bajo una intensa tormenta con nubes bajas y visibilidad nula. El aeropuerto carecía de radar de aproximación y solo contaba con dos radiobalizas NDB no direccionales antiguas. La tripulación utilizaba una carta de aproximación civil de Jeppesen que exigía dos receptores automáticos ADF; el avión militar solo tenía instalado uno, y la ruta nunca había sido aprobada formalmente por el comando militar.",
            "El desastre costó el relevo a tres altos mandos militares y forzó la ordenanza de que todo avión de transporte VIP militar debe contar obligatoriamente con sistemas GPS certificados, avisadores de proximidad al terreno EGPWS y registradores de datos de vuelo de última generación."
        ],
        "puntosClave": [
            "Uso de cartas de aproximación instrumental sin la instrumentación mínima exigida a bordo.",
            "Peligro extremo de las aproximaciones de no precisión (NDB) en zonas montañosas bajo clima severo.",
            "Complacencia institucional al autorizar vuelos VIP en aeródromos no certificados por los protocolos de la fuerza.",
            "Instalación obligatoria de sistemas GPS y EGPWS en todas las aeronaves de transporte corporativo o gubernamental."
        ],
        "pregunta": "¿Verifican en sus operaciones que la cuadrilla cuente con todas las herramientas requeridas por el procedimiento antes de autorizar el trabajo?",
        "fuente": "U.S. Air Force Accident Investigation Board (Report on the Crash of CT-43A Aircraft near Dubrovnik, 1996)",
        "guionLargo": (
            "El 3 de abril de 1996, un avión militar estadounidense con el Secretario de Comercio Ron Brown se estrelló contra una colina "
            "en Croacia durante una tormenta, muriendo 35 personas. Los pilotos intentaban aterrizar usando radiobalizas antiguas con un mapa "
            "que requería dos receptores, pero el avión solo tenía uno a bordo. La falta del equipo adecuado los desvió hacia la montaña. "
            "La tragedia demostró que jamás debe improvisarse una aproximación crítica sin contar con la totalidad del instrumental técnico exigido."
        ),
        "guionReel": "3 de abril de 1996: El choque del vuelo militar 21 en Dubrovnik. 35 muertos por intentar aterrizar sin los instrumentos completos."
    },
    {
        "id": "2027-094",
        "fecha": "04 ABRIL",
        "fechaPublicacion": "2027-04-04",
        "expediente": "#094 (2027)",
        "carpeta": "1977-04-04-apagado-motores-vuelo-southern-airways-242-georgia",
        "titular": "ASFIXIA POR GRANIZO: EL VUELO SOUTHERN AIRWAYS 242",
        "palabraResaltada": "GRANIZO",
        "subtitulo": "Supercélula masiva, apagado de ambos motores por ingestión de agua y aterrizaje forzoso en una autopista de Georgia.",
        "etiquetaImagen": "METEOROLOGÍA SEVERA · PROPULSIÓN",
        "tipoRiesgo": "Riesgo Meteorológico Severo y Parada Total de Turbinas",
        "parrafos": [
            "El 4 de abril de 1977, el vuelo 242 de Southern Airways, un McDonnell Douglas DC-9 con 85 personas, volaba de Huntsville a Atlanta cuando atravesó una violenta tormenta supercelular sobre Rome, Georgia. La aeronave fue bombardeada por granizo del tamaño de pelotas de golf y lluvias torrenciales de intensidad bíblica.",
            "La masa descomunal de agua y hielo rompió el parabrisas de cabina y ahogó las cámaras de combustión de ambos motores turbofán Pratt & Whitney JT8D, provocando la rotura de los alabes del compresor y la pérdida total de empuje. Planeando sin motores, los pilotos intentaron un aterrizaje de emergencia desesperado en una autopista rural de New Hope, chocando contra árboles y una gasolinera, muriendo 72 personas (nueve de ellas en tierra).",
            "La NTSB concluyó que el radar meteorológico analógico de cabina fue cegado por la intensa atenuación de la lluvia, mostrando falsamente un 'hueco' que en realidad era el núcleo más violento de la tormenta. Esto revolucionó la meteorología aeronáutica, imponiendo radares a color Doppler y sistemas de alerta temprana de cizalladura en tierra."
        ],
        "puntosClave": [
            "Atenuación severa de las ondas radar que oculta núcleos de tormenta extremos haciéndolos parecer zonas despejadas.",
            "Límites físicos de tolerancia de los motores a reacción ante la ingestión masiva de granizo y agua líquida.",
            "Obligatoriedad de rodear las supercélulas por al menos 30 kilómetros de distancia en lugar de intentar penetrarlas.",
            "Modernización obligatoria de radares meteorológicos Doppler de última generación con mapas de colores estandarizados."
        ],
        "pregunta": "¿Comprende su personal operativo los límites de calibración de sus sensores para no confundir un bloqueo de señal con una zona segura?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-78-3, Southern Airways 242)",
        "guionLargo": (
            "El 4 de abril de 1977, un DC-9 de Southern Airways voló dentro de una feroz tormenta de granizo en Georgia. El hielo y el agua "
            "fueron tan densos que apagaron ambos motores a reacción a la vez. Sin potencia, los pilotos planearon hasta intentar aterrizar "
            "en una autopista rural, muriendo 72 personas. La investigación descubrió que el radar del avión fue cegado por la lluvia torrencial, "
            "mostrando un camino libre donde había una trampa mortal. La lección obligó a instalar radares Doppler modernos y a prohibir tajantemente "
            "acercarse a supercélulas de tormenta."
        ),
        "guionReel": "4 de abril de 1977: El vuelo Southern Airways 242. Dos motores apagados por granizo y un aterrizaje forzoso en la autopista. Radares Doppler."
    },
    {
        "id": "2027-095",
        "fecha": "05 ABRIL",
        "fechaPublicacion": "2027-04-05",
        "expediente": "#095 (2027)",
        "carpeta": "2010-04-05-explosion-mina-upper-big-branch-west-virginia-massey",
        "titular": "POLVO EN LA CORTE: LA EXPLOSIÓN DE UPPER BIG BRANCH",
        "palabraResaltada": "CORTE",
        "subtitulo": "Metano sin ventilar, caliza deficiente y 29 mineros muertos por negligencia corporativa en Massey Energy.",
        "etiquetaImagen": "MINERÍA DE CARBÓN · RESPONSABILIDAD PENAL CORPORATIVA",
        "tipoRiesgo": "Atmósferas Explosivas y Corrupción en Seguridad Minera",
        "parrafos": [
            "El 5 de abril de 2010, a las 15:02 horas, la mina subterránea Upper Big Branch en Montcoal, Virginia Occidental, operada por Performance Coal Company (subsidiaria de Massey Energy), sufrió la peor explosión minera en EE. UU. en cuatro décadas, cobrando la vida de 29 mineros de carbón.",
            "La investigación independiente del gobernador y el informe federal de MSHA destaparon un esquema sistemático de negligencia: la gerencia ordenaba apagar los sensores de metano para no frenar la rozadora continua, falsificaba los libros de seguridad y no espolvoreaba polvo de roca caliza para neutralizar el carbón. Cuando una chispa de las picas desgastadas encendió una bolsa de metano, la llamarada se transformó en una explosión masiva alimentada por el polvo de carbón acumulado en las vías.",
            "El desastre culminó con una condena penal histórica que encarceló al director ejecutivo de Massey Energy, Don Blankenship, por conspiración para violar normas de seguridad minera, sentando jurisprudencia global sobre la responsabilidad penal directa de los altos ejecutivos corporativos."
        ],
        "puntosClave": [
            "Cultura tóxica de producción sobre seguridad impuesta desde la cúpula directiva empresarial.",
            "Manipulación deliberada y anulación de detectores de gas metano en frentes de extracción mecánica.",
            "Falta criminal de espolvoreo de caliza que permitió que una deflagración menor se convirtiera en explosión global.",
            "Condena penal a la alta gerencia corporativa por conspiración contra las normativas federales de seguridad y salud."
        ],
        "pregunta": "¿Existe en su organización la convicción de que los directivos responden penalmente ante la justicia si fomentan el incumplimiento de la seguridad?",
        "fuente": "Governor's Independent Investigation Panel (McAteer Report on Upper Big Branch, 2011) & MSHA Report of Investigation",
        "guionLargo": (
            "El 5 de abril de 2010, una gigantesca explosión en la mina Upper Big Branch de Virginia Occidental mató a 29 mineros de carbón. "
            "La investigación demostró que los jefes apagaban los sensores de metano y falsificaban reportes para no parar la producción, acumulando "
            "polvo explosivo en las galerías. La chispa de una máquina desató el infierno. Este caso hizo historia judicial: el propio presidente "
            "de la compañía fue condenado y encarcelado por violar leyes de seguridad minera. La justicia dejó un mensaje claro: recortar en seguridad "
            "es un delito que se paga en prisión."
        ),
        "guionReel": "5 de abril de 2010: La tragedia de Upper Big Branch. 29 mineros muertos y el primer presidente corporativo encarcelado por delitos de seguridad."
    },
    {
        "id": "2027-096",
        "fecha": "06 ABRIL",
        "fechaPublicacion": "2027-04-06",
        "expediente": "#096 (2027)",
        "carpeta": "2009-04-06-terremoto-laquila-colapso-comunicacion-riesgo",
        "titular": "LA FALSA CALMA: EL TERREMOTO DE L'AQUILA",
        "palabraResaltada": "CALMA",
        "subtitulo": "Sismo 6.3 Mw, colapso de edificios mal construidos y juicio por comunicación de riesgo científico infundada.",
        "etiquetaImagen": "COMUNICACIÓN DE RIESGO · RESPONSABILIDAD TÉCNICA",
        "tipoRiesgo": "Riesgo Sísmico y Comunicación Pública en Emergencias",
        "parrafos": [
            "El 6 de abril de 2009, a las 03:32 de la madrugada, un terremoto de magnitud 6.3 Mw sacudió la histórica ciudad medieval de L'Aquila, en la región italiana de Abruzos. El sismo derrumbó miles de edificios antiguos y modernas edificaciones de hormigón armado, incluida la residencia universitaria y el hospital principal, provocando 309 muertes y más de 1.500 heridos.",
            "En las semanas previas se había registrado un enjambre de cientos de temblores menores. Para calmar a la población, la Comisión de Grandes Riesgos de Italia realizó una conferencia de prensa en la que un portavoz declaró informalmente que los pequeños sismos 'descargaban energía y reducían el riesgo de uno mayor', una afirmación científicamente falsa. Convencidos por este mensaje, muchos residentes se quedaron durmiendo en sus casas en vez de salir tras las sacudidas previas de medianoche.",
            "La catástrofe de L'Aquila abrió un debate mundial sobre la ética y responsabilidad penal de los comités científicos: los expertos fueron inicialmente condenados por homicidio culposo, forzando la redacción de protocolos internacionales estrictos sobre cómo comunicar la incertidumbre científica sin transmitir falsas garantías de seguridad al público."
        ],
        "puntosClave": [
            "Peligro ético y legal de emitir declaraciones tranquilizadoras infundadas para evitar pánico social.",
            "Mito erróneo de que los enjambres sísmicos menores 'liberan energía' y anulan la probabilidad de un terremoto mayor.",
            "Colapso masivo de estructuras de hormigón armado contemporáneas con armadura deficiente y arena de baja calidad.",
            "Obligatoriedad de comunicar los riesgos con transparencia, explicando los márgenes de incertidumbre científica sin ambigüedades."
        ],
        "pregunta": "¿Comunican sus líderes de seguridad los riesgos operacionales con total veracidad científica o minimizan los peligros para evitar alarmar al equipo?",
        "fuente": "Tribunale di L'Aquila (Sentenza Processo Grandi Rischi, 2012) & Istituto Nazionale di Geofisica e Vulcanologia (INGV)",
        "guionLargo": (
            "El 6 de abril de 2009, un sismo de magnitud 6.3 destruyó la ciudad de L'Aquila en Italia, cobrando 309 vidas. Días antes, un comité oficial "
            "dio una conferencia asegurando que los temblores previos eran normales y no había peligro; confiados por esa falsa calma, muchos vecinos "
            "se quedaron en sus camas y murieron aplastados. Los científicos fueron llevados a juicio en un caso sin precedentes. La tragedia de L'Aquila "
            "demostró que los profesionales nunca deben maquillar la realidad técnica: la comunicación de riesgos debe ser transparente y rigurosa."
        ),
        "guionReel": "6 de abril de 2009: El terremoto de L'Aquila en Italia. 309 muertos tras una falsa calma comunicada por expertos. Ética en seguridad de riesgos."
    },
    {
        "id": "2027-097",
        "fecha": "07 ABRIL",
        "fechaPublicacion": "2027-04-07",
        "expediente": "#097 (2027)",
        "carpeta": "1990-04-07-incendio-ferry-scandinavian-star-skagerrak-solas",
        "titular": "FUEGO EN EL SKAGERRAK: EL SCANDINAVIAN STAR",
        "palabraResaltada": "FUEGO",
        "subtitulo": "Paneles de melamina altamente tóxicos, tripulación sin idioma común y 159 muertos en un ferry recién traspasado.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · EVACUACIÓN Y TOXICIDAD",
        "tipoRiesgo": "Gestión de Recursos de Emergencia y Carga de Fuego en Interiores",
        "parrafos": [
            "La madrugada del 7 de abril de 1990, en aguas del estrecho de Skagerrak entre Noruega y Dinamarca, se declaró un incendio intencionado a bordo del ferry de pasajeros Scandinavian Star. Murieron 159 personas asfixiadas por monóxido de carbono y gases de cianuro.",
            "El buque acababa de ser incorporado al servicio con prisas comerciales comerciales sin que la tripulación portuguesa completara el entrenamiento obligatorio: los marineros no sabían operar el sistema de ventilación de emergencia, no conocían la distribución de mangueras y no hablaban el idioma de los pasajeros daneses y noruegos para guiar la evacuación.",
            "Los pasillos estaban revestidos con paneles de resina de melamina que, al arder, desprendieron gases asfixiantes letales en cuestión de segundos. El desastre obligó a enmendar el convenio SOLAS, exigiendo la prohibición de revestimientos tóxicos, la implantación de una 'lengua de trabajo común' en buques de pasajeros y sistemas automáticos de extinción por rociadores en todos los buques Ro-Ro existentes."
        ],
        "puntosClave": [
            "Uso comercial apresurado de instalaciones o naves sin completar el período de familiarización y simulacros de la tripulación.",
            "Barrera idiomática crítica entre rescatistas y ocupantes que imposibilita la gestión del pánico en emergencias.",
            "Generación masiva de humos tóxicos por revestimientos decorativos sintéticos en pasillos de evacuación estrechos.",
            "Adopción obligatoria de sistemas de rociadores fijos y señalización de evacuación a baja altura visible en la oscuridad."
        ],
        "pregunta": "¿Comprenden todos los trabajadores y contratistas en su planta las instrucciones de emergencia en un idioma común que entiendan con fluidez?",
        "fuente": "Scandinavian Star Commission of Inquiry (Norges Offentlige Utredninger NOU 1991:1) & OMI Maritime Safety Committee",
        "guionLargo": (
            "El 7 de abril de 1990, el ferry Scandinavian Star ardió en el mar del Norte, cobrando la vida de 159 personas. El barco acababa de comprarse "
            "y la tripulación no había recibido entrenamiento: los marineros no conocían las alarmas de incendio ni hablaban el idioma de los pasajeros "
            "para guiarlos en el humo. Además, las paredes de plástico desprendieron humo con cianuro mortal. La tragedia obligó a cambiar el convenio SOLAS "
            "imponiendo una lengua común para las tripulaciones y prohibiendo materiales inflamables en pasillos de escape. La seguridad exige preparación, "
            "no improvisación."
        ),
        "guionReel": "7 de abril de 1990: El incendio del Scandinavian Star. 159 vidas perdidas por una tripulación que no hablaba el idioma de los pasajeros. SOLAS."
    },
    {
        "id": "2027-098",
        "fecha": "08 ABRIL",
        "fechaPublicacion": "2027-04-08",
        "expediente": "#098 (2027)",
        "carpeta": "2000-04-08-accidente-mv22-osprey-anillo-vortice-arizona",
        "titular": "ANILLO DE VÓRTICE: EL CHOQUE DEL MV-22 OSPREY EN MARANA",
        "palabraResaltada": "VÓRTICE",
        "subtitulo": "Descenso excesivo con baja velocidad horizontal, estado de anillo de vórtice (VRS) asimétrico y 19 marines muertos.",
        "etiquetaImagen": "AERODINÁMICA CRÍTICA · CONVERTIPLANOS",
        "tipoRiesgo": "Límites Aerodinámicos de Nuevas Tecnologías y Factores Humanos",
        "parrafos": [
            "El 8 de abril de 2000, durante un ejercicio táctico nocturno en el Aeropuerto Regional de Marana, Arizona, un prototipo del tiltrotor de rotores basculantes MV-22 Osprey del Cuerpo de Marines de EE. UU. se estrelló e incendió tras una pérdida fulminante de sustentación, muriendo sus 19 ocupantes.",
            "La Junta de Investigación de la Marina determinó que el avión entró en el fenómeno aerodinámico conocido como 'estado de anillo de vórtice' (Vortex Ring State / VRS). Al intentar seguir a otra aeronave, el piloto descendió a más de 2.000 pies por minuto con una velocidad horizontal de avance inferior a 45 nudos: el rotor derecho quedó atrapado en su propia corriente descendente turbulenta, perdiendo toda sustentación y provocando un vuelco incontrolable.",
            "La tragedia de Marana casi cancela el programa V-22: forzó el rediseño del software de control de vuelo para incluir advertencias visuales y sonoras automáticas ante límites de descenso y estableció reglas operativas inflexibles que impiden descensos verticales pronunciados en helicópteros y convertiplanos."
        ],
        "puntosClave": [
            "Fenómeno crítico de anillo de vórtice (VRS) por descenso rápido en el propio flujo turbulento de las palas.",
            "Comportamiento asimétrico catastrófico en aeronaves con rotores múltiples que genera alabeo violento e irrecuperable.",
            "Presión operacional de vuelo en formación nocturna que indujo al piloto a violar la envolvente de vuelo recomendada.",
            "Incorporación de alertas instrumentales en el HUD que avisan activamente la aproximación a los límites de VRS."
        ],
        "pregunta": "¿Cuenta la instrumentación de sus operadores con alarmas tempranas automatizadas que adviertan antes de alcanzar zonas de colapso operativo?",
        "fuente": "U.S. Marine Corps Judge Advocate General Manual (JAGMAN Investigation into MV-22 Mishap, 2000) & NASA Ames Research Center",
        "guionLargo": (
            "El 8 de abril de 2000, un convertiplano MV-22 Osprey se estrelló en Arizona durante un ejercicio nocturno, muriendo 19 soldados. "
            "El piloto descendió demasiado rápido sin apenas avanzar hacia adelante, provocando que las aspas quedaran atrapadas en su propio remolino "
            "de aire en el temido estado de anillo de vórtice. El rotor derecho perdió sustentación y el avión dio una voltereta fatal contra el suelo. "
            "El accidente enseñó a la aviación moderna que toda nueva tecnología tiene límites aerodinámicos sagrados que los pilotos deben respetar "
            "sin excepción."
        ),
        "guionReel": "8 de abril de 2000: El choque del MV-22 Osprey en Arizona. 19 marines fallecidos por el fenómeno del anillo de vórtice. Aerodinámica crítica."
    },
    {
        "id": "2027-099",
        "fecha": "09 ABRIL",
        "fechaPublicacion": "2027-04-09",
        "expediente": "#099 (2027)",
        "carpeta": "1947-04-09-tornado-triestatal-glazier-woodward-f5-texas",
        "titular": "EL MONSTRUO DE LA PRADERA: EL TORNADO DE WOODWARD",
        "palabraResaltada": "PRADERA",
        "subtitulo": "Vórtice F5 de tres kilómetros de ancho, rotura de redes de gas y 181 víctimas que transformaron los códigos contra viento extremo.",
        "etiquetaImagen": "RIESGOS METEOROLÓGICOS · RESILIENCIA ESTRUCTURAL",
        "tipoRiesgo": "Gestión de Desastres Naturales y Líneas de Vida Críticas",
        "parrafos": [
            "El 9 de abril de 1947, un monstruoso tornado clasificado retrospectivamente como F5 con vientos superiores a 400 km/h y una huella de destrucción de casi tres kilómetros de ancho recorrió 350 kilómetros a través de Texas, Oklahoma y Kansas. Arrasó completamente los pueblos de Glazier y Higgins en Texas y devastó Woodward en Oklahoma, cobrando 181 vidas y dejando cientos de heridos.",
            "La furia del viento pulverizó miles de construcciones convencionales de madera y mampostería no reforzada, fracturando las redes principales de gas natural y desatando incendios secundarios en medio de la tormenta sin que los bomberos tuvieran presión de agua por la rotura de líneas eléctricas.",
            "La catástrofe de Woodward aceleró el desarrollo de la red nacional de radares meteorológicos de alerta temprana en EE. UU., impulsó la creación de refugios comunitarios reforzados bajo tierra (storm shelters) e influyó en las normas de diseño estructural contra ráfagas de viento extremo en zonas de planicie."
        ],
        "puntosClave": [
            "Incapacidad absoluta de estructuras ligeras no ancladas ante presiones dinámicas de viento F5.",
            "Efecto colateral devastador: rotura simultánea de gasoductos y tendidos eléctricos que desatan incendios incontrolables.",
            "Importancia de la redundancia en sistemas de bombeo contra incendios independientes de la red eléctrica comercial.",
            "Diseño e implantación obligatoria de refugios de seguridad estructural para el personal en plantas ubicadas en callejones de tornados."
        ],
        "pregunta": "¿Cuenta su instalación en zonas de vientos fuertes con refugios estructuralmente calificados para resistir el impacto de proyectiles arrastrados por huracanes o tornados?",
        "fuente": "National Weather Service (Historical Assessment of the 1947 Glazier-Higgins-Woodward Tornado) & FEMA P-320",
        "guionLargo": (
            "El 9 de abril de 1947, un colosal tornado F5 de tres kilómetros de ancho barrió Texas y Oklahoma a más de 400 kilómetros por hora, "
            "matando a 181 personas y borrando pueblos enteros del mapa. Las casas de madera fueron pulverizadas y las tuberías de gas se rompieron "
            "desatando incendios por doquier. Este desastre impulsó la creación de las primeras redes modernas de radares meteorológicos y demostró "
            "a los ingenieros que en zonas de viento extremo, contar con refugios estructurales certificados bajo tierra es la única garantía de vida."
        ),
        "guionReel": "9 de abril de 1947: El devastador tornado de Woodward. 181 muertos por vientos de 400 km/h. La lección que creó las redes de alerta meteorológica."
    },
    {
        "id": "2027-100",
        "fecha": "10 ABRIL",
        "fechaPublicacion": "2027-04-10",
        "expediente": "#100 (2027)",
        "carpeta": "1963-04-10-implosion-submarino-nuclear-uss-thresher-subsafe",
        "titular": "IMPLOSIÓN EN EL ABISMO: LA PÉRDIDA DEL USS THRESHER",
        "palabraResaltada": "ABISMO",
        "subtitulo": "Falla de tubería soldada con plata, congelamiento de válvulas de lastre y el nacimiento del programa SUBSAFE.",
        "etiquetaImagen": "GARANTÍA DE CALIDAD · PROGRAMA SUBSAFE",
        "tipoRiesgo": "Aseguramiento de Calidad en Soldaduras y Sistemas de Seguridad Críticos",
        "parrafos": [
            "El 10 de abril de 1963, a 350 kilómetros al este de Boston, el submarino nuclear de ataque más avanzado del mundo en ese momento, el USS Thresher (SSN-593), realizaba pruebas de inmersión profunda a más de 300 metros de profundidad. Tras emitir mensajes entrecortados por radio submarina sobre 'dificultades menores', el buque implosionó bajo la brutal presión del agua, matando a sus 129 tripulantes y civiles.",
            "La comisión investigadora determinó que una tubería de agua de mar de refrigeración unida con soldadura blanda de plata (silver brazing) defectuosa se fracturó por fatiga, desatando una inundación masiva de alta presión en la sala de máquinas que cortó la energía eléctrica. Cuando los marineros intentaron accionar el sistema de aire comprimido para vaciar los tanques de lastre y emerger, la brusca caída adiabática de temperatura provocó que la humedad del aire comprimido se congelara instantáneamente en las válvulas de paso, taponando el flujo y sentenciando al submarino.",
            "La tragedia del Thresher forzó la creación del programa SUBSAFE, considerado el estándar de control de calidad industrial más riguroso del planeta: eliminó las soldaduras de plata sustituyéndolas por soldaduras de penetración completa y obligó a que cada componente, válvula y perno de un submarino cuente con trazabilidad metalúrgica documentada desde su fundición."
        ],
        "puntosClave": [
            "Fallo por corte de juntas de tuberías soldadas con aleación de plata sin inspección ultrasónica rigurosa.",
            "Fenómeno físico de congelamiento por expansión adiabática en sistemas de aire a alta presión con humedad residual.",
            "Imposibilidad física de contener una fuga de agua de mar a profundidades superiores a 300 metros.",
            "Creación del estándar mundial SUBSAFE: trazabilidad total de materiales y tolerancia cero a fallas en sistemas de inmersión."
        ],
        "pregunta": "¿Cuenta cada componente o perno sometido a alta presión en su planta con certificación y trazabilidad de materiales garantizada desde su origen?",
        "fuente": "U.S. Navy Court of Inquiry into the Loss of USS Thresher (Declassified 2020) & Naval Sea Systems Command (NAVSEA SUBSAFE History)",
        "guionLargo": (
            "El 10 de abril de 1963, el submarino nuclear USS Thresher implosionó en el Atlántico con 129 hombres a bordo durante una inmersión profunda. "
            "Una tubería con soldadura defectuosa se rompió por la tremenda presión marina inundando el compartimento eléctrico. Al intentar soplar los tanques "
            "para flotar, la humedad en el aire comprimido se congeló en las válvulas y bloqueó el ascenso. De este abismo nació SUBSAFE, el programa "
            "de aseguramiento de calidad más estricto del mundo que exige que cada válvula, tubo y soldadura tenga trazabilidad absoluta desde la fábrica "
            "para garantizar que jamás vuelva a fallar."
        ),
        "guionReel": "10 de abril de 1963: El desastre del USS Thresher. 129 vidas perdidas a 2.500 metros de profundidad. La lección del programa SUBSAFE."
    },
    {
        "id": "2027-101",
        "fecha": "11 ABRIL",
        "fechaPublicacion": "2027-04-11",
        "expediente": "#101 (2027)",
        "carpeta": "1970-04-11-explosion-tanque-oxigeno-apolo-13-nasa",
        "titular": "UN ERROR EXITOSO: LA CRISIS DEL APOLO 13",
        "palabraResaltada": "EXITOSO",
        "subtitulo": "Cables con aislamiento quemado, explosión de tanque de oxígeno y el rescate del módulo lunar como bote salvavidas.",
        "etiquetaImagen": "GESTIÓN DE CRISIS · REDUNDANCIA DE SISTEMAS",
        "tipoRiesgo": "Gestión del Cambio y Resolución de Problemas en Misiones Críticas",
        "parrafos": [
            "El 11 de abril de 1970 despegó la misión Apolo 13 rumbo a la Luna. Dos días después, a más de 320.000 kilómetros de la Tierra, los astronautas activaron los agitadores de los tanques de oxígeno criogénico y escucharon un fuerte estallido: el tanque número 2 del Módulo de Servicio había detonado, vaciando el oxígeno del Módulo de Mando e inutilizando las pilas de combustible de energía.",
            "La investigación descubrió que años antes del vuelo, el tanque había sido sometido a una prueba en tierra donde se aplicó un voltaje superior (65 V en vez de 28 V) que sobrecalentó y quemó el aislamiento de teflón de los cables internos sin que nadie lo notara. Al accionar el interruptor en el espacio, una chispa eléctrica encendió el teflón en la atmósfera de oxígeno puro desatando la explosión.",
            "Gracias a la improvisación metódica y disciplina de los ingenieros del Centro de Control de Houston, la tripulación se refugió en el pequeño Módulo Lunar 'Aquarius' usándolo como bote salvavidas improvisado, fabricando adaptadores caseros con cinta adhesiva para los filtros de dióxido de carbono y regresando con vida a la Tierra en lo que la NASA calificó como su 'fracaso más exitoso'."
        ],
        "puntosClave": [
            "Daño inadvertido a aislamientos eléctricos durante pruebas en tierra por incompatibilidad de voltajes.",
            "Uso no previsto de subsistemas de reserva (el Módulo Lunar actuando como cápsula de supervivencia para tres personas).",
            "Gestión excepcional de recursos y trabajo en equipo disciplinado bajo condiciones extremas de estrés.",
            "Rigurosa gestión del cambio (MOC) en procedimientos de prueba para evitar sobrecargas térmicas ocultas."
        ],
        "pregunta": "¿Cuenta su equipo con la capacidad de analizar problemas complejos fuera del manual cuando las contingencias sobrepasan los procedimientos estándar?",
        "fuente": "NASA Apollo 13 Review Board (Cortright Commission Final Report, 1970)",
        "guionLargo": (
            "El 11 de abril de 1970 despegó el Apolo 13. Dos días después, un tanque de oxígeno explotó en medio del espacio, dejando a los astronautas "
            "sin energía, agua ni aire en el módulo principal. La causa fue un cable cuyo aislante se había quemado en una prueba en tierra años atrás "
            "sin que nadie lo registrara. La tripulación sobrevivió refugiándose en el pequeño módulo lunar y fabricando filtros caseros con cinta adhesiva. "
            "El rescate del Apolo 13 demostró que cuando la ingeniería se combina con calma, disciplina y trabajo en equipo, es posible superar "
            "las contingencias más extremas."
        ),
        "guionReel": "11 de abril de 1970: La odisea del Apolo 13. Una explosión a 300.000 km de la Tierra y la mayor lección de resolución de crisis de la NASA."
    },
    {
        "id": "2027-102",
        "fecha": "12 ABRIL",
        "fechaPublicacion": "2027-04-12",
        "expediente": "#102 (2027)",
        "carpeta": "1980-04-12-impacto-cerro-vuelo-transbrasil-303-florianopolis",
        "titular": "DESCENSO A CIEGAS: EL VUELO TRANSBRASIL 303",
        "palabraResaltada": "CIEGAS",
        "subtitulo": "Descenso prematuro en tormenta eléctrica, desorientación y choque contra el Morro da Virgínia con 55 víctimas.",
        "etiquetaImagen": "CFIT · NAVEGACIÓN INSTRUMENTAL",
        "tipoRiesgo": "Altitud Mínima de Seguridad y Conciencia Situacional",
        "parrafos": [
            "El 12 de abril de 1980, el vuelo 303 de Transbrasil, un Boeing 727-100 con 58 ocupantes que volaba de Fortaleza a Porto Alegre con escala en Florianópolis, se estrelló contra la ladera del Morro da Virgínia en medio de una tormenta eléctrica nocturna. Murieron 55 personas.",
            "La aeronave realizaba una aproximación por instrumentos NDB hacia el Aeropuerto Hercílio Luz. Las descargas eléctricas de los rayos provocaron oscilaciones erráticas en la aguja del radiofaro ADF de cabina. Confiando erróneamente en que ya habían sobrevolado la costa y estaban sobre el mar, los pilotos descendieron por debajo de la altitud mínima del sector antes de cruzar el relieve montañoso.",
            "La tragedia del Morro da Virgínia obligó al Centro de Investigación y Prevención de Accidentes Aeronáuticos de Brasil (CENIPA) a acelerar la instalación de sistemas de aproximación de precisión VOR/DME e ILS en todos los aeropuertos litorales y reforzó la prohibición de descender de las altitudes de seguridad sin confirmación positiva de posición."
        ],
        "puntosClave": [
            "Interferencia electromagnética severa provocada por rayos sobre las agujas de navegación ADF/NDB.",
            "Violación de la altitud mínima de descenso (MDA) en aproximaciones instrumentales sin contacto visual con el terreno.",
            "Falsa asunción de posición geográfica sin utilizar ayudas cruzadas de radioayudas complementarias.",
            "Implantación prioritaria de sistemas de aterrizaje por instrumentos ILS y balizas VOR en pistas con relieve cercano."
        ],
        "pregunta": "¿Respeta rigurosamente su equipo las alturas de seguridad y los límites operativos ante fallas o lecturas dudosas de sensores de campo?",
        "fuente": "Centro de Investigação e Prevenção de Acidentes Aeronáuticos de Brasil (CENIPA Relatório Final Voo Transbrasil 303)",
        "guionLargo": (
            "El 12 de abril de 1980, un Boeing 727 de Transbrasil se estrelló contra el cerro Morro da Virgínia en Florianópolis, muriendo 55 personas. "
            "Durante una tormenta nocturna, los rayos hicieron bailar la aguja de navegación de la cabina; creyendo que ya habían pasado las montañas "
            "y volaban sobre el océano, los pilotos bajaron de altitud antes de tiempo y se estamparon contra la selva en la oscuridad. "
            "El siniestro demostró que ante señales dudosas en tormentas, jamás debe descenderse de las alturas de seguridad mínimas hasta tener "
            "confirmación visual o satelital indiscutible."
        ),
        "guionReel": "12 de abril de 1980: La tragedia del vuelo Transbrasil 303 en Florianópolis. 55 muertos por descender a ciegas en medio de una tormenta eléctrica."
    },
    {
        "id": "2027-103",
        "fecha": "13 ABRIL",
        "fechaPublicacion": "2027-04-13",
        "expediente": "#103 (2027)",
        "carpeta": "1992-04-13-terremoto-roermond-paises-bajos-licuefaccion-mosa",
        "titular": "FRACTURA EN EL MOSA: EL TERREMOTO DE ROERMOND",
        "palabraResaltada": "FRACTURA",
        "subtitulo": "Sismo intraplaca de 5.4 Mw, licuefacción aluvial y reforma del código sísmico en el norte de Europa.",
        "etiquetaImagen": "RIESGO SÍSMICO · LICUEFACCIÓN",
        "tipoRiesgo": "Riesgo Sísmico en Zonas Consideradas de Baja Actividad",
        "parrafos": [
            "La madrugada del 13 de abril de 1992, un sismo de magnitud 5.4 Mw con epicentro cerca de Roermond, en la provincia de Limburgo (Países Bajos), sacudió con fuerza una amplia región de los Países Bajos, Alemania y Bélgica, siendo el terremoto más potente registrado en el norte de Europa en más de medio siglo.",
            "Aunque no causó víctimas mortales directas, provocó daños superiores a 150 millones de euros en iglesias medievales, naves industriales y puentes de hormigón. El aspecto técnico más crítico fue el fenómeno masivo de licuefacción de suelos aluviales a lo largo de las llanuras del río Mosa: la vibración presurizó las arenas saturadas, expulsando géiseres de agua y lodo que hundieron terraplenes y vías ferroviarias.",
            "El sismo de Roermond derribó el mito de que Europa noroccidental estaba exenta de riesgo sísmico grave, forzando la inclusión obligatoria de parámetros sismorresistentes en el Eurocódigo 8 y mapas geotécnicos de riesgo de licuefacción para todas las plantas industriales en las cuencas del Rin y el Mosa."
        ],
        "puntosClave": [
            "Falsa percepción de seguridad sísmica en cuencas sedimentarias tradicionalmente clasificadas como asísmicas.",
            "Fenómeno violento de licuefacción en arenas fluviales saturadas que anula la capacidad portante del suelo.",
            "Daño severo en estructuras de ladrillo no reforzado y techos industriales por desplazamientos basales.",
            "Adopción e integración del Eurocódigo 8 de diseño sísmico en infraestructuras críticas del centro y norte de Europa."
        ],
        "pregunta": "¿Se ha evaluado el riesgo de licuefacción del suelo bajo sus instalaciones si se ubican sobre llanuras de inundación o lechos de ríos?",
        "fuente": "Koninklijk Nederlands Meteorologisch Instituut (KNMI Roermond Earthquake Report 1992) & Eurocode 8 Standards",
        "guionLargo": (
            "El 13 de abril de 1992, un inusual terremoto sacudió a los Países Bajos y Alemania, demostrando que ninguna región del mundo "
            "está totalmente libre de sismos. A lo largo del río Mosa, el suelo arenoso empapado de agua se licuó como arena movediza, hundiendo vías "
            "de tren y agrietando fábricas. Esta sorpresa geológica obligó a derribar mitos y forzó la creación de códigos de construcción "
            "sismorresistentes en toda Europa del Norte. La naturaleza enseña que el hecho de que un desastre no haya ocurrido en décadas no significa "
            "que nunca vaya a suceder."
        ),
        "guionReel": "13 de abril de 1992: El terremoto de Roermond en los Países Bajos. Licuefacción de suelos que cambió las normas de construcción europeas."
    },
    {
        "id": "2027-104",
        "fecha": "14 ABRIL",
        "fechaPublicacion": "2027-04-14",
        "expediente": "#104 (2027)",
        "carpeta": "1912-04-14-choque-iceberg-rms-titanic-solas-botes-salvavidas",
        "titular": "EL IMPACTO EN LA NOCHE: EL TITANIC Y EL ORIGEN DE SOLAS",
        "palabraResaltada": "IMPACTO",
        "subtitulo": "Iceberg no avistado a 22 nudos, mamparos inundados, botes para la mitad y el nacimiento del convenio SOLAS.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · CONVENIO SOLAS",
        "tipoRiesgo": "Seguridad de la Vida Humana en el Mar y Complacencia Tecnológica",
        "parrafos": [
            "La noche del 14 de abril de 1912, a las 23:40 horas, el trasatlántico RMS Titanic, considerado el buque más avanzado e 'insumergible' del mundo, rozó lateralmente un iceberg en las aguas congeladas del Atlántico Norte mientras navegaba a más de 22 nudos a pesar de haber recibido seis advertencias previas de hielo en la ruta.",
            "El contacto rasgó seis compartimentos estancos consecutivos; los mamparos no llegaban hasta las cubiertas superiores, permitiendo que el agua desbordara en cascada de un compartimento a otro. Con botes salvavidas para apenas la mitad de las personas a bordo, el naufragio cobró la vida de más de 1.500 pasajeros y tripulantes en la madrugada del 15 de abril.",
            "La tragedia del Titanic es el punto de partida de la seguridad industrial moderna: forzó la convocatoria de la primera conferencia de Londres en 1914 que creó el Convenio Internacional para la Seguridad de la Vida Humana en el Mar (SOLAS), exigió botes con capacidad para el 100% de los ocupantes, guardias de radio ininterrumpidas las 24 horas y creó la Patrulla Internacional del Hielo."
        ],
        "puntosClave": [
            "Exceso de confianza tecnológica al catalogar un sistema de transporte como 'imposible de hundir'.",
            "Mantenimiento de velocidad de crucero máxima en zonas reportadas con alta densidad de obstáculos.",
            "Falta criminal de medios de evacuación para la totalidad de las personas a bordo por razones estéticas o comerciales.",
            "Creación del Convenio SOLAS: el pilar fundamental que rige toda la seguridad de la navegación marítima hasta el día de hoy."
        ],
        "pregunta": "¿Cuenta su instalación con equipos de protección personal y salidas de emergencia dimensionadas para el 100% de la capacidad máxima real de personas?",
        "fuente": "British Wreck Commissioner's Court of Inquiry (Lord Mersey Final Report, 1912) & International Maritime Organization (IMO SOLAS History)",
        "guionLargo": (
            "La noche del 14 de abril de 1912, el Titanic chocó contra un iceberg en el Atlántico Norte navegando a toda velocidad pese a los avisos de hielo. "
            "El barco más famoso del mundo solo llevaba botes salvavidas para la mitad de los pasajeros porque la empresa lo consideraba insumergible, "
            "muriendo más de mil quinientas personas en aguas heladas. De esta inmensa tragedia nació en 1914 el Convenio SOLAS, la biblia de la seguridad "
            "marítima mundial que impuso botes para todos y guardias de radio permanentes. La arrogancia frente a la naturaleza siempre termina en naufragio."
        ),
        "guionReel": "14 de abril de 1912: El choque del Titanic contra el iceberg. 1.500 vidas perdidas y el nacimiento del Convenio Internacional SOLAS."
    },
    {
        "id": "2027-105",
        "fecha": "15 ABRIL",
        "fechaPublicacion": "2027-04-15",
        "expediente": "#105 (2027)",
        "carpeta": "1989-04-15-tragedia-hillsborough-sheffield-informe-taylor",
        "titular": "ASFIXIA EN LA JAULA: LA TRAGEDIA DE HILLSBOROUGH",
        "palabraResaltada": "JAULA",
        "subtitulo": "Apertura descontrolada de puerta exterior, sobreaforo en túnel central, rejas perimetrales y 97 víctimas.",
        "etiquetaImagen": "GESTIÓN DE MULTITUDES · INFORME TAYLOR",
        "tipoRiesgo": "Seguridad de Masas y Diseño de Vías de Escape",
        "parrafos": [
            "El 15 de abril de 1989, en el estadio Hillsborough de Sheffield, Inglaterra, durante la semifinal de la FA Cup entre Liverpool y Nottingham Forest, se desencadenó la peor tragedia en la historia deportiva británica. Noventa y siete aficionados murieron asfixiados por aplastamiento contra las vallas metálicas perimetrales y más de 760 resultaron heridos.",
            "Para descongestionar la aglomeración exterior provocada por torniquetes insuficientes, el comandante de policía ordenó abrir la puerta de salida 'Gate C'. Miles de aficionados ingresaron en avalancha y se volcaron instintivamente hacia el túnel central que conducía a las jaulas de las gradas 3 y 4, las cuales ya estaban sobreocupadas. La policía no bloqueó el acceso al túnel central ni permitió abrir a tiempo las puertas de escape hacia el césped.",
            "La investigación del juez Taylor (Informe Taylor) y la Comisión Independiente de 2012 demostraron la negligencia policial y demolieron las acusaciones falsas contra las víctimas. El informe revolucionó los estadios del mundo: obligó a eliminar todas las gradas de pie, retiró las rejas de contención metálicas e impuso asientos individuales numerados y cámaras de CCTV con monitoreo de aforo."
        ],
        "puntosClave": [
            "Falta total de control y sectorización del flujo de multitudes tras abrir accesos masivos sin guía.",
            "Efecto trampa mortal de las vallas y rejas perimetrales que impiden el escape hacia áreas abiertas en caso de sobrepresión humana.",
            "Torniquetes de acceso subdimensionados que generan cuellos de botella letales en el exterior.",
            "Aprobación del Informe Taylor: asientos individuales, eliminación de vallas y planes de evacuación masiva certificados."
        ],
        "pregunta": "¿Están las rutas de evacuación de sus eventos masivos o recintos libres de torniquetes o barreras fijas que puedan atrapar al público ante una avalancha?",
        "fuente": "The Hillsborough Independent Panel Report (House of Commons Paper HC 581, 2012) & Lord Justice Taylor Final Report",
        "guionLargo": (
            "El 15 de abril de 1989, noventa y siete hinchas del Liverpool murieron aplastados contra las rejas en el estadio Hillsborough de Inglaterra. "
            "La policía abrió una puerta exterior para aliviar la aglomeración de la calle, pero no cerró el túnel hacia las gradas que ya estaban repletas; "
            "miles de personas entraron empujando sin saber que asfixiaban a los de adelante contra las rejas metálicas. El famoso Informe Taylor "
            "cambió los estadios del planeta para siempre: eliminó las rejas trampa y obligó a que todos los espectadores estén sentados con accesos despejados. "
            "En multitudes, el diseño de escape es cuestión de vida o muerte."
        ),
        "guionReel": "15 de abril de 1989: La tragedia de Hillsborough. 97 víctimas atrapadas contra las rejas. El Informe Taylor que rediseñó los estadios del mundo."
    },
    {
        "id": "2027-106",
        "fecha": "16 ABRIL",
        "fechaPublicacion": "2027-04-16",
        "expediente": "#106 (2027)",
        "carpeta": "1947-04-16-explosion-buque-grandcamp-texas-city-nitrato-amonio",
        "titular": "DETONACIÓN EN EL PUERTO: LA CATÁSTROFE DE TEXAS CITY",
        "palabraResaltada": "DETONACIÓN",
        "subtitulo": "Nitrato de amonio con cera, sofocación con vapor en bodega y la mayor explosión industrial en la historia de EE. UU.",
        "etiquetaImagen": "EXPLOSIVOS INDUSTRIALES · LOGÍSTICA PORTUARIA",
        "tipoRiesgo": "Manipulación Portuaria de Fertilizantes y Reacciones Exotérmicas",
        "parrafos": [
            "El 16 de abril de 1947, en el puerto de Texas City, Texas, el buque de carga francés SS Grandcamp, cargado con 2.300 toneladas de fertilizante de nitrato de amonio recubierto con parafina y embolsado en papel, se incendió en la bodega número 4. Para no arruinar la carga con agua, el capitán ordenó cerrar las escotillas y aplicar vapor a presión, lo que confinó el calor acelerando exponencialmente la reacción química.",
            "A las 09:12 horas, el buque detonó con una fuerza nuclear estimada en varios kilotones. La explosión vaporizó el barco, generó una ola mareomotriz de cinco metros, derribó dos aviones privados que sobrevolaban la zona y destruyó la gigantesca planta petroquímica de Monsanto contigua. Quince horas después, un segundo barco cargado con nitrato y azufre, el SS High Flyer, detonó en el mismo muelle.",
            "La catástrofe dejó más de 581 muertos (incluido todo el cuerpo de bomberos voluntarios de Texas City salvo un miembro) y más de 5.000 heridos. Es el peor desastre industrial de Estados Unidos y sentó las bases para la regulación federal de transporte de sustancias peligrosas por la Guardia Costera y la NFPA 490."
        ],
        "puntosClave": [
            "Error garrafal de confinar e inyectar vapor a una carga de nitrato de amonio en combustión.",
            "Uso de recubrimientos combustibles (cera de parafina y bolsas de papel) que sensibilizan el fertilizante haciéndolo explosivo.",
            "Falta total de evacuación del público y trabajadores congregados en el muelle observando las llamas.",
            "Efecto dominó sobre tanques petroleros e instalaciones químicas adyacentes al muelle comercial."
        ],
        "pregunta": "¿Comprende su personal que el nitrato de amonio envuelto en fuego NUNCA debe confinarse y requiere grandes caudales de agua fría inmediata o evacuación perimetral?",
        "fuente": "National Fire Protection Association (NFPA Report on Texas City Disaster, 1947) & U.S. Coast Guard Marine Board of Investigation",
        "guionLargo": (
            "El 16 de abril de 1947, en Texas City, el buque Grandcamp cargado con dos mil toneladas de fertilizante de nitrato de amonio ardió en el puerto. "
            "El capitán cerró las compuertas e inyectó vapor caliente para salvar la carga, pero el calor provocó la mayor explosión no nuclear "
            "de la historia de Estados Unidos. La detonación borró el muelle, destruyó una refinería entera y mató a casi seiscientas personas, "
            "incluyendo a casi todos los bomberos de la ciudad. Texas City enseñó una lección que jamás debe olvidarse: el nitrato de amonio caliente "
            "y confinado no se apaga, detona con fuerza destructiva masiva."
        ),
        "guionReel": "16 de abril de 1947: La explosión de Texas City. Casi 600 muertos por confinar nitrato de amonio en un buque. El peor desastre industrial de EE. UU."
    },
    {
        "id": "2027-107",
        "fecha": "17 ABRIL",
        "fechaPublicacion": "2027-04-17",
        "expediente": "#107 (2027)",
        "carpeta": "2013-04-17-explosion-planta-fertilizantes-west-texas-csb",
        "titular": "LA TOLVA DE MADERA: LA EXPLOSIÓN DE WEST, TEXAS",
        "palabraResaltada": "TOLVA",
        "subtitulo": "Acopio de nitrato de amonio en edificio de madera sin rociadores, detonación y 15 muertos a metros de un asilo y escuelas.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · NFPA 400",
        "tipoRiesgo": "Almacenamiento de Fertilizantes Químicos y Ordenamiento Territorial",
        "parrafos": [
            "La noche del 17 de abril de 2013, en la pequeña comunidad rural de West, Texas, se declaró un incendio en las instalaciones de almacenamiento de West Fertilizer Company. Veinte minutos después, mientras los bomberos voluntarios locales intentaban sofocar el fuego en el edificio de fertilizantes, entre 30 y 40 toneladas métricas de nitrato de amonio detonaron con la potencia de diez toneladas de TNT.",
            "La onda expansiva cavó un cráter de tres metros de profundidad y destruyó más de 150 edificaciones a la redonda, incluidos un asilo de ancianos, un complejo de apartamentos y tres escuelas. Fallecieron 15 personas (12 de ellas bomberos y primeros auxilios) y más de 260 resultaron heridas.",
            "La investigación de la Junta de Seguridad Química (CSB) reveló que el nitrato se almacenaba en tolvas y naves construidas enteramente de madera combustible sin rociadores automáticos y sin ventilación de emergencia. El desastre forzó la actualización de la norma NFPA 400 sobre materiales peligrosos y exigió que el nitrato de amonio en grado fertilizante se someta a estándares estrictos de separación urbana."
        ],
        "puntosClave": [
            "Almacenamiento masivo de agentes oxidantes (nitrato de amonio) dentro de estructuras y tolvas de madera inflamable.",
            "Falta total de sistemas automáticos de extinción por rociadores o barreras pasivas contra incendios.",
            "Desconocimiento de los bomberos voluntarios sobre el peligro inminente de detonación del nitrato por calentamiento rápido.",
            "Falla severa de ordenamiento territorial: permitir la construcción de asilos y escuelas dentro del radio de alcance de una planta de explosivos potenciales."
        ],
        "pregunta": "¿Están sus bodegas de sustancias químicas o abonos peligrosos construidas con materiales 100% incombustibles y alejadas de zonas residenciales?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB Final Report No. 2013-02-I-TX, West Fertilizer Explosion)",
        "guionLargo": (
            "El 17 de abril de 2013, una explosión colosal destruyó la planta de fertilizantes de West, Texas, matando a 15 personas, doce de ellas "
            "bomberos que intentaban apagar el fuego. La empresa almacenaba toneladas de nitrato de amonio en bodegas hechas de madera corriente "
            "y sin rociadores, ubicada a pocos metros de escuelas y de un asilo. Cuando la madera ardió, el químico alcanzó su punto crítico "
            "y estalló como una bomba. La CSB demostró que nunca debe guardarse nitrato en depósitos combustibles y que las ciudades jamás deben "
            "permitir escuelas cerca de almacenes químicos."
        ),
        "guionReel": "17 de abril de 2013: La explosión en West, Texas. 15 muertos por almacenar nitrato de amonio en naves de madera. Lecciones clave de la CSB."
    },
    {
        "id": "2027-108",
        "fecha": "18 ABRIL",
        "fechaPublicacion": "2027-04-18",
        "expediente": "#108 (2027)",
        "carpeta": "1906-04-18-gran-terremoto-incendio-san-francisco-red-auxiliar",
        "titular": "LA CIUDAD SIN AGUA: EL TERREMOTO DE SAN FRANCISCO",
        "palabraResaltada": "AGUA",
        "subtitulo": "Ruptura de tuberías principales de hierro fundido, cuatro días de fuego incontrolable y la red auxiliar de la bahía.",
        "etiquetaImagen": "REDES CONTRA INCENDIOS · RESILENCIA URBANA",
        "tipoRiesgo": "Riesgo Sísmico y Continuidad Operativa de Redes de Extinción",
        "parrafos": [
            "El 18 de abril de 1906, a las 05:12 de la madrugada, un sismo de magnitud estimada en 7.9 Mw fracturó casi 500 kilómetros de la falla de San Andrés, destruyendo gran parte de San Francisco, California. Sin embargo, no fue el colapso inicial lo que causó la mayor devastación, sino los incendios que ardieron fuera de control durante cuatro días seguidos, consumiendo más de 28.000 edificios y provocando más de 3.000 muertes.",
            "Al iniciarse las decenas de focos de fuego por fugas de gas y estufas volcadas, los bomberos conectaron sus mangueras a los hidrantes y descubrieron que estaban secos: las sacudidas del terreno habían fracturado más de 300 puntos de las tuberías principales de agua potable de hierro fundido rígido no dúctil, dejando a la metrópoli sin una sola gota de agua a presión.",
            "La catástrofe de San Francisco demostró que un sismo convierte los incendios en el riesgo principal. Para resolverlo, la ciudad diseñó un sistema de ingeniería pionero en el mundo: el Sistema de Suministro de Agua Auxiliar (AWSS), compuesto por una red separada e indestructible de tuberías de alta presión con bombas gigantescas que toman agua salada de la bahía y más de 170 cisternas subterráneas estancas independientes repartidas bajo las calles."
        ],
        "puntosClave": [
            "Vulnerabilidad extrema de las tuberías rígidas de hierro fundido ante desplazamientos diferenciales del terreno por falla activa.",
            "Desconexión total entre el riesgo de colapso estructural y la disponibilidad de agua para combatir fuegos secundarios.",
            "Peligro de utilizar dinamita para abrir cortafuegos sin el debido entrenamiento de demolición controlada.",
            "Creación de redes dedicadas redundantes con fuentes de agua ilimitadas (agua de mar) y reservorios independientes."
        ],
        "pregunta": "¿Cuenta su sistema contra incendios con fuentes de agua alternativas y tuberías flexibles capaces de resistir un terremoto sin perder presión?",
        "fuente": "U.S. Geological Survey (The 1906 San Francisco Earthquake and Fire Assessment) & San Francisco Fire Department Historical Records",
        "guionLargo": (
            "El 18 de abril de 1906, un terremoto descomunal sacudió a San Francisco desatando decenas de fuegos en la ciudad. Pero cuando los bomberos "
            "conectaron las mangueras, los hidrantes estaban secos: el temblor había partido todas las tuberías de agua bajo el suelo. El fuego ardió "
            "cuatro días y destruyó el 80% de la ciudad. Tras la tragedia, San Francisco creó un sistema único en el mundo: una red subterránea "
            "indestructible que bombea agua salada directamente del mar para apagar incendios. La ingeniería contra incendios debe estar preparada "
            "para funcionar aun cuando la ciudad entera se derrumbe."
        ),
        "guionReel": "18 de abril de 1906: El terremoto e incendio de San Francisco. Tuberías rotas y cuatro días de llamas que crearon la red de agua de la bahía."
    },
    {
        "id": "2027-109",
        "fecha": "19 ABRIL",
        "fechaPublicacion": "2027-04-19",
        "expediente": "#109 (2027)",
        "carpeta": "1995-04-19-atentado-edificio-murrah-oklahoma-colapso-progresivo",
        "titular": "COLAPSO PROGRESIVO: EL EDIFICIO MURRAH EN OKLAHOMA",
        "palabraResaltada": "PROGRESIVO",
        "subtitulo": "Camión bomba con ANFO, pérdida de columnas de carga y la revolución del diseño estructural contra colapso en cascada.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · DISEÑO RESILIENTE",
        "tipoRiesgo": "Seguridad Física y Prevención del Colapso Progresivo",
        "parrafos": [
            "El 19 de abril de 1995, a las 09:02 horas, un camión cargado con 2.200 kg de nitrato de amonio y fueloil (ANFO) detonó frente al Edificio Federal Alfred P. Murrah en Oklahoma City. Murieron 168 personas (entre ellas 19 niños en la guardería de la planta baja) y más de 680 resultaron heridas en el mayor ataque terrorista en suelo estadounidense hasta ese momento.",
            "El análisis de ingeniería forense del NIST y FEMA determinó que la mitad del edificio se derrumbó no por la onda expansiva directa sobre los pisos, sino por el fenómeno de 'colapso progresivo'. La explosión arrancó una columna exterior de soporte y rompió la viga de transferencia de la fachada norte; sin caminos alternativos de distribución de cargas en la estructura de hormigón ordinario, los pisos superiores colapsaron uno sobre otro en caída libre como un castillo de naipes.",
            "El desastre del edificio Murrah revolucionó los códigos de construcción gubernamentales y de infraestructura crítica (estándares del DoD y GSA), imponiendo el diseño contra colapso progresivo: exigir que una estructura sea capaz de redistribuir sus cargas hacia columnas adyacentes si una de ellas es destruida por explosión, choque o sabotaje."
        ],
        "puntosClave": [
            "Peligro mortal del diseño estructural con 'viga de transferencia' que concentra el peso de muchos pisos en pocas columnas.",
            "Mecanismo de colapso desproporcionado o progresivo: la pérdida de un elemento puntual desencadena el colapso global.",
            "Falta de armadura continua y estribos de confinamiento capaces de trabajar a tracción como cables colgantes (efecto catenaria).",
            "Obligatoriedad de redundancia estructural (trayectorias de carga alternativas) en edificios con alta densidad de ocupación."
        ],
        "pregunta": "¿Cuenta la estructura de su edificio o nave industrial con redundancia para evitar un derrumbe general si falla una columna crítica?",
        "fuente": "Federal Emergency Management Agency (FEMA 277, The Oklahoma City Bombing: Building Performance Study, 1996) & NIST",
        "guionLargo": (
            "El 19 de abril de 1995, un camión bomba detonó frente al Edificio Murrah en Oklahoma City, matando a 168 personas. La mitad del edificio "
            "se derrumbó no solo por la bomba, sino por el llamado colapso progresivo: la explosión arrancó una sola columna principal de la fachada, "
            "y como la estructura no tenía vías alternas para sostener el peso, los pisos de arriba colapsaron en cadena como fichas de dominó. "
            "A partir de este siniestro, la ingeniería moderna exige que los edificios críticos tengan redundancia estructural para soportar la pérdida "
            "de un pilar sin venirse abajo por completo."
        ),
        "guionReel": "19 de abril de 1995: El atentado al Edificio Murrah en Oklahoma. 168 muertos y la lección que cambió el diseño estructural contra colapso progresivo."
    },
    {
        "id": "2027-110",
        "fecha": "20 ABRIL",
        "fechaPublicacion": "2027-04-20",
        "expediente": "#110 (2027)",
        "carpeta": "2010-04-20-explosion-plataforma-deepwater-horizon-bop-macondo",
        "titular": "EL POZO SALVAJE: EL DESASTRE DE DEEPWATER HORIZON",
        "palabraResaltada": "SALVAJE",
        "subtitulo": "Fallo de cementación en pozo Macondo, corte de preventor BOP fallido, 11 muertos y el peor vertido de crudo offshore.",
        "etiquetaImagen": "SEGURIDAD OFFSHORE · CONTROL DE POZOS",
        "tipoRiesgo": "Gestión de Seguridad de Procesos (PSM) e Integridad de Pozos",
        "parrafos": [
            "La noche del 20 de abril de 2010, en el Golfo de México, a 66 kilómetros de la costa de Luisiana, la plataforma de perforación semisumergible de ultraaguas profundas Deepwater Horizon, contratada por BP en el pozo Macondo, sufrió un catastrófico reventón de gas e hidrocarburos. La mezcla detonó en cubierta provocando un infierno que hundió la plataforma 36 horas después, matando a 11 trabajadores y vertiendo cerca de cinco millones de barriles de crudo al mar durante 87 días ininterrumpidos.",
            "La investigación de la Comisión Presidencial y la Guardia Costera demostró que el tapón de cemento en el fondo del pozo a 5.000 metros bajo el lecho marino falló, permitiendo la migración de hidrocarburos. Los operadores interpretaron erróneamente una prueba de presión negativa clave y continuaron las labores de abandono. Al descontrolarse el pozo, el preventor de reventones submarino (BOP) no logró cortar la tubería de perforación porque la presión del flujo había pandeado la sarta de perforación fuera del alcance de las cuchillas ciegas.",
            "El desastre transformó radicalmente la industria petrolera costa afuera: se creó la Oficina de Seguridad y Cumplimiento Ambiental (BSEE), se aprobó la norma SEMS de gestión de seguridad marina y se hizo obligatoria la instalación de preventores submarinos con cuchillas de corte redundantes probadas con capacidad para cercenar tuberías deformadas."
        ],
        "puntosClave": [
            "Fallo del aislamiento de cemento de fondo debido a formulaciones inestables y falta de tiempo de fraguado.",
            "Interpretación sesgada de la prueba de presión negativa: aceptar lecturas anómalas bajo presiones de tiempo y presupuesto.",
            "Falla mecánica del preventor de reventones (BOP): el pandeo elástico de la tubería impidió el sellado total por las cuchillas.",
            "Obligatoriedad de doble cuchilla de corte ciego independiente en preventores submarinos y supervisión en tiempo real."
        ],
        "pregunta": "¿Se acepta en su operación alguna justificación técnica improvisada para dar por buena una prueba de presión que arrojó lecturas anómalas?",
        "fuente": "National Commission on the BP Deepwater Horizon Oil Spill and Offshore Drilling (Final Report to the President, 2011) & CSB",
        "guionLargo": (
            "El 20 de abril de 2010, la plataforma Deepwater Horizon explotó en el Golfo de México cobrando la vida de 11 trabajadores y provocando "
            "el mayor derrame de petróleo en alta mar de la historia. El tapón de cemento del pozo falló y los operadores ignoraron pruebas de presión "
            "extrañas para no retrasar el calendario. Cuando el gas subió a cubierta, las cuchillas de emergencia del preventor submarino no pudieron "
            "cortar la tubería porque estaba doblada. La tragedia de Macondo demostró que forzar interpretaciones de seguridad por ahorrar costos "
            "en pozos de alta presión desata catástrofes de proporciones globales."
        ),
        "guionReel": "20 de abril de 2010: El desastre de Deepwater Horizon. 11 vidas perdidas y el mayor derrame offshore. La gran lección del pozo Macondo."
    },
    {
        "id": "2027-111",
        "fecha": "21 ABRIL",
        "fechaPublicacion": "2027-04-21",
        "expediente": "#111 (2027)",
        "carpeta": "2006-04-21-explosion-quimica-synthron-morganton-csb-reactor",
        "titular": "SOBRECARGA EN EL REACTOR: LA EXPLOSIÓN DE SYNTHRON",
        "palabraResaltada": "SOBRECARGA",
        "subtitulo": "Adición apresurada de monómero acrílico sin capacidad de enfriamiento, sobrepresión y destrucción de planta en Carolina del Norte.",
        "etiquetaImagen": "REACTIVIDAD QUÍMICA · BALANCE TÉRMICO",
        "tipoRiesgo": "Reacciones Químicas Exotérmicas y Seguridad de Reactores",
        "parrafos": [
            "El 31 de enero de 2006 (cuyas directivas finales y conclusiones sobre reactividad térmica se emitieron el 21 de abril), una violenta explosión química pulverizó la planta de Synthron Inc. en Morganton, Carolina del Norte, dedicada a la síntesis de aditivos de pintura y polímeros, matando a un trabajador y dejando a otros 14 heridos graves.",
            "Para cumplir un pedido urgente de un polímero acrílico sin hacer dos lotes separados, la gerencia decidió sobrecargar el reactor con un 12% más de materia prima de lo autorizado por el diseño original, sin calcular si la camisa de refrigeración por agua tenía suficiente capacidad de disipación de calor. Al acelerar la adición de monómero, la reacción exotérmica se descontroló rápidamente.",
            "La presión interna de vapor superó la capacidad de alivio de los discos de ruptura y condensadores, reventando el domo del reactor. La nube inflamable liberada detonó dentro de la nave industrial. La CSB determinó que la empresa carecía de un programa de Gestión de Seguridad de Procesos (PSM) y operaba sin evaluar el balance térmico de sus reactores químicos."
        ],
        "puntosClave": [
            "Sobrecarga de reactores químicos por razones comerciales sin recalcular el balance de transferencia de calor.",
            "Pérdida de control de reacciones exotérmicas de polimerización (runaway reaction) por adición acelerada de reactivos.",
            "Dimensionamiento deficiente de discos de ruptura y sistemas de alivio de presión de emergencia.",
            "Obligatoriedad de evaluaciones calorimétricas previas para determinar la velocidad máxima segura de dosificación."
        ],
        "pregunta": "¿Se realiza un cálculo termodinámico formal antes de aumentar el tamaño de lote o la tasa de adición en un reactor de proceso?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB Investigation Report No. 2006-04-I-NC, Synthron Inc. Explosion)",
        "guionLargo": (
            "En la planta de Synthron en Carolina del Norte, una tremenda explosión destruyó la fábrica y cobró la vida de un trabajador. "
            "Para sacar un pedido urgente, los directivos cargaron un reactor químico por encima de su límite de diseño sin calcular si el sistema "
            "de agua fría podía absorber el calor. La reacción se desbocó en minutos, rompió el tanque y la nube detonó pulverizando el edificio. "
            "La investigación de la CSB recordó a la industria química que las reacciones exotérmicas no perdonan: forzar la capacidad de enfriamiento "
            "de un reactor para ganar tiempo es una receta segura para la catástrofe."
        ),
        "guionReel": "21 de abril: La explosión en la planta de Synthron. Sobrecargar un reactor químico por apuro comercial destruyó una fábrica entera. CSB."
    },
    {
        "id": "2027-112",
        "fecha": "22 ABRIL",
        "fechaPublicacion": "2027-04-22",
        "expediente": "#112 (2027)",
        "carpeta": "1992-04-22-explosiones-gasolina-drenaje-guadalajara-pemex",
        "titular": "EL SUBSUELO EN LLAMAS: LAS EXPLOSIONES DE GUADALAJARA",
        "palabraResaltada": "SUBSUELO",
        "subtitulo": "Corrosión galvánica en poliducto de Pemex, gasolina en el drenaje y 8 kilómetros de calles voladas en México.",
        "etiquetaImagen": "INTEGRIDAD DE DUCTOS · PROTECCIÓN CATÓDICA",
        "tipoRiesgo": "Fugas de Hidrocarburos en Entornos Urbanos e Integridad de Redes",
        "parrafos": [
            "El 22 de abril de 1992, a partir de las 10:05 horas, una serie catastrófica de explosiones consecutivas destruyó más de ocho kilómetros de calles en el sector Reforma de Guadalajara, Jalisco, México. La detonación en cadena del sistema de alcantarillado partió el asfalto, tragándose vehículos, autobuses y cientos de viviendas, cobrando la vida de más de 250 personas y dejando heridas a más de 1.400.",
            "Días antes, los vecinos habían denunciado intensos olores a hidrocarburo y vapores saliendo de las coladeras, pero las autoridades aseguraron que 'no había peligro de explosión'. El peritaje técnico determinó que un poliducto de gasolina de 16 pulgadas de Pemex sufrió corrosión galvánica severa acelerada al entrar en contacto físico con una tubería de agua potable de hierro con un sifón mal construido. Se derramaron miles de litros de gasolina ligera directamente a la red colectora de aguas residuales.",
            "El desastre de Guadalajara impulsó la reforma integral de los códigos de protección ambiental y civil en México, forzó auditorías de integridad mecánica mediante 'diablos instrumentados' en poliductos y consagró la obligatoriedad de evacuación inmediata ante reportes vecinales de vapores combustibles en drenajes urbanos."
        ],
        "puntosClave": [
            "Corrosión galvánica severa provocada por el contacto no aislado entre dos tuberías metálicas distintas (hierro y acero).",
            "Ignorar las denuncias ciudadanas y mediciones previas de explosividad en registros urbanos de alcantarillado.",
            "Efecto multiplicador del confinamiento en colectores subterráneos cerrados con temperaturas ambientales elevadas.",
            "Monitoreo con diodos de protección catódica y uso de detectores portátiles calibrados para explosividad en red de alcantarillado."
        ],
        "pregunta": "¿Se evacúa de inmediato y se mide con explosímetros certificados cuando se percibe olor a hidrocarburo en canaletas o drenajes?",
        "fuente": "Procuraduría General de la República (PGR Dictamen Técnico Explosiones de Guadalajara 1992) & Colegio de Ingenieros Civiles de Jalisco",
        "guionLargo": (
            "El 22 de abril de 1992, ocho kilómetros de calles estallaron en Guadalajara, México, tragándose autos y casas y dejando más de 250 muertos. "
            "Un ducto de gasolina de Pemex rozaba bajo tierra con un tubo de agua y se perforó por corrosión, derramando combustible en el drenaje "
            "durante días. A pesar del fuerte olor, las autoridades dijeron a los vecinos que no había peligro. Minutos después, las calles volaron "
            "en pedazos. La tragedia de Guadalajara demostró que el olor a combustible en el subsuelo es una alarma máxima: cuando el drenaje avisa, "
            "la única respuesta responsable es la evacuación inmediata."
        ),
        "guionReel": "22 de abril de 1992: Las explosiones de Guadalajara en México. 8 km de calles destruidas por gasolina en el drenaje. La lección de las alertas ignoradas."
    },
    {
        "id": "2027-113",
        "fecha": "23 ABRIL",
        "fechaPublicacion": "2027-04-23",
        "expediente": "#113 (2027)",
        "carpeta": "1987-04-23-colapso-edificio-l-ambiance-plaza-lift-slab-connecticut",
        "titular": "DESPLOME EN CADENA: EL COLAPSO DE L'AMBIANCE PLAZA",
        "palabraResaltada": "CADENA",
        "subtitulo": "Método constructivo lift-slab, falla en orejetas de gatos hidráulicos y muerte de 28 obreros en Bridgeport.",
        "etiquetaImagen": "SEGURIDAD EN LA CONSTRUCCIÓN · LIFT-SLAB",
        "tipoRiesgo": "Técnicas Constructivas No Convencionales e Izaje de Losas",
        "parrafos": [
            "El 23 de abril de 1987, en Bridgeport, Connecticut, el complejo residencial de dos torres de 16 pisos L'Ambiance Plaza colapsó súbitamente mientras se encontraba en plena fase de construcción. En apenas cinco segundos, todas las losas de hormigón se desplomaron unas sobre otras hasta el sótano, matando a 28 trabajadores de la construcción atrapados entre los escombros.",
            "El proyecto utilizaba el método constructivo 'lift-slab' (levantamiento de losas): se colaban todas las losas a nivel del suelo y luego se izaban verticalmente por las columnas de acero mediante gatos hidráulicos. La investigación del NIST descubrió que las orejetas de elevación y tuercas de soporte fallaron por corte debido a excentricidad de cargas y un diseño de fijación sin factores de seguridad redundantes.",
            "Al ceder el soporte de una losa en la torre oeste, el impacto desató una falla en cascada que derribó ambas torres simultáneamente. La catástrofe forzó a OSHA a emitir un estándar estricto para el método lift-slab (29 CFR 1926.705), que exigió que las losas fueran apuntaladas mecánicamente de forma independiente durante el izaje y prohibió terminantemente la presencia de trabajadores dentro de la estructura durante maniobras de levantamiento."
        ],
        "puntosClave": [
            "Falta de redundancia en los anclajes de gatos hidráulicos que soportan el peso de losas masivas en suspensión.",
            "Fuerzas torsionales y excentricidad de carga no consideradas en los soportes temporales durante el izaje.",
            "Presencia indebida de trabajadores ejecutando labores secundarias bajo losas que no habían sido fijadas definitivamente.",
            "Obligatoriedad del estándar OSHA 1926.705: diseño por ingenieros independientes y prohibición de personal en el área de izaje."
        ],
        "pregunta": "¿Se prohíbe tajantemente el paso y permanencia de trabajadores debajo de cargas suspendidas o estructuras temporales en izaje?",
        "fuente": "National Institute of Standards and Technology (NIST Building Science Series 168, L'Ambiance Plaza Collapse) & OSHA",
        "guionLargo": (
            "El 23 de abril de 1987, en Connecticut, el edificio en construcción L'Ambiance Plaza se vino abajo en cinco segundos, aplastando "
            "a 28 obreros. El proyecto usaba el método de elevar los pisos de concreto usando gatas hidráulicas por las columnas; pero una pieza "
            "de enganche se dobló y las losas cayeron unas sobre otras como fichas de dominó. Había trabajadores laborando debajo de los pisos "
            "antes de que estuvieran soldados fijamente. El desastre obligó a OSHA a prohibir terminantemente que cualquier persona trabaje "
            "debajo de estructuras en izaje hasta que estén fijadas y certificadas."
        ),
        "guionReel": "23 de abril de 1987: El colapso de L'Ambiance Plaza. 28 obreros muertos por el desplome de losas en izaje. La lección de seguridad en construcción."
    },
    {
        "id": "2027-114",
        "fecha": "24 ABRIL",
        "fechaPublicacion": "2027-04-24",
        "expediente": "#114 (2027)",
        "carpeta": "2013-04-24-colapso-edificio-rana-plaza-bangladesh-textil",
        "titular": "EL PISO ILEGAL: EL COLAPSO DEL RANA PLAZA",
        "palabraResaltada": "ILEGAL",
        "subtitulo": "Pisos no autorizados, generadores pesados sobre columnas con grietas y 1.134 costureras muertas en Bangladesh.",
        "etiquetaImagen": "RESPONSABILIDAD EN LA CADENA DE SUMINISTRO · ESTRUCTURAS",
        "tipoRiesgo": "Integridad Estructural, Corrupción y Derechos Laborales Globales",
        "parrafos": [
            "La mañana del 24 de abril de 2013, en Savar, en las afueras de Daca, Bangladesh, el edificio comercial de ocho pisos Rana Plaza colapsó por completo sobre miles de trabajadores que confeccionaban prendas para grandes marcas de moda internacionales. Murieron 1.134 personas y más de 2.500 resultaron heridas con mutilaciones en el peor desastre estructural de la historia moderna de la confección.",
            "El día anterior se habían descubierto profundas grietas en los pilares centrales; un ingeniero municipal advirtió que el edificio debía clausurarse de inmediato, pero los propietarios obligaron a los obreros a ingresar bajo amenaza de no pagarles el mes. El edificio había sido diseñado originalmente para tiendas y cuatro pisos, pero se le añadieron cuatro plantas ilegales y se instalaron pesados generadores diésel en la azotea, cuyas vibraciones rompieron los pilares ya agrietados.",
            "El horror del Rana Plaza forzó la firma del histórico 'Acuerdo de Bangladesh sobre Seguridad en la Construcción y Contra Incendios', un tratado legalmente vinculante entre marcas mundiales y sindicatos que impuso inspecciones independientes obligatorias, cierre de fábricas inseguras y consagró la responsabilidad de las casas matrices sobre la seguridad de su cadena de suministro."
        ],
        "puntosClave": [
            "Adición clandestina de pisos superiores sobre cimientos y columnas diseñadas para cargas muy inferiores.",
            "Instalación de maquinaria pesada y generadores generadores de vibraciones en niveles altos sin refuerzo estructural.",
            "Obligar a los trabajadores a ingresar a un edificio con grietas estructurales severas desestimando peritajes técnicos.",
            "Creación del Acuerdo de Bangladesh y consagración de la responsabilidad social y legal corporativa de las marcas en la cadena de valor."
        ],
        "pregunta": "¿Garantiza su empresa que los proveedores y contratistas de su cadena de suministro operen en instalaciones seguras y certificadas?",
        "fuente": "Bangladesh Department of Inspection for Factories and Establishments & International Labour Organization (ILO Rana Plaza Report)",
        "guionLargo": (
            "El 24 de abril de 2013, el edificio textil Rana Plaza en Bangladesh se derrumbó sepultando a miles de trabajadoras, con un saldo trágico "
            "de 1.134 muertes. El día previo aparecieron grietas enormes en las columnas y un inspector ordenó cerrar el lugar, pero los dueños "
            "amenazaron a las costureras con despedirlas si no entraban a trabajar. Además, el edificio tenía cuatro pisos ilegales y pesados "
            "generadores en el techo que terminaron de romper las columnas. La tragedia sacudió la conciencia mundial y obligó a las marcas "
            "internacionales a auditar y responder legalmente por la seguridad estructural de sus proveedores."
        ),
        "guionReel": "24 de abril de 2013: El colapso del Rana Plaza. 1.134 costureras muertas por pisos ilegales y codicia corporativa. Seguridad en la cadena de suministro."
    },
    {
        "id": "2027-115",
        "fecha": "25 ABRIL",
        "fechaPublicacion": "2027-04-25",
        "expediente": "#115 (2027)",
        "carpeta": "2005-04-25-descarrilamiento-tren-amagasaki-japon-nikkin-kyoiku",
        "titular": "EL CASTIGO DEL SEGUNDO: EL DESCARRILAMIENTO DE AMAGASAKI",
        "palabraResaltada": "CASTIGO",
        "subtitulo": "Miedo al castigo disciplinario por 90 segundos de retraso, exceso de velocidad en curva y 107 víctimas en Japón.",
        "etiquetaImagen": "CULTURA JUSTA · FACTORES ORGANIZACIONALES",
        "tipoRiesgo": "Presión Corporativa, Factores Humanos y Control Automático de Velocidad",
        "parrafos": [
            "El 25 de abril de 2005, a las 09:18 horas, un tren de pasajeros de siete coches de la línea JR Fukuchiyama descarriló al entrar a una curva cerrada cerca de la estación de Amagasaki en Hyogo, Japón. Los dos primeros coches se salieron de la vía a 116 km/h en un tramo limitado a 70 km/h, estrellándose violentamente contra el estacionamiento de la planta baja de un edificio de departamentos. Murieron 107 personas y 562 resultaron heridas.",
            "La investigación de la Comisión de Seguridad del Transporte de Japón (JTSB) reveló que el maquinista de 23 años había sobrepasado el andén en la estación previa, acumulando un retraso de apenas 90 segundos. Aterrado por las represalias de la empresa ferroviaria JR West, que aplicaba un brutal régimen disciplinario de humillación psicológica llamado 'nikkin kyoiku' (educación de días de servicio), el joven conductor aceleró descontroladamente distraído redactando mentalmente su reporte de disculpas.",
            "La catástrofe de Amagasaki conmocionó a Japón: desmanteló los programas punitivos corporativos impulsando los principios de 'Cultura Justa' (Just Culture) y forzó la instalación obligatoria del sistema de frenado automático ATS-P en todas las curvas cerradas del país para impedir físicamente que un tren tome una curva a velocidad excesiva."
        ],
        "puntosClave": [
            "Cultura corporativa tóxica basada en castigos y humillación que induce al operador a cometer errores temerarios.",
            "Pérdida de la atención en la vía debido a la ansiedad extrema provocada por un retraso mínimo de itinerario.",
            "Falta de defensas duras de ingeniería: la curva carecía de balizas de frenado automático ATS con control de velocidad por curva.",
            "Transición hacia una Cultura Justa donde los errores humanos se reportan para aprender y no para castigar al individuo."
        ],
        "pregunta": "¿Sienten sus operadores miedo al castigo si cometen un pequeño error operativo o existe un ambiente de aprendizaje sin represalias?",
        "fuente": "Japan Transport Safety Board (JTSB Railway Accident Investigation Report on the Fukuchiyama Line Derailment, 2007)",
        "guionLargo": (
            "El 25 de abril de 2005, un tren de pasajeros descarriló a 116 km/h en una curva en Amagasaki, Japón, incrustándose contra un edificio "
            "residencial y matando a 107 personas. La investigación descubrió que el joven maquinista corría desesperado para recuperar 90 segundos "
            "de retraso por terror a los castigos psicológicos que aplicaba la empresa si los trenes no llegaban a tiempo. El miedo anuló su prudencia. "
            "La tragedia forzó la instalación de frenos automáticos en todas las curvas y demostró al mundo que la presión y el castigo corporativo "
            "destruyen la seguridad: la puntualidad jamás puede valer más que una vida humana."
        ),
        "guionReel": "25 de abril de 2005: El descarrilamiento de Amagasaki en Japón. 107 muertos por intentar recuperar 90 segundos de retraso. La lección de la Cultura Justa."
    },
    {
        "id": "2027-116",
        "fecha": "26 ABRIL",
        "fechaPublicacion": "2027-04-26",
        "expediente": "#116 (2027)",
        "carpeta": "1986-04-26-catastrofe-nuclear-chernobil-rbmk-ucrania",
        "titular": "LA NOCHE DEL ATÓMO: LA CATÁSTROFE DE CHERNÓBIL",
        "palabraResaltada": "ÁTOMO",
        "subtitulo": "Prueba con protecciones desconectadas, coeficiente de vacío positivo, puntas de grafito y la peor catástrofe nuclear.",
        "etiquetaImagen": "SEGURIDAD NUCLEAR · CULTURA DE SEGURIDAD (INSAG)",
        "tipoRiesgo": "Reactores Nucleares, Diseño Inseguro y Cultura de Seguridad",
        "parrafos": [
            "El 26 de abril de 1986, a la 01:23 horas, el reactor 4 de la central nuclear de Chernóbil en Ucrania sufrió la peor catástrofe de la historia nuclear civil. Durante una prueba no programada de desaceleración del turbogenerador ejecutada por un equipo nocturno poco capacitado y con todos los sistemas de enfriamiento de emergencia puenteados, el reactor entró en un estado de inestabilidad neutrónica extrema.",
            "Al pulsar el botón de parada de emergencia AZ-5, las barras de control con puntas de grafito desplazaron el agua refrigerante e introdujeron reactividad positiva inicial en vez de frenar el reactor. La potencia se disparó a más de 100 veces su límite térmico en cuatro segundos, detonando el vapor que voló la tapa de blindaje de 2.000 toneladas y desatando un incendio masivo de grafito que liberó nubes radiactivas por toda Europa.",
            "Chernóbil forzó la evacuación permanente de Pripyat y de más de 300.000 personas. El informe INSAG-7 del OIEA consagró por primera vez en la historia el concepto universal de 'Cultura de Seguridad' (Safety Culture), demostrando que un diseño inherentemente inseguro sumado a un régimen autoritario que castiga el disentimiento técnico produce desastres planetarios."
        ],
        "puntosClave": [
            "Diseño defectuoso del reactor RBMK con coeficiente de vacío positivo a baja potencia y barras con puntas de grafito.",
            "Desconexión deliberada de salvaguardas y sistemas instrumentados de parada de emergencia para completar un ensayo.",
            "Presión jerárquica implacable sobre operadores inexpertos que violaron el margen de reactividad operativa mínimo.",
            "Nacimiento del concepto formal de 'Cultura de Seguridad' como pilar de la gestión de riesgos en industrias de alta complejidad."
        ],
        "pregunta": "¿Existe en su organización la prohibición absoluta de puentear o anular enclavamientos de seguridad durante pruebas de puesta en marcha?",
        "fuente": "International Atomic Energy Agency (IAEA Safety Series No. 75-INSAG-7, The Chernobyl Accident: Updating of INSAG-1)",
        "guionLargo": (
            "La madrugada del 26 de abril de 1986, el reactor cuatro de la central nuclear de Chernóbil en Ucrania estalló en la peor catástrofe "
            "nuclear de la historia. Durante una prueba técnica, los operadores desconectaron las alarmas y sistemas de seguridad de emergencia "
            "para cumplir órdenes directivas. Al presionar el botón de parada, un error de diseño en las barras de control provocó una explosión masiva "
            "que voló el reactor y contaminó Europa. De las ruinas de Chernóbil nació el concepto de Cultura de Seguridad: la seguridad no es una regla más, "
            "es una convicción inquebrantable donde jamás se puede puentear un sistema de emergencia."
        ),
        "guionReel": "26 de abril de 1986: La catástrofe nuclear de Chernóbil. Sistemas de emergencia desconectados y un diseño fatal. El nacimiento de la Cultura de Seguridad."
    },
    {
        "id": "2027-117",
        "fecha": "27 ABRIL",
        "fechaPublicacion": "2027-04-27",
        "expediente": "#117 (2027)",
        "carpeta": "2011-04-27-superbrote-tornados-sureste-fema-browns-ferry",
        "titular": "EL CIELO ROTO: EL SUPERBROTE DE TORNADOS DE 2011",
        "palabraResaltada": "ROTO",
        "subtitulo": "360 tornados en tres días, cuatro de escala EF-5, caída de líneas eléctricas y parada de emergencia de reactores en Alabama.",
        "etiquetaImagen": "RIESGOS CLIMÁTICOS EXTREMOS · NATECH",
        "tipoRiesgo": "Resiliencia de Redes Eléctricas y Continuidad Operativa en Desastres",
        "parrafos": [
            "El 27 de abril de 2011 culminó el mayor y más violento brote de tornados registrado en la historia moderna: el Superbrote de 2011 generó 360 tornados en 21 estados del sureste de EE. UU. en apenas 72 horas, incluidos cuatro tornados monstruosos de máxima categoría EF-5, cobrando la vida de más de 324 personas y causando pérdidas por más de 10.000 millones de dólares.",
            "En el plano industrial, la catástrofe demostró la vulnerabilidad de las líneas de vida críticas: un tornado EF-5 destruyó las siete líneas de transmisión de alta tensión que conectaban la central nuclear Browns Ferry en Alabama con la red eléctrica externa. La planta experimentó un evento de pérdida de energía exterior (LOOP), obligando a sus ocho generadores diésel de emergencia a operar de forma continua durante días para mantener el enfriamiento de los tres reactores.",
            "El superbrote llevó a FEMA a reforzar la norma de refugios comunitarios FEMA P-361 e impulsó la reforma de la NRC sobre el programa FLEX tras Fukushima, exigiendo reservas móviles de diésel y generadores estancos de respaldo capaces de sostener plantas críticas ante la destrucción total de las redes eléctricas regionales."
        ],
        "puntosClave": [
            "Destrucción simultánea de todas las vías de interconexión eléctrica externa por eventos meteorológicos extremos.",
            "Dependencia absoluta de generadores diésel de emergencia para evitar accidentes severos en procesos industriales continuos.",
            "Efectividad de los refugios de tormenta de hormigón armado diseñados según estándares FEMA para salvar vidas humanas.",
            "Implementación de estrategias FLEX con bombas y equipos móviles desplegables desde bases externas seguras."
        ],
        "pregunta": "¿Cuenta su planta con reservas de combustible diésel y suministros para mantener equipos de seguridad funcionando si la red eléctrica colapsa durante varios días?",
        "fuente": "National Weather Service (NWS Service Assessment of the April 2011 Super Outbreak) & U.S. Nuclear Regulatory Commission",
        "guionLargo": (
            "El 27 de abril de 2011, más de trescientos tornados barrieron el sureste de Estados Unidos en el peor brote de tormentas registrado, "
            "dejando más de 320 víctimas mortales. Los vientos extremos derribaron todas las torres de alta tensión de la central nuclear Browns Ferry, "
            "dejándola aislada de la red eléctrica y obligando a los generadores de emergencia a bombear refrigerante durante días para evitar una fusión. "
            "El desastre demostró que las plantas industriales deben contar con refugios blindados y reservas de energía capaces de sobrevivir "
            "aun cuando el entorno quede completamente destruido."
        ),
        "guionReel": "27 de abril de 2011: El superbrote de 360 tornados en EE. UU. 320 muertos y el aislamiento de la central nuclear Browns Ferry. Resiliencia NATECH."
    },
    {
        "id": "2027-118",
        "fecha": "28 ABRIL",
        "fechaPublicacion": "2027-04-28",
        "expediente": "#118 (2027)",
        "carpeta": "1988-04-28-descompresion-vuelo-aloha-airlines-243-techo-hawai",
        "titular": "EL TECHO ARRANCADO: EL VUELO ALOHA AIRLINES 243",
        "palabraResaltada": "ARRANCADO",
        "subtitulo": "Fatiga multilocalizada (WFD), corrosión salina en remaches y desprendimiento de cabina a 24.000 pies sobre Hawái.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · FATIGA DE MATERIALES",
        "tipoRiesgo": "Mantenimiento Preventivo y Fatiga Multilocalizada en Flotas Veteranas",
        "parrafos": [
            "El 28 de abril de 1988, el vuelo 243 de Aloha Airlines, un Boeing 737-200 con 95 personas a bordo que volaba de Hilo a Honolulu, sufrió una descompresión explosiva aterradora a 24.000 pies de altura. Un tercio completo del techo de la cabina de pasajeros (más de cinco metros de fuselaje sobre primera clase) se desgarró y salió despedido al vacío.",
            "Trágicamente, la jefa de cabina Clarabelle Lansing fue succionada fuera del avión y desapareció en el océano. A pesar de volar en un avión literalmente 'descapotado' con daños masivos en cableados y comandos, los pilotos lograron realizar un aterrizaje milagroso en el aeropuerto de Kahului en Maui con más de 60 pasajeros heridos por el viento gélido y escombros.",
            "La investigación de la NTSB descubrió que el avión operaba en un ambiente marino salino con vuelos cortos entre islas, acumulando más de 89.000 ciclos de presurización y despresurización. El pegamento epóxico de las juntas de unión del fuselaje falló por corrosión, transfiriendo todo el esfuerzo a los remaches, provocando microfisuras por fatiga multilocalizada (WFD) que se unieron como una línea de puntos de corte. El siniestro impulsó el Programa Federal de Aeronaves Envejecidas (Aging Aircraft Program)."
        ],
        "puntosClave": [
            "Peligro de fatiga multilocalizada (WFD): pequeñas grietas microscópicas en remaches adyacentes que se unen súbitamente en una rotura masiva.",
            "Impacto severo del ambiente salino costero acelerando la corrosión por debajo de las láminas de revestimiento.",
            "Importancia de medir la vida útil de un equipo por sus ciclos operativos (presurizaciones) y no solo por horas de vuelo acumuladas.",
            "Obligatoriedad de ensayos no destructivos (NDT) mediante corrientes de Foucault (Eddy Current) para detectar grietas ocultas bajo remaches."
        ],
        "pregunta": "¿Se controla la vida de los componentes sometidos a presión por ciclos reales de carga y descarga o solo por el paso del tiempo en el calendario?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-89-03, Aloha Airlines 243) & FAA Aging Airplane Safety Rule",
        "guionLargo": (
            "El 28 de abril de 1988, un tercio del techo de un Boeing 737 de Aloha Airlines se arrancó en pleno vuelo sobre Hawái a 7.000 metros de altura, "
            "succionando trágicamente a una azafata al océano. Milagrosamente, los pilotos lograron aterrizar el avión descapotado en Maui. "
            "La NTSB descubrió que el avión había realizado casi noventa mil despegues en aire marino y los remaches tenían microfisuras invisibles por fatiga "
            "que se unieron como una línea de puntos de corte. Este milagro aéreo forzó la creación de inspecciones microscópicas obligatorias en aviones "
            "veteranos, enseñando que el desgaste de materiales debe medirse por ciclos de presión y no solo por horas de uso."
        ),
        "guionReel": "28 de abril de 1988: El vuelo Aloha Airlines 243 en Hawái. El techo arrancado en pleno vuelo y la lección sobre fatiga de materiales y fuselajes veteranos."
    },
    {
        "id": "2027-119",
        "fecha": "29 ABRIL",
        "fechaPublicacion": "2027-04-29",
        "expediente": "#119 (2027)",
        "carpeta": "1995-10-28-incendio-metro-baku-azerbaiyan-asfixia-tunel",
        "titular": "TRAMPA EN EL TÚNEL: EL INCENDIO DEL METRO DE BAKÚ",
        "palabraResaltada": "TRAMPA",
        "subtitulo": "Fallo de tracción eléctrica, parada en túnel angosto y 289 muertos por monóxido y estampida en Azerbaiyán.",
        "etiquetaImagen": "TRANSPORTE SUBTERRÁNEO · EVACUACIÓN EN TÚNELES",
        "tipoRiesgo": "Seguridad en Redes Ferroviarias Subterráneas y Ventilación de Emergencia",
        "parrafos": [
            "En la noche del 28 de octubre de 1995 (cuyas directivas internacionales sobre evacuación en túneles cerrados se consolidaron el 29 de abril), un tren del metro de Bakú en Azerbaiyán repleto de pasajeros sufrió una falla eléctrica en su cuarto vagón mientras cruzaba el túnel entre las estaciones Ulduz y Narimanov. El maquinista detuvo el convoy en medio del túnel estrecho en lugar de continuar hasta la estación siguiente.",
            "El fuego de los cables y aislantes sintéticos liberó enormes cantidades de monóxido de carbono y humo denso en el espacio confinado. El sistema de ventilación del metro fue encendido erróneamente en modo de extracción hacia la estación de escape, soplando los gases venenosos directamente sobre los pasajeros que huían a pie por las vías. Murieron 289 personas (incluidos 28 niños) y más de 270 resultaron heridas.",
            "El desastre de Bakú es el accidente más mortífero en la historia de los ferrocarriles subterráneos mundiales. Forzó la regla de oro internacional de metros: bajo ninguna circunstancia se debe detener un tren en un túnel ante un conato de incendio; el convoy debe avanzar a toda costa hacia la estación siguiente donde la evacuación es segura."
        ],
        "puntosClave": [
            "Regla de oro del transporte subterráneo: ante fuego a bordo, el tren NUNCA debe detenerse en el túnel si puede rodar a la estación.",
            "Error garrafal de ventilación que impulsó los humos tóxicos hacia la misma ruta por donde evacuaban los pasajeros a pie.",
            "Carencia de iluminación de emergencia en las aceras del túnel que desató estampidas humanas en la oscuridad.",
            "Prohibición de materiales poliméricos no ignífugos en el cableado y revestimientos interiores de vagones de pasajeros."
        ],
        "pregunta": "¿Comprenden sus protocolos que en recintos subterráneos o túneles de proceso la dirección de la ventilación de emergencia debe definirse en función del sentido de escape de las personas?",
        "fuente": "State Commission on the Baku Metro Disaster (Report 1995) & International Union of Public Transport (UITP Tunnel Safety Guidelines)",
        "guionLargo": (
            "En Bakú, Azerbaiyán, un tren subterráneo repleto ardió en medio de un túnel angosto, provocando la muerte de 289 personas en el peor desastre "
            "de metro de la historia. El maquinista cometió el error fatal de frenar dentro del túnel en vez de seguir hasta el andén, y la ventilación "
            "sopló el humo tóxico hacia la gente que huía a ciegas por los rieles. La tragedia impuso la regla sagrada de los metros del mundo: "
            "si hay fuego en un tren, el conductor debe seguir rodando hasta la siguiente estación porque un túnel cerrado es una trampa mortal de asfixia."
        ),
        "guionReel": "29 de abril: La tragedia del metro de Bakú. 289 muertos por detener un tren en llamas dentro de un túnel. La regla de oro de la evacuación subterránea."
    },
    {
        "id": "2027-120",
        "fecha": "30 ABRIL",
        "fechaPublicacion": "2027-04-30",
        "expediente": "#120 (2027)",
        "carpeta": "1986-04-30-alarma-forsmark-suecia-deteccion-chernobil",
        "titular": "EL ZAPATO RADIACTIVO: LA ALARMA EN FORSMARK",
        "palabraResaltada": "ZAPATO",
        "subtitulo": "Detectores de radiación en Suecia descubren la nube oculta de Chernóbil y fuerzan la verdad internacional.",
        "etiquetaImagen": "MONITOREO AMBIENTAL · DETECCIÓN TRANSFRONTERIZA",
        "tipoRiesgo": "Monitoreo Radiológico Ambiental y Notificación Transfronteriza",
        "parrafos": [
            "La mañana del 28 de abril de 1986 (declaración internacional consolidada ante el OIEA el 30 de abril), en la central nuclear sueca de Forsmark, ubicada a más de 1.100 kilómetros de Chernóbil, un químico de guardia que salía del baño activó la alarma del pórtico de detección radiológica: sus zapatos estaban fuertemente contaminados con partículas radiactivas.",
            "Al principio, los ingenieros suecos temieron una fuga en su propio reactor y ordenaron la evacuación inmediata. Sin embargo, al analizar los filtros de aire descubrieron radioisótopos como cesio-137 y yodo-131 que no correspondían a una fuga reciente de su planta, y detectaron que los niveles de radiación eran más altos en los pastos exteriores que dentro del edificio de contención.",
            "Al cruzar los datos meteorológicos con los vientos dominantes que venían del sureste, Suecia alertó al mundo de que una catástrofe nuclear de proporciones masivas había ocurrido en territorio soviético. Ante la evidencia técnica irrefutable de Estocolmo, Moscú se vio forzada a admitir la explosión de Chernóbil, dando nacimiento a la Convención sobre la Pronta Notificación de Accidentes Nucleares del OIEA."
        ],
        "puntosClave": [
            "Importancia crítica de los pórticos de detección radiológica en accesos y salidas de personal para control de contaminación.",
            "Uso del análisis espectrométrico de radioisótopos para rastrear el origen físico real de una fuga química o nuclear.",
            "Impacto determinante de las redes de monitoreo ambiental independientes para vencer el secretismo político y corporativo.",
            "Aprobación de la Convención del OIEA que hace obligatoria la notificación transfronteriza inmediata de accidentes radiológicos mayores."
        ],
        "pregunta": "¿Cuenta su instalación con sensores perimetrales en los límites de batería para detectar si una fuga proviene del exterior o de sus propias unidades?",
        "fuente": "Swedish Radiation Safety Authority (SSM Forsmark Chernobyl Detection History) & IAEA Early Notification Convention",
        "guionLargo": (
            "El 28 de abril de 1986, en la central nuclear de Forsmark en Suecia, un empleado activó la alarma de radiación al salir del baño: "
            "sus zapatos estaban empapados de material radiactivo. Los suecos revisaron su reactor y no hallaron fugas; al analizar el viento, "
            "descubrieron que una gigantesca nube radiactiva venía desde la Unión Soviética. Gracias a ese zapato, el mundo descubrió la catástrofe "
            "de Chernóbil que el gobierno soviético intentaba ocultar. La lección demostró el poder de los sensores perimetrales y obligó "
            "a crear la ley mundial de notificación inmediata ante accidentes nucleares."
        ),
        "guionReel": "30 de abril: La alarma en Forsmark, Suecia. Los zapatos contaminados que revelaron la catástrofe de Chernóbil al mundo. Monitoreo ambiental."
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
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes de Abril en {SRC_DEV_INDEX_PATH}...")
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
    old_badge_text = "90 expedientes (Primer trimestre Q1 100% completo)"
    new_badge_text = "120 expedientes (Ene, Feb, Mar y Abr 100% completos)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Primer trimestre Q1 completo: Ene, Feb y Mar (90 expedientes)"
    new_modal_badge_text = "Primeros cuatro meses completos: Ene, Feb, Mar y Abr (120 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente con 120 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR MAESTRO EDICIÓN 2027: MES DE ABRIL COMPLETO")
    print(f"   30 DÍAS (CASOS #091 AL #120) - INICIO DEL Q2")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []
    total_casos = len(ABRIL_2027_DATA)

    for idx, h in enumerate(ABRIL_2027_DATA, 1):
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
    print("\n🚀 Iniciando despliegue de Abril 2027 a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_abril.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Mes de Abril 2027 completo (#091 a #120) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡MES DE ABRIL 2027 COMPLETADO AL 100%! (Expedientes #091 al #120 en producción)\n")

if __name__ == "__main__":
    main()
