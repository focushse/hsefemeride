# -*- coding: utf-8 -*-
"""
Generador Maestro Edición 2027 - MES DE FEBRERO COMPLETO (Casos #032 al #059)
28 días consecutivos con curaduría técnica, portadas Pillow, síntesis Kokoro y compilación única.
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

FEBRERO_2027_DATA = [
    {
        "id": "2027-032",
        "fecha": "01 FEBRERO",
        "fechaPublicacion": "2027-02-01",
        "expediente": "#032 (2027)",
        "carpeta": "2003-02-01-desintegracion-transbordador-columbia-nasa",
        "titular": "REENTRADA ROTA: LA TRAGEDIA DEL TRANSBORDADOR COLUMBIA",
        "palabraResaltada": "REENTRADA",
        "subtitulo": "Impacto de espuma aislante en el despegue, perforación de ala y desintegración aerodinámica.",
        "etiquetaImagen": "SEGURIDAD DE SISTEMAS · INTEGRIDAD TÉRMICA",
        "tipoRiesgo": "Gestión de Riesgos Aeroespaciales y Cultura Organizacional",
        "parrafos": [
            "El 1 de febrero de 2003, durante la reentrada atmosférica al término de la misión STS-107, el transbordador espacial Columbia se desintegró sobre Texas, costando la vida a sus siete tripulantes. Durante el lanzamiento 16 días antes, un fragmento de espuma aislante del tanque externo se desprendió e impactó contra el borde de ataque del ala izquierda a más de 800 km/h, perforando el panel de carbono-carbono reforzado (RCC).",
            "Al descender a Mach 18, los gases de plasma a más de 1.500 grados Celsius penetraron por la fisura del ala, fundiendo la estructura interna de aluminio y provocando la pérdida catastrófica de control aerodinámico. La Junta de Investigación (CAIB) descubrió que la dirección de la NASA minimizó el impacto durante el vuelo como un problema de mantenimiento rutinario y rechazó solicitudes de fotos satelitales.",
            "El accidente transformó la cultura de seguridad técnica: demostró que ignorar anomalías físicas repetidas ('normalización de la desviación') destruye sistemas y forzó la inspección orbital obligatoria de blindajes térmicos antes de cualquier reentrada."
        ],
        "puntosClave": [
            "Normalización del desprendimiento de espuma como riesgo operativo tolerado.",
            "Vulnerabilidad de compuestos de carbono ante impactos mecánicos a alta velocidad.",
            "Bloqueo en la toma de decisiones por jerarquía organizacional y sesgos de confirmación.",
            "Obligatoriedad de inspección autónoma y capacidad de reparación in situ de escudos térmicos."
        ],
        "pregunta": "¿Se investiga en su empresa cada desvío físico recurrente o se asume como normal porque no ha causado un accidente previo?",
        "fuente": "Columbia Accident Investigation Board (CAIB Report, 2003)",
        "guionLargo": (
            "El primero de febrero de 2003, el transbordador Columbia se desintegró al reingresar a la Tierra, muriendo sus siete tripulantes. "
            "Durante el despegue, un bloque de espuma aislante perforó el panel de carbono del ala izquierda. Al reingresar a velocidad hipersónica, "
            "el plasma caliente penetró la estructura y pulverizó la nave. La investigación reveló que la gerencia conocía estos desprendimientos "
            "desde hacía años, pero los consideró tolerables. Esta tragedia nos recuerda que nunca debemos normalizar una desviación técnica: "
            "ignorar advertencias de diseño conduce inexorablemente al desastre."
        ),
        "guionReel": "1 de febrero de 2003: La pérdida del transbordador Columbia. Una fisura en el ala y advertencias desoídas. La gran lección de la CAIB."
    },
    {
        "id": "2027-033",
        "fecha": "02 FEBRERO",
        "fechaPublicacion": "2027-02-02",
        "expediente": "#033 (2027)",
        "carpeta": "1974-02-02-incendio-edificio-joelma-sao-paulo",
        "titular": "TRAMPA VERTICAL: EL INCENDIO DEL EDIFICIO JOELMA",
        "palabraResaltada": "TRAMPA",
        "subtitulo": "Sobrecarga en aire acondicionado, fachadas continuas sin cortafuegos y ausencia de escaleras protegidas en Brasil.",
        "etiquetaImagen": "PROTECCIÓN CONTRA INCENDIOS · RASCACIELOS",
        "tipoRiesgo": "Seguridad Edilicia y Evacuación Masiva",
        "parrafos": [
            "El 2 de febrero de 1974, en São Paulo, Brasil, un cortocircuito en un equipo de aire acondicionado del piso 12 del Edificio Joelma inició un voraz incendio que consumió 14 plantas en menos de 20 minutos. Con 187 víctimas fatales y más de 300 heridos, es una de las mayores tragedias en rascacielos de América Latina.",
            "El fuego se propagó velozmente por cortinas sintéticas, alfombras inflamables y paneles divisorios de madera prensada. La fachada vidriada continua carecía de antepechos o franjas de separación resistentes al fuego, y la única escalera central no estaba presurizada ni aislada, convirtiéndose en una chimenea de humo tóxico que bloqueó la evacuación hacia abajo.",
            "La catástrofe de Joelma impulsó la modernización integral de los códigos de edificación y protección contra incendios en toda Sudamérica, estableciendo escaleras de escape exteriores protegidas, detectores automáticos, rociadores fijos y la regulación estricta del índice de propagación de llama en materiales de terminación."
        ],
        "puntosClave": [
            "Propagación vertical incontrolable a través de fachadas vidriadas sin antepechos cortafuego.",
            "Escaleras de evacuación abiertas que se transforman en chimeneas de humo y gases letales.",
            "Carga de fuego extrema por amoblamiento y alfombras plásticas no certificadas.",
            "Diseño obligatorio de escaleras de emergencia presurizadas con puertas cortafuego de cierre automático."
        ],
        "pregunta": "¿Garantizan las escaleras de evacuación de sus edificios que el humo no pueda penetrar y asfixiar las rutas de escape?",
        "fuente": "Corpo de Bombeiros de São Paulo & NFPA Case Studies on High-Rise Fires",
        "guionLargo": (
            "El 2 de febrero de 1974, en São Paulo, el Edificio Joelma se convirtió en un infierno vertical que cobró 187 vidas. "
            "Un cortocircuito en un aire acondicionado inició las llamas, que devoraron 14 pisos en minutos debido al mobiliario inflamable "
            "y a la falta de barreras cortafuego en la fachada. La única escalera central no tenía puertas de aislamiento y se llenó de humo mortal, "
            "impidiendo el escape de cientos de trabajadores. La tragedia cambió para siempre los códigos de rascacielos: toda edificación en altura "
            "debe contar con escaleras presurizadas y materiales ignífugos certificados."
        ),
        "guionReel": "2 de febrero de 1974: El incendio del Edificio Joelma. 187 vidas perdidas en una trampa vertical sin salidas de humo. Lecciones de protección edilicia."
    },
    {
        "id": "2027-034",
        "fecha": "03 FEBRERO",
        "fechaPublicacion": "2027-02-03",
        "expediente": "#034 (2027)",
        "carpeta": "1998-02-03-desastre-teleferico-cavalese-cermis-italia",
        "titular": "VUELO RASANTE: EL CORTE DEL TELEFÉRICO DE CAVALESE",
        "palabraResaltada": "RASANTE",
        "subtitulo": "Violación de altitud mínima militar, corte del cable de tracción y caída de 20 ocupantes al vacío en los Alpes.",
        "etiquetaImagen": "DISCIPLINA OPERACIONAL · SEGURIDAD EN ALTURA",
        "tipoRiesgo": "Factores Humanos e Incumplimiento de Procedimientos Críticos",
        "parrafos": [
            "El 3 de febrero de 1998, cerca de la estación de esquí de Cermis en Cavalese, Italia, un avión de guerra electrónica Grumman EA-6B Prowler de los Marines de EE. UU. volaba a baja altura y cortó con su ala y cola el cable de acero del teleférico. La cabina con 20 personas cayó desde 80 metros de altura sobre la nieve, muriendo todos sus ocupantes.",
            "La aeronave volaba a casi 870 km/h y a una altitud de apenas 110 metros, violando flagrantemente la orden operativa militar que prohibía volar a menos de 300 metros del suelo en esa zona civil poblada. Los mapas de la tripulación no tenían marcada la línea del teleférico y el piloto maniobraba por diversión para grabar imágenes de video.",
            "El desastre desató una crisis internacional y forzó la revisión de la disciplina operacional y los sistemas de advertencia de proximidad al terreno (GPWS/TAWS), demostrando que la arrogancia operativa y la violación voluntaria de los límites de diseño o vuelo representan el fallo más letal en cualquier industria."
        ],
        "puntosClave": [
            "Violación deliberada de normas de altitud y límites operativos por complacencia.",
            "Falta de cartografía técnica actualizada sobre obstáculos elevados en rutas de maniobra.",
            "Importancia de la supervisión y control del cumplimiento de reglas cardinales de seguridad.",
            "Cultura de 'tolerancia cero' frente a maniobras no autorizadas y conductas temerarias."
        ],
        "pregunta": "¿Qué consecuencias reales existen en su operación para quien viole conscientemente una regla cardinal de seguridad?",
        "fuente": "U.S. Marine Corps Command Investigation & Ministerio de Defensa de Italia",
        "guionLargo": (
            "El 3 de febrero de 1998, en los Alpes italianos, un avión militar volando a ras de suelo cortó el cable del teleférico de Cavalese. "
            "La cabina cayó al vacío desde 80 metros, matando instantáneamente a 20 personas. El piloto volaba a 110 metros de altura cuando las normas "
            "le prohibían descender de los 300 metros, realizando maniobras acrobáticas ilegales. Este siniestro evidenció que cuando los operadores "
            "se sienten por encima de las normas y violan los límites de diseño, las consecuencias son devastadoras. La disciplina procedimental debe ser inquebrantable."
        ),
        "guionReel": "3 de febrero de 1998: La tragedia del teleférico de Cavalese. Una violación flagrante de límites de vuelo que costó 20 vidas. Disciplina operacional."
    },
    {
        "id": "2027-035",
        "fecha": "04 FEBRERO",
        "fechaPublicacion": "2027-02-04",
        "expediente": "#035 (2027)",
        "carpeta": "1976-02-04-terremoto-guatemala-falla-motagua-colapso-adobe",
        "titular": "FRACTURA DEL MOTAGUA: EL TERREMOTO DE GUATEMALA",
        "palabraResaltada": "FRACTURA",
        "subtitulo": "Ruptura de 230 km de falla, colapso de viviendas de adobe no confinadas y 23.000 víctimas fatales.",
        "etiquetaImagen": "RIESGO SÍSMICO · INGENIERÍA ESTRUCTURAL",
        "tipoRiesgo": "Gestión de Desastres Naturales y Vulnerabilidad de Materiales",
        "parrafos": [
            "El 4 de febrero de 1976, a las 03:01 de la madrugada, un terremoto de magnitud 7.5 en la falla del río Motagua sacudió Guatemala. En apenas 39 segundos, más de 23.000 personas murieron y 76.000 resultaron heridas, destruyendo cerca de 250.000 viviendas e infraestructuras críticas.",
            "La causa técnica de la colosal mortandad fue la extrema vulnerabilidad del adobe tradicional sin refuerzo estructural ni confinamiento, sumado al excesivo peso de los techos de teja de barro que colapsaron aplastando a las familias mientras dormían. En contraste, las edificaciones con columnas de amarre y marcos de madera resistieron con daños menores.",
            "La catástrofe impulsó la creación de las primeras normativas nacionales de construcción sismorresistente en Centroamérica, programas masivos de reforzamiento con mampostería confinada y la sustitución de cubiertas pesadas por láminas livianas con anclaje perimetral."
        ],
        "puntosClave": [
            "Incapacidad del adobe no reforzado para disipar energía y resistir esfuerzos cortantes sísmicos.",
            "Peligro mortal del sobrepeso en techos sin diafragmas rígidos ni vigas de corona.",
            "Importancia de la mampostería confinada con columnas y vigas de amarre de concreto armado.",
            "Implementación de códigos de edificación accesibles y capacitación a la mano de obra local."
        ],
        "pregunta": "¿Están las estructuras y campamentos de sus proyectos calculados para resistir sismos severos con materiales livianos en cubiertas?",
        "fuente": "USGS Special Report on Guatemala 1976 Earthquake & AGIES Normas de Seguridad Estructural",
        "guionLargo": (
            "El 4 de febrero de 1976, un sismo de magnitud 7.5 devastó Guatemala, cobrando la vida de más de 23.000 personas. "
            "El colapso masivo de edificaciones de adobe con techos de teja pesada fue la principal causa de muerte, al no soportar los esfuerzos "
            "cortantes del terreno. Aquellas estructuras reforzadas con vigas y columnas de concreto salvaron vidas. La lección de Guatemala "
            "demostró que no son los terremotos los que matan, sino las construcciones vulnerables, obligando al uso de mampostería confinada y techos livianos asegurados."
        ),
        "guionReel": "4 de febrero de 1976: Terremoto de Guatemala. 23.000 víctimas por construcciones sin refuerzo. La importancia vital de la ingeniería sismorresistente."
    },
    {
        "id": "2027-036",
        "fecha": "05 FEBRERO",
        "fechaPublicacion": "2027-02-05",
        "expediente": "#036 (2027)",
        "carpeta": "1994-02-05-fuego-mina-carbón-south-mountain-pennsylvania",
        "titular": "ASFIXIA EN EL SOCAVÓN: EL FUEGO EN LA MINA SOUTH MOUNTAIN",
        "palabraResaltada": "ASFIXIA",
        "subtitulo": "Incendio de faja transportadora, inversión de flujo de ventilación e intoxicación por monóxido de carbono.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · INCENDIO DE BANDAS",
        "tipoRiesgo": "Ventilación de Minas y Seguridad en Fajas Transportadoras",
        "parrafos": [
            "El 5 de febrero de 1994, en una mina de carbón subterránea en Pensilvania, la fricción prolongada entre una banda transportadora atascada y un tambor motriz desalineado generó suficiente calor para encender el caucho de la correa. El fuego se propagó rápidamente por la galería de transporte.",
            "El humo denso y el monóxido de carbono ingresaron al circuito principal de ventilación, arrastrando los gases letales hacia los frentes de trabajo donde se encontraban los mineros. La falta de sensores térmicos automáticos en los tambores y la demora en la activación de los rociadores dificultaron el escape.",
            "La MSHA reforzó a partir de este siniestro los requerimientos de cintas transportadoras ignífugas certificadas, sensores de patinaje y desalineación con parada automática, e impuso sistemas de ventilación con vías de escape presurizadas con aire fresco independientes del túnel de transporte."
        ],
        "puntosClave": [
            "Fricción de tambor con banda atascada como fuente primaria de calor en minería subterránea.",
            "Contaminación del flujo de aire respirable por compartir galerías de transporte y ventilación.",
            "Uso obligatorio de bandas de caucho ignífugo autoextinguible (certificación MSHA/ISO).",
            "Mantenimiento preventivo en rodamientos, polines y alineación de cintas mecánicas."
        ],
        "pregunta": "¿Cuentan sus sistemas de transporte por banda con detectores de deslizamiento y corte automático antes de que se alcance la temperatura de ignición?",
        "fuente": "Mine Safety and Health Administration (MSHA Fatality Investigation Report)",
        "guionLargo": (
            "El 5 de febrero de 1994, en una mina de carbón de Pensilvania, una cinta transportadora trabada continuó rozando contra el rodillo motriz, "
            "iniciando un incendio por fricción que llenó de monóxido de carbono las galerías subterráneas. El humo invadió la vía de ventilación principal, "
            "asfixiando a los trabajadores en su ruta de escape. A raíz de este accidente, la industria minera mundial prohibió las bandas convencionales, "
            "exigiendo materiales autoextinguibles, sensores de patinaje con corte automático y rutas de escape presurizadas con aire limpio."
        ),
        "guionReel": "5 de febrero de 1994: Fuego en la mina por una cinta trabada. Monóxido en los conductos de ventilación. Conoce las lecciones de seguridad subterránea."
    },
    {
        "id": "2027-037",
        "fecha": "06 FEBRERO",
        "fechaPublicacion": "2027-02-06",
        "expediente": "#037 (2027)",
        "carpeta": "1958-02-06-desastre-aereo-munich-aguanieve-manchester-united",
        "titular": "FRENADO EN EL AGUANIEVE: EL DESASTRE AÉREO DE MÚNICH",
        "palabraResaltada": "AGUANIEVE",
        "subtitulo": "Arrastre por aguanieve en pista, desaceleración fatal en despegue y la pérdida de los 'Busby Babes'.",
        "etiquetaImagen": "SEGURIDAD DE PISTA · RESISTENCIA HIDRODINÁMICA",
        "tipoRiesgo": "Aerodinámica y Mantenimiento Invernal de Aeródromos",
        "parrafos": [
            "El 6 de febrero de 1958, el vuelo 609 de British European Airways, un Airspeed AS.57 Ambassador que transportaba al equipo del Manchester United, se estrelló en su tercer intento de despegue en el Aeropuerto de Múnich-Riem bajo una intensa tormenta de nieve. Murieron 23 de las 44 personas a bordo.",
            "En la cabecera de la pista se había acumulado una capa espesa de aguanieve (slush) que no fue limpiada. Al alcanzar la velocidad de decisión (V1), el tren de aterrizaje entró en la zona contaminada; la tremenda resistencia hidrodinámica del aguanieve frenó bruscamente el avión de 217 a 194 km/h, impidiendo la rotación para elevarse y haciéndolo chocar contra una valla y una casa al final de la pista.",
            "Inicialmente se culpó erróneamente al piloto, pero la investigación demostró el efecto crítico de frenado por slush drag. Esto generó límites internacionales estrictos sobre espesor máximo de aguanieve permitido en pista (máximo 1.3 cm) y protocolos obligatorios de suspensión de despegues."
        ],
        "puntosClave": [
            "Efecto de frenado hidrodinámico severo del aguanieve sobre el tren de aterrizaje en alta velocidad.",
            "Incapacidad de superar la velocidad de rotación tras superar el punto de no retorno (V1).",
            "Falta de medición técnica del espesor y densidad de los contaminantes en pista.",
            "Establecimiento de límites operacionales vinculantes para pistas cubiertas de nieve y aguanieve."
        ],
        "pregunta": "¿Tiene su empresa tablas de límites operacionales claros para suspender maniobras vehiculares o de izaje cuando la acumulación de nieve o agua supera umbrales seguros?",
        "fuente": "German Federal Bureau of Aviation Accidents & British CAA Accident Report (Munich 1958)",
        "guionLargo": (
            "El 6 de febrero de 1958, el avión que transportaba al legendario Manchester United se estrelló al intentar despegar en Múnich. "
            "La pista tenía una capa de aguanieve acumulada que frenó violentamente el tren de aterrizaje justo antes de despegar, impidiendo "
            "que la aeronave alcanzara la sustentación necesaria. La investigación demostró el peligro mortal de la resistencia por aguanieve, "
            "fijando normas estrictas que hoy prohíben taxativamente los despegues si el manto contaminante supera un centímetro de espesor. "
            "El mantenimiento del terreno operativo salva vidas."
        ),
        "guionReel": "6 de febrero de 1958: El desastre aéreo de Múnich. La resistencia oculta del aguanieve que frenó el despegue de una leyenda. Seguridad en pistas."
    },
    {
        "id": "2027-038",
        "fecha": "07 FEBRERO",
        "fechaPublicacion": "2027-02-07",
        "expediente": "#038 (2027)",
        "carpeta": "2010-02-07-explosion-gas-kleen-energy-connecticut-csb",
        "titular": "SOPLADO DE FUEGO: LA EXPLOSIÓN DE KLEEN ENERGY",
        "palabraResaltada": "SOPLADO",
        "subtitulo": "Uso de gas natural inflamable para limpieza de tuberías, ignición por chispas y destrucción de central termoeléctrica.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · NFPA 56",
        "tipoRiesgo": "Operaciones Peligrosas de Puesta en Marcha (Commissioning)",
        "parrafos": [
            "El 7 de febrero de 2010, en Middletown, Connecticut, una tremenda explosión destruyó la planta de energía de ciclo combinado Kleen Energy Systems, que se encontraba en fase final de construcción. El estallido causó la muerte de 6 trabajadores y dejó heridas a decenas más.",
            "Para limpiar virutas y residuos metálicos de las nuevas tuberías antes de encender las turbinas, los contratistas realizaron maniobras de 'soplado con gas' (gas blowing), inyectando más de 11.000 metros cúbicos de gas natural a 650 psi hacia la atmósfera. El gas se acumuló en un patio semicerrado entre los edificios y detonó al contactar con una fuente eléctrica o una caldera auxiliar.",
            "La Junta de Seguridad Química (CSB) condenó enérgicamente el uso de gas combustible como medio de limpieza, lo que forzó la redacción de la norma NFPA 56, que prohíbe terminantemente el gas natural para soplado de cañerías y exige aire comprimido o nitrógeno inerte."
        ],
        "puntosClave": [
            "Uso inaceptable de gases combustibles como agente de limpieza o purga de cañerías.",
            "Liberación a cielo abierto de grandes volúmenes de gas en patios con ventilación restringida.",
            "Presencia de fuentes eléctricas y personal realizando trabajos en caliente en zonas de venteo.",
            "Creación de la norma NFPA 56 para el comisionamiento seguro de líneas de gas con gases inertes."
        ],
        "pregunta": "¿Utiliza su planta únicamente fluidos inertes (nitrógeno o aire seco) para realizar soplados, barridos o pruebas de presión en tuberías de hidrocarburos?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB Kleen Energy Urgent Recommendations)",
        "guionLargo": (
            "El 7 de febrero de 2010, en Connecticut, una devastadora explosión arrasó la central de energía Kleen Energy, matando a 6 personas. "
            "Durante la puesta en marcha, los operarios utilizaron gas natural a alta presión para limpiar el polvo dentro de las tuberías. "
            "El gas liberado quedó atrapado entre los edificios y encontró una chispa, pulverizando la estructura. La investigación de la CSB "
            "prohibió de manera absoluta el uso de gases inflamables para limpiar cañerías, creando la norma NFPA 56 que exige aire o nitrógeno. "
            "Las soluciones rápidas en comisionamiento suelen ser mortales."
        ),
        "guionReel": "7 de febrero de 2010: La explosión de Kleen Energy. Limpiar cañerías con gas natural detonó una central entera. La lección que creó la norma NFPA 56."
    },
    {
        "id": "2027-039",
        "fecha": "08 FEBRERO",
        "fechaPublicacion": "2027-02-08",
        "expediente": "#039 (2027)",
        "carpeta": "1989-02-08-impacto-cerro-vuelo-independent-air-1851-azores",
        "titular": "CONFUSIÓN EN EL PICO: EL VUELO INDEPENDENT AIR 1851",
        "palabraResaltada": "CONFUSIÓN",
        "subtitulo": "Error en el ajuste del altímetro QNH, colación incorrecta del piloto y choque contra la montaña en Azores.",
        "etiquetaImagen": "FACTOR HUMANO · IMPACTO CONTRA EL TERRENO (CFIT)",
        "tipoRiesgo": "Comunicaciones Críticas y Navegación Aérea",
        "parrafos": [
            "El 8 de febrero de 1989, el vuelo chárter 1851 de Independent Air, un Boeing 707 con 144 personas procedentes de Italia, se estrelló contra la ladera del Pico Alto en la isla de Santa María, en las Azores portuguesas. No hubo sobrevivientes.",
            "La causa principal fue una cadena de fallas de comunicación: el controlador aéreo transmitió una presión barométrica de 1027 milibares, pero el copiloto entendió y colacionó erróneamente 1014. El ajuste incorrecto del altímetro hizo que la tripulación creyera que volaba 300 pies más arriba de su posición real, sumado a una autorización no advertida por debajo de la altitud mínima del sector.",
            "El accidente aceleró la adopción estricta de la fraseología aeronáutica estandarizada de la OACI, la verificación obligatoria por colación cruzada (readback) y el desarrollo de sistemas mejorados de aviso de proximidad al suelo (EGPWS) con bases de datos topográficas satelitales."
        ],
        "puntosClave": [
            "Colación incorrecta de parámetros numéricos críticos no corregida por el emisor del mensaje.",
            "Error de ajuste barométrico del altímetro que desfasó la lectura de altura de la aeronave.",
            "Descenso no advertido por debajo de la altitud mínima de seguridad en aproximación nocturna o nubosa.",
            "Importancia de la comunicación bidireccional en bucle cerrado (cerrar el circuito de mensaje) en operaciones críticas."
        ],
        "pregunta": "¿Verifican en su planta que las instrucciones radiales sobre presiones, voltajes o válvulas se repitan textualmente de vuelta para confirmar entendimiento exacto?",
        "fuente": "Direcção-Geral da Aviação Civil de Portugal (DGAC) & NTSB Safety Information",
        "guionLargo": (
            "El 8 de febrero de 1989, un Boeing 707 con 144 pasajeros se estrelló contra la montaña Pico Alto en las Azores. "
            "El origen del choque fue una simple confusión numérica: el piloto anotó mal la presión atmosférica dictada por la torre, "
            "ajustando su altímetro con un error que le hacía creer que volaba más alto de lo que realmente estaba. Nadie corrigió la colación. "
            "Esta tragedia consolidó la regla del bucle cerrado en comunicaciones de seguridad: todo dato numérico crítico debe ser repetido "
            "y verificado palabra por palabra antes de actuar."
        ),
        "guionReel": "8 de febrero de 1989: El vuelo Independent Air 1851 se estrella en las Azores. Un número mal entendido en el altímetro causó 144 muertes. Comunicación crítica."
    },
    {
        "id": "2027-040",
        "fecha": "09 FEBRERO",
        "fechaPublicacion": "2027-02-09",
        "expediente": "#040 (2027)",
        "carpeta": "2001-02-09-colision-submarino-uss-greeneville-ehime-maru-hawai",
        "titular": "EMERGENCIA CIEGA: EL EMBATE DEL USS GREENEVILLE",
        "palabraResaltada": "EMERGENCIA",
        "subtitulo": "Maniobra de soplado rápido para civiles, barrido visual apresurado y hundimiento del pesquero Ehime Maru.",
        "etiquetaImagen": "SEGURIDAD OPERACIONAL · DISCIPLINA DE MANDO",
        "tipoRiesgo": "Complacencia en Maniobras y Vigilancia de Sensores",
        "parrafos": [
            "El 9 de febrero de 2001, frente a las costas de Oahu, Hawái, el submarino de ataque nuclear USS Greeneville realizaba una maniobra de emergencia de ascenso rápido a la superficie ('blow' de tanques de lastre) con invitados civiles a bordo. Al emerger a gran velocidad, impactó violentamente por debajo al buque escuela pesquero japonés Ehime Maru.",
            "El pesquero se hundió en menos de diez minutos, causando la muerte de 9 personas, incluidos cuatro estudiantes adolescentes. La investigación de la NTSB y la Armada demostró que el comandante del submarino tenía prisa por finalizar la visita y realizó un barrido de periscopio apresurado de apenas 80 segundos, sin esperar la actualización del sonar ni coordinar con el operador de trazado acústico.",
            "El choque forzó un endurecimiento drástico en las normas militares navales: se prohibió la operación de controles críticos por parte de civiles, se fijaron tiempos mínimos obligatorios de escaneo periscópico de 360 grados y se reforzó la gestión de recursos de tripulación (BRM) frente a la autoridad unipersonal del capitán."
        ],
        "puntosClave": [
            "Presión de tiempo autoimpuesta que degrada la verificación completa de los sensores de entorno.",
            "Maniobras de alto riesgo ejecutadas con fines demostrativos o de complacencia.",
            "Falta de comunicación asertiva del equipo de sonar que no advirtió la proximidad del barco al comandante.",
            "Importancia de la doble verificación en maniobras de interfase ciega (cambio de nivel o plano)."
        ],
        "pregunta": "¿Permite su protocolo operativo que las prisas o demostraciones comerciales acorten los pasos de verificación de seguridad previos a una maniobra crítica?",
        "fuente": "National Transportation Safety Board (NTSB Marine Accident Report MAR-01-01) & U.S. Navy Court of Inquiry",
        "guionLargo": (
            "El 9 de febrero de 2001, frente a Hawái, el submarino nuclear USS Greeneville emergió disparado hacia la superficie en una maniobra "
            "de demostración para invitados civiles, partiendo en dos al barco pesquero japonés Ehime Maru y matando a nueve personas. "
            "El comandante, apurado por la agenda, miró por el periscopio durante unos pocos segundos sin consultar los datos del sonar ni esperar "
            "confirmación de su equipo. La complacencia y la prisa anularon la prudencia. En cualquier industria, jamás debe acelerarse un paso de inspección previo a una maniobra que no permita marcha atrás."
        ),
        "guionReel": "9 de febrero de 2001: El submarino USS Greeneville hunde al Ehime Maru. Una maniobra apresurada para impresionar civiles que terminó en tragedia naval."
    },
    {
        "id": "2027-041",
        "fecha": "10 FEBRERO",
        "fechaPublicacion": "2027-02-10",
        "expediente": "#041 (2027)",
        "carpeta": "1973-02-10-explosion-tanque-gnl-staten-island-texas-eastern",
        "titular": "GAS BAJO EL DOMO: LA EXPLOSIÓN DE GNL EN STATEN ISLAND",
        "palabraResaltada": "DOMO",
        "subtitulo": "Reparación de revestimiento de poliuretano, vapores inflamables en tanque vacío y colapso de cúpula de concreto.",
        "etiquetaImagen": "ESPACIOS CONFINADOS · ATMÓSFERAS INFLAMABLES",
        "tipoRiesgo": "Seguridad en Almacenamiento Criogénico de GNL",
        "parrafos": [
            "El 10 de febrero de 1973, en Staten Island, Nueva York, se produjo una violenta deflagración dentro de un gigantesco tanque de almacenamiento de gas natural licuado (GNL) de la Texas Eastern Transmission Corp. La explosión levantó la cúpula de hormigón de varias toneladas, que cayó al interior aplastando a 40 trabajadores que realizaban labores de mantenimiento.",
            "El tanque había sido vaciado y puesto fuera de servicio un año antes para reparar fugas en su membrana interna. Sin embargo, los vapores residuales atrapados en el aislamiento de espuma de poliuretano continuaron liberándose lentamente. El calor de una plancha eléctrica de soldar o una chispa en el recinto cerrado encendió la atmósfera enriquecida, desatando una sobrepresión que reventó el techo.",
            "Este siniestro impulsó la creación de la norma NFPA 59A sobre producción y manipulación de GNL, estableciendo mediciones continuas de gases en cavidades de aislamiento, purgas obligatorias con nitrógeno y estrictas distancias de separación para plantas criogénicas cerca de zonas urbanas."
        ],
        "puntosClave": [
            "Desorción continua de hidrocarburos atrapados en materiales aislantes porosos tras el vaciado.",
            "Falsa sensación de seguridad al considerar un tanque 'vacío' sin monitoreo atmosférico en tiempo real.",
            "Colapso catastrófico de estructuras de techos de hormigón por sobrepresión interna moderada.",
            "Adopción obligatoria de la norma NFPA 59A para tanques criogénicos de contención completa."
        ],
        "pregunta": "¿Se mide continuamente la atmósfera de un tanque confinado durante todo el turno de trabajo o solo se hace un control puntual al inicio del día?",
        "fuente": "National Transportation Safety Board (NTSB Pipeline Accident Report PAR-73-1) & NFPA 59A Standard",
        "guionLargo": (
            "El 10 de febrero de 1973, en Nueva York, un tanque de gas natural licuado que estaba vacío para reparaciones explotó violentamente, "
            "haciendo colapsar su cúpula de concreto y matando a 40 obreros en su interior. La espuma aislante de las paredes había absorbido gas "
            "durante años y lo desprendió lentamente en el espacio confinado hasta crear una mezcla explosiva encendida por herramientas de calor. "
            "El desastre demostró que un tanque vacío nunca está seguro sin purga de nitrógeno y monitoreo continuo de gas en cada rincón del aislamiento."
        ),
        "guionReel": "10 de febrero de 1973: La explosión en el tanque de GNL de Staten Island. 40 trabajadores atrapados bajo el domo. La lección que creó la NFPA 59A."
    },
    {
        "id": "2027-042",
        "fecha": "11 FEBRERO",
        "fechaPublicacion": "2027-02-11",
        "expediente": "#042 (2027)",
        "carpeta": "1978-02-11-accidente-vuelo-pacific-western-314-cranbrook-nieve",
        "titular": "PISTA OCUPADA: EL VUELO PACIFIC WESTERN 314",
        "palabraResaltada": "OCUPADA",
        "subtitulo": "Quitanieves en pista no notificada, frustrada con reversas trabadas y choque en Cranbrook.",
        "etiquetaImagen": "SEGURIDAD DE PISTA · SISTEMAS DE PROPULSIÓN",
        "tipoRiesgo": "Incursión en Pista y Coordinación Operacional",
        "parrafos": [
            "El 11 de febrero de 1978, el vuelo 314 de Pacific Western Airlines, un Boeing 737-200, intentó aterrizar en el Aeropuerto de Cranbrook, Columbia Británica, en medio de una nevada. Al tocar tierra, los pilotos divisaron repentinamente un camión quitanieves despejando la misma pista.",
            "La tripulación abortó el aterrizaje de inmediato e intentó una maniobra de motor y al aire (go-around). Sin embargo, los inversores de empuje mecánicos ya habían comenzado a desplegarse; el inversor del motor izquierdo no logró retraerse a tiempo por falta de presión hidráulica, provocando un empuje asimétrico incontrolable que hizo que el avión virara bruscamente y se estrellara contra la nieve, muriendo 42 personas.",
            "La investigación canadiense reveló fallas de comunicación: el operador del quitanieves no calculó el adelanto del vuelo y la estación de radio carecía de confirmación positiva. El siniestro impulsó bloqueos mecánicos en los inversores de empuje y protocolos rigurosos de despeje de pista con tiempo de guarda garantizado."
        ],
        "puntosClave": [
            "Incursión en pista por falta de control positivo del movimiento de maquinaria de mantenimiento.",
            "Peligro de abortar aterrizajes una vez que se activan los inversores de empuje en el tren principal.",
            "Fallo de retracción asimétrica de inversores neumáticos que genera pérdida de control lateral.",
            "Obligatoriedad de mantener despejadas y confirmadas las pistas al menos 15 minutos antes de cualquier llegada estimada."
        ],
        "pregunta": "¿Existe confirmación radial positiva y bloqueo de acceso vehicular a zonas donde operan equipos pesados o aeronaves en movimiento?",
        "fuente": "Transport Canada Aviation Safety Investigation Report & Boeing Safety Summaries",
        "guionLargo": (
            "El 11 de febrero de 1978, un Boeing 737 aterrizó en Canadá y se topó con un camión quitanieves limpiando la pista. "
            "Los pilotos intentaron levantar vuelo de inmediato, pero uno de los inversores de empuje quedó trabado hacia atrás, haciendo que "
            "el avión cayera descontrolado y cobrara 42 vidas. La máquina limpiadora no sabía que el avión se había adelantado en su ruta. "
            "La coordinación entre vehículos de superficie y operaciones en curso exige comunicación en tiempo real y confirmación visual indiscutible."
        ),
        "guionReel": "11 de febrero de 1978: El vuelo Pacific Western 314 choca contra la nieve por una pista ocupada. La importancia de la coordinación en pistas activas."
    },
    {
        "id": "2027-043",
        "fecha": "12 FEBRERO",
        "fechaPublicacion": "2027-02-12",
        "expediente": "#043 (2027)",
        "carpeta": "2009-02-12-perdida-control-vuelo-colgan-air-3407-buffalo-hielo",
        "titular": "PÉRDIDA EN LA NOCHE: EL VUELO COLGAN AIR 3407",
        "palabraResaltada": "PÉRDIDA",
        "subtitulo": "Engelamiento severo, respuesta errónea al vibrador de palanca por fatiga y cambio histórico de la regla de las 1.500 horas.",
        "etiquetaImagen": "GESTIÓN DE LA FATIGA · FACTORES HUMANOS",
        "tipoRiesgo": "Seguridad Operacional y Entrenamiento de Vuelo",
        "parrafos": [
            "El 12 de febrero de 2009, el vuelo 3407 de Colgan Air (Continental Connection), un turbohélice Bombardier Dash 8 Q400, cayó en barrena sobre una casa en Clarence Center, en las afueras de Buffalo, Nueva York, muriendo sus 49 ocupantes y una persona en tierra.",
            "Durante la aproximación con condiciones de hielo en las alas, la velocidad decayó inadvertidamente hasta activar el 'stick shaker' (alarma de pérdida aerodinámica). En lugar de empujar la palanca hacia adelante para bajar la nariz y recuperar velocidad, el capitán reaccionó de manera opuesta tirando hacia atrás, empeorando la pérdida y llevando al avión a un desplome irrecuperable.",
            "La NTSB identificó la fatiga severa de la tripulación como factor determinante, revelando que los pilotos dormían en salas de descanso del aeropuerto por los bajos salarios de las aerolíneas regionales. Este accidente provocó la ley federal más estricta en aviación moderna: la regla de las 1.500 horas mínimas de experiencia para copilotos y estrictos límites de jornadas laborales de descanso."
        ],
        "puntosClave": [
            "Respuesta motora inadecuada y sobresalto (startle effect) ante alarmas críticas debido al cansancio acumulado.",
            "Monitoreo inadecuado de la velocidad del instrumento durante aproximaciones con formación de hielo.",
            "Impacto directo de los bajos salarios y largos traslados en la privación crónica del sueño de los operadores.",
            "Aprobación de la Ley de Seguridad de la Aviación de 2010 con regulaciones estrictas de gestión de fatiga (FRMS)."
        ],
        "pregunta": "¿Cuenta su empresa con un sistema científico de gestión del riesgo por fatiga (FRMS) que impida a personal agotado operar maquinaria crítica?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-10-01, Colgan Air 3407)",
        "guionLargo": (
            "El 12 de febrero de 2009, en Buffalo, Nueva York, el vuelo Colgan Air 3407 cayó en pérdida sobre una vivienda, dejando 50 víctimas mortales. "
            "El avión acumuló hielo y perdió velocidad; al activarse la alarma vibratoria, el piloto, fatigado y sin haber dormido adecuadamente, "
            "tiró instintivamente hacia atrás provocando el choque fatal. La investigación sacó a la luz la precarización y el agotamiento de las tripulaciones "
            "regionales, obligando al Congreso de EE. UU. a cambiar radicalmente las leyes de descanso y entrenamiento de pilotos. La fatiga humana mata igual que una falla mecánica."
        ),
        "guionReel": "12 de febrero de 2009: La tragedia del Colgan Air 3407. Fatiga extrema y una reacción errónea que transformó las leyes de descanso en aviación."
    },
    {
        "id": "2027-044",
        "fecha": "13 FEBRERO",
        "fechaPublicacion": "2027-02-13",
        "expediente": "#044 (2027)",
        "carpeta": "1970-02-13-incendio-plataforma-charlie-chevron-golfo-mexico",
        "titular": "FUEGO EN ALTA MAR: LA PLATAFORMA CHARLIE DE CHEVRON",
        "palabraResaltada": "PLATAFORMA",
        "subtitulo": "Retiro de válvulas de seguridad de fondo de pozo (storm chokes) y derrame masivo de crudo en Luisiana.",
        "etiquetaImagen": "SEGURIDAD OFFSHORE · INTEGRIDAD DE POZOS",
        "tipoRiesgo": "Control de Pozos Petroleros y Gestión Ambiental",
        "parrafos": [
            "El 10 de febrero de 1970 (declarada en su pico de combate el 13 de febrero), la plataforma costa afuera Main Pass Block 41C ('Plataforma Charlie') de Chevron, ubicada a 18 km de la costa de Luisiana en el Golfo de México, sufrió una erupción de gas y condensado que desató un incendio monumental, quemando 8 pozos simultáneamente durante casi un mes.",
            "La investigación federal descubrió una práctica negligente generalizada: los operadores habían retirado sistemáticamente las válvulas de seguridad subsuperficiales automáticas de fondo de pozo ('storm chokes') porque se obstruían con arena y reducían el caudal de producción. Al ocurrir la pérdida de control, no hubo ninguna barrera mecánica de fondo para cerrar los pozos.",
            "Chevron fue multada con una suma récord de la época y el gobierno estadounidense reformuló la normativa offshore, creando el Servicio de Gestión de Minerales (MMS) y haciendo obligatorias las válvulas de seguridad de fondo de pozo controladas desde superficie (SCSSV) a prueba de manipulaciones."
        ],
        "puntosClave": [
            "Retiro clandestino de salvaguardas de seguridad pasiva para evitar pérdidas de caudal o falsas paradas.",
            "Efecto dominó de incendios en cabezales múltiples agrupados en plataformas marinas compactas.",
            "Necesidad de aislamiento de fondo independiente para cada pozo petrolero submarino.",
            "Inspecciones regulatorias rigurosas con facultades para paralizar operaciones que desactiven dispositivos de seguridad."
        ],
        "pregunta": "¿Existe en su operación algún bypass o puenteo de enclavamientos de seguridad implementado para 'no entorpecer la producción'?",
        "fuente": "U.S. Geological Survey & Department of the Interior Investigation into the Chevron Main Pass Fire (1970)",
        "guionLargo": (
            "El 13 de febrero de 1970, en el Golfo de México, la plataforma petrolera Charlie de Chevron ardió durante semanas con ocho pozos en llamas. "
            "La causa del descontrol fue que la empresa había retirado las válvulas de seguridad de fondo para que la arena no frenara la extracción de crudo. "
            "Sin barreras de contención profunda, el pozo ardió sin control derramando miles de barriles en el mar. El siniestro sentó un precedente penal: "
            "anular o puentear salvaguardas de diseño por ganar productividad es un delito que tarde o temprano desata una catástrofe ambiental."
        ),
        "guionReel": "13 de febrero de 1970: Fuego en la plataforma Charlie de Chevron. Retirar válvulas de seguridad por apurar la producción causó un mes de llamas en el mar."
    },
    {
        "id": "2027-045",
        "fecha": "14 FEBRERO",
        "fechaPublicacion": "2027-02-14",
        "expediente": "#045 (2027)",
        "carpeta": "2004-02-14-colapso-cupula-transvaal-park-moscu-corrosion-cloro",
        "titular": "COLAPSO EN EL AGUA: LA CÚPULA DEL TRANSVAAL PARK",
        "palabraResaltada": "CÚPULA",
        "subtitulo": "Corrosión por cloruros en hormigón armado, microfisuras y desplome de cubierta sobre 400 bañistas en Moscú.",
        "etiquetaImagen": "CORROSIÓN ESTRUCTURAL · INGENIERÍA DE MATERIALES",
        "tipoRiesgo": "Integridad Estructural y Ambientes Agresivos",
        "parrafos": [
            "El 14 de febrero de 2004, Día de San Valentín, la cúpula de hormigón armado del parque acuático Transvaal Park en Moscú colapsó repentinamente sobre las piscinas y zonas de juegos infantiles. El desplome de la estructura de 5.000 metros cuadrados causó la muerte de 28 personas, entre ellos 8 niños, y más de 190 heridos.",
            "El peritaje técnico concluyó que el colapso se debió a una combinación de errores de diseño y ambiente agresivo no previsto: los vapores de cloro de las piscinas, combinados con la alta humedad y la falta de ventilación en el entretecho, generaron ácido clorhídrico por condensación que atacó las armaduras de acero no inoxidable del pilar de apoyo número 11, provocando corrosión bajo tensión y fractura frágil.",
            "La tragedia del Transvaal Park demostró los riesgos extremos de diseñar estructuras monumentales de hormigón en atmósferas cloradas sin barreras anticorrosivas específicas, forzando auditorías estructurales en todos los recintos deportivos cubiertos de Europa del Este e imponiendo el uso de aceros austeníticos especiales."
        ],
        "puntosClave": [
            "Ataque severo por corrosión bajo tensión provocada por condensación de vapores de cloro en cubiertas.",
            "Deficiencias en el cálculo estructural de columnas delgadas sometidas a sobrecargas térmicas y de nieve.",
            "Inadecuación de sistemas de extracción de aire en piscinas cerradas que concentran cloraminas en las partes altas.",
            "Mantenimiento e inspección no destructiva por ultrasonidos en nudos de hormigón expuestos a vapores químicos."
        ],
        "pregunta": "¿Se evalúa en su instalación el efecto corrosivo de los vapores químicos ambientales sobre las vigas y techos metálicos estructurales?",
        "fuente": "Comisión de Peritaje de la Ciudad de Moscú & International Association for Bridge and Structural Engineering (IABSE Case Study)",
        "guionLargo": (
            "El 14 de febrero de 2004, la inmensa cúpula de concreto del parque acuático Transvaal Park en Moscú se desplomó sobre las piscinas, "
            "matando a 28 personas. Los vapores de cloro del agua, sumados a una ventilación deficiente, generaron un ambiente ácido que corroyó "
            "silenciosamente las barras de acero dentro de los pilares de soporte hasta que uno de ellos cedió bajo el peso del techo. "
            "Esta tragedia recordó a la ingeniería mundial que los ambientes químicos agresivos destruyen las estructuras desde adentro "
            "si no se seleccionan materiales resistentes a la corrosión y no se ventilan los recintos confinados."
        ),
        "guionReel": "14 de febrero de 2004: El desplome del Transvaal Park en Moscú. Cloro y humedad que carcomieron el acero del techo. Lecciones de integridad estructural."
    },
    {
        "id": "2027-046",
        "fecha": "15 FEBRERO",
        "fechaPublicacion": "2027-02-15",
        "expediente": "#046 (2027)",
        "carpeta": "1982-02-15-hundimiento-plataforma-ocean-ranger-terranova",
        "titular": "ZAFARRANCHO EN EL ATLÁNTICO: LA PÉRDIDA DEL OCEAN RANGER",
        "palabraResaltada": "ZAFARRANCHO",
        "subtitulo": "Rotura de ojo de buey por ola gigante, cortocircuito en consola de lastre y zozobra con 84 víctimas en Terranova.",
        "etiquetaImagen": "SEGURIDAD OFFSHORE · ESTABILIDAD NAVAL",
        "tipoRiesgo": "Seguridad Marítima y Supervivencia en Aguas Árticas",
        "parrafos": [
            "La madrugada del 15 de febrero de 1982, en los Grandes Bancos de Terranova, Canadá, la mayor plataforma de perforación semisumergible del mundo en ese momento, la Ocean Ranger, se hundió en medio de una tormenta atlántica con vientos de 190 km/h y olas de más de 20 metros. Los 84 tripulantes a bordo fallecieron.",
            "Una ola monstruo rompió el ojo de buey de la sala de control de lastre, situada en una pata de la plataforma a apenas 9 metros sobre el agua. El agua de mar mojó la consola eléctrica principal, provocando cortocircuitos que activaron inadvertidamente las válvulas de lastre. La tripulación intentó operar manualmente los solenoides, pero sin diagramas claros ni entrenamiento específico empeoraron la escora, haciendo zozobrar la estructura.",
            "La Comisión Real Canadiense obligó a rediseñar la ubicación de salas de control de lastre por encima de la cubierta principal, implementar redundancia a prueba de fallos en válvulas marinas y creó la obligatoriedad de trajes de inmersión térmica individuales y botes salvavidas cerrados totalmente cerrados tipo caída libre."
        ],
        "puntosClave": [
            "Emplazamiento inadecuado de cuartos de control críticos vulnerables a impactos de olas gigantes.",
            "Válvulas de lastre eléctricas que no tenían modo de 'posición segura por fallo' (fail-safe).",
            "Falta de capacitación técnica marina en estabilidad para operadores de plataformas de perforación.",
            "Ausencia de trajes térmicos de supervivencia en aguas gélidas que provocó hipotermia fatal en minutos."
        ],
        "pregunta": "¿Están los paneles de control de mando de sus sistemas críticos protegidos contra la entrada accidental de agua o líquidos de proceso?",
        "fuente": "Royal Commission on the Ocean Ranger Marine Disaster (Report 1984) & National Research Council of Canada",
        "guionLargo": (
            "El 15 de febrero de 1982, la enorme plataforma semisumergible Ocean Ranger zozobró frente a las costas de Canadá, muriendo sus 84 tripulantes. "
            "Una ola gigante reventó la ventana del cuarto de control de lastre y el agua marina provocó cortocircuitos en la consola, abriendo válvulas "
            "que desequilibraron la plataforma. En la desesperación, los operarios intentaron accionar los mandos a mano sin comprender el sistema y hundieron "
            "la nave en las aguas congeladas. El desastre obligó a elevar los cuartos de control y a exigir trajes térmicos de supervivencia obligatorios en altamar."
        ),
        "guionReel": "15 de febrero de 1982: El naufragio del Ocean Ranger. 84 vidas perdidas por un cortocircuito en la sala de lastre. Lecciones clave de estabilidad marina."
    },
    {
        "id": "2027-047",
        "fecha": "16 FEBRERO",
        "fechaPublicacion": "2027-02-16",
        "expediente": "#047 (2027)",
        "carpeta": "1996-02-16-colision-trenes-marc-amtrak-silver-spring-maryland",
        "titular": "FUEGO EN LA VÍA: LA COLISIÓN DE SILVER SPRING",
        "palabraResaltada": "FUEGO",
        "subtitulo": "Señal restrictiva desatendida, rotura de tanques de diésel y puertas de pasajeros bloqueadas.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · EVACUACIÓN DE PASAJEROS",
        "tipoRiesgo": "Control de Tráfico Ferroviario y Protección en Choques",
        "parrafos": [
            "El 16 de febrero de 1996, en Silver Spring, Maryland, un tren de pasajeros suburbano MARC 286 colisionó casi frontalmente con el expreso Capitol Limited de Amtrak en un desvío de vías durante una intensa tormenta de nieve. Murieron 11 personas en el coche delantero de MARC, consumidos por un violento incendio.",
            "La tripulación de MARC había olvidado una señal previa de aproximación y viajaba a exceso de velocidad, sin poder detenerse ante la señal de parada absoluta. Al chocar, el tanque de combustible diésel de la locomotora de Amtrak se rasgó, derramando combustible sobre el coche de cabeza de MARC. Los pasajeros no pudieron escapar porque las puertas batientes requerían herramientas especiales para abrirse y las ventanas de emergencia no tenían señalización clara.",
            "La NTSB exigió tras este siniestro la implementación obligatoria del Control Positivo de Trenes (PTC) para frenar convoyes automáticamente ante señales en rojo, la instalación de tanques de combustible reforzados con mamparos antidesgarro y ventanas de salida de emergencia con palancas visibles en todos los vagones."
        ],
        "puntosClave": [
            "Dependencia exclusiva de la memoria humana para respetar señales restrictivas intermedias.",
            "Vulnerabilidad de tanques de combustible diésel en impactos que desatan fuegos post-colisión.",
            "Puertas de pasajeros sin mecanismos de apertura manual de emergencia al perderse la energía eléctrica.",
            "Implementación del sistema Positive Train Control (PTC) y ventanas de emergencia desmontables tipo cremallera."
        ],
        "pregunta": "¿Pueden abrirse manualmente y sin herramientas todas las puertas de salida de emergencia de sus instalaciones ante un corte total de energía?",
        "fuente": "National Transportation Safety Board (NTSB Railroad Accident Report RAR-97-02)",
        "guionLargo": (
            "El 16 de febrero de 1996, en Maryland, un tren de cercanías chocó de frente contra un expreso de Amtrak al ignorar una señal en rojo. "
            "El impacto reventó los depósitos de combustible y provocó un infierno que atrapó a once personas en el primer vagón. Los pasajeros "
            "golpearon desesperadamente las puertas, pero estas requerían llaves especiales y energía eléctrica para destrabarse. La tragedia "
            "demostró que toda salida de emergencia debe contar con mecanismos manuales accesibles para cualquier persona y aceleró la instalación "
            "del frenado automático de trenes."
        ),
        "guionReel": "16 de febrero de 1996: El choque de trenes en Silver Spring. Salidas bloqueadas y fuego de combustible. La lección del Control Positivo de Trenes."
    },
    {
        "id": "2027-048",
        "fecha": "17 FEBRERO",
        "fechaPublicacion": "2027-02-17",
        "expediente": "#048 (2027)",
        "carpeta": "2006-02-17-megadeslizamiento-guinsaugon-leyte-filipinas",
        "titular": "LA MONTAÑA LÍQUIDA: EL DESLIZAMIENTO DE GUINSAUGON",
        "palabraResaltada": "MONTAÑA",
        "subtitulo": "Saturación hídrica por lluvias extremas, deforestación de laderas y sepultura de una comunidad en Filipinas.",
        "etiquetaImagen": "ESTABILIDAD DE TALUDES · RIESGO GEOLÓGICO",
        "tipoRiesgo": "Gestión de Riesgos de Desastres Naturales y Geotecnia",
        "parrafos": [
            "El 17 de febrero de 2006, en la isla de Leyte, Filipinas, la ladera este del monte Kan-abag colapsó repentinamente. Una avalancha de roca y barro de más de 15 millones de metros cúbicos recorrió tres kilómetros a 100 km/h, sepultando por completo la aldea de Guinsaugon a más de 30 metros de profundidad y dejando más de 1.100 víctimas fatales.",
            "La zona había recibido más de 1.100 milímetros de lluvia en dos semanas (cuatro veces el promedio normal), provocando una saturación total del manto de suelo sobre un estrato rocoso fracturado por la falla activa de Filipinas. La pérdida de cobertura vegetal por tala histórica eliminó el anclaje radicular que sostenía los taludes empinados.",
            "El desastre de Guinsaugon transformó las políticas de mapeo georreferenciado de amenazas por deslizamiento en Asia, obligando a reubicar asentamientos en zonas de cono de deyección e imponiendo sistemas de alerta temprana basados en umbrales acumulados de precipitaciones pluviométricas."
        ],
        "puntosClave": [
            "Pérdida súbita de cohesión del suelo en pendientes pronunciadas por saturación hídrica extrema.",
            "Efecto de lubricación y desestabilización en planos de falla geológica preexistentes.",
            "Desmantelamiento de la estabilidad mecánica de taludes debido a la deforestación y cambio de uso de suelo.",
            "Uso obligatorio de pluviómetros telemétricos y órdenes de evacuación preventiva antes de que se alcance el umbral crítico."
        ],
        "pregunta": "¿Cuenta su empresa con protocolos de evacuación automática en proyectos de montaña cuando las lluvias acumuladas superan los límites geotécnicos seguros?",
        "fuente": "Mines and Geosciences Bureau of the Philippines (MGB) & USGS Landslide Hazards Program",
        "guionLargo": (
            "El 17 de febrero de 2006, la montaña colapsó sobre la aldea de Guinsaugon en Filipinas, sepultando a más de mil personas bajo un mar "
            "de 15 millones de metros cúbicos de lodo y roca. Dos semanas de lluvias torrenciales saturaron por completo el terreno empinado, "
            "desprovisto de bosques protectores, hasta que la gravedad desató la avalancha. La tragedia enseñó que la naturaleza avisa: "
            "cuando las lluvias sobrepasan los límites de absorción del suelo en zonas montañosas, la evacuación preventiva inmediata es la única barrera para salvar vidas."
        ),
        "guionReel": "17 de febrero de 2006: El megadeslizamiento de Guinsaugon. Una montaña entera que sepultó a un pueblo. Lecciones de geotecnia y lluvias críticas."
    },
    {
        "id": "2027-049",
        "fecha": "18 FEBRERO",
        "fechaPublicacion": "2027-02-18",
        "expediente": "#049 (2027)",
        "carpeta": "2004-02-18-explosion-tren-quimicos-nishapur-iran",
        "titular": "ONDA MORTAL EN LAS VÍAS: LA EXPLOSIÓN DE NISHAPUR",
        "palabraResaltada": "ONDA",
        "subtitulo": "Desenganche involuntario de 51 vagones con nitrato de amonio y azufre, incendio y detonación masiva en Irán.",
        "etiquetaImagen": "TRANSPORTE DE MATERIALES PELIGROSOS · HAZMAT",
        "tipoRiesgo": "Seguridad Ferroviaria y Respuesta ante Emergencias Químicas",
        "parrafos": [
            "El 18 de febrero de 2004, en la estación de Khayyam, cerca de Nishapur, Irán, un convoy de 51 vagones de carga se desprendió accidentalmente en una pendiente, rodó sin control durante 20 kilómetros y descarriló al llegar a una curva, volcando cargas de azufre, fertilizante de nitrato de amonio, combustible y algodón.",
            "Se desató un incendio masivo que congregó a decenas de bomberos, rescatistas, autoridades locales y curiosos. Cinco horas después, mientras intentaban sofocar las llamas, el nitrato de amonio contaminado con hidrocarburos y confinado bajo el calor extremo alcanzó su punto de detonación: una explosión devastadora de cientos de toneladas demolió cinco aldeas, matando a 320 personas e hiriendo a más de 450.",
            "La catástrofe de Nishapur subrayó los peligros extremos de transportar mercancías incompatibles en el mismo convoy, la necesidad de frenos de mano y cuñas de estacionamiento certificadas en maniobras de patios, y el protocolo ineludible de evacuación perimetral masiva ante fuegos no controlados de nitrato de amonio."
        ],
        "puntosClave": [
            "Falta de frenos mecánicos y calzos adecuados que permitió la fuga descontrolada del tren en pendiente.",
            "Transporte combinado de agentes oxidantes (nitrato de amonio) con combustibles y azufre en el mismo convoy.",
            "Falso concepto de 'combatir el fuego': el nitrato de amonio sobrecalentado y contaminado detona sin aviso previo.",
            "Distancias de evacuación obligatorias de al menos 1.6 km según la Guía de Respuesta a Emergencias (GRE)."
        ],
        "pregunta": "¿Comprende su brigada de emergencia que ante un incendio fuera de control con nitrato de amonio o fertilizantes la única respuesta segura es la retirada y evacuación total?",
        "fuente": "Iranian Red Crescent Society & International Railway Safety Association Case Studies",
        "guionLargo": (
            "El 18 de febrero de 2004, en Irán, un tren cargado con azufre, gasolina y nitrato de amonio se desenganchó y descarriló a toda velocidad. "
            "Mientras bomberos y lugareños combatían el fuego resultante, el fertilizante absorbió el combustible caliente y detonó con una fuerza descomunal, "
            "matando a más de 300 personas y pulverizando aldeas cercanas. La tragedia evidenció una regla fundamental de materiales peligrosos: "
            "el nitrato de amonio envuelto en fuego no se apaga con mangueras; exige la evacuación perimetral masiva inmediata antes de que explote."
        ),
        "guionReel": "18 de febrero de 2004: La explosión del tren en Nishapur. 320 muertos por combatir un incendio de nitrato de amonio. Protocolos HAZMAT obligatorios."
    },
    {
        "id": "2027-050",
        "fecha": "19 FEBRERO",
        "fechaPublicacion": "2027-02-19",
        "expediente": "#050 (2027)",
        "carpeta": "2006-02-19-explosion-metano-mina-pasta-de-conchos-mexico",
        "titular": "EL POZO OLVIDADO: LA EXPLOSIÓN DE PASTA DE CONCHOS",
        "palabraResaltada": "OLVIDADO",
        "subtitulo": "Acumulación de metano, polvo de carbón sin inertizar y 65 mineros atrapados en Coahuila.",
        "etiquetaImagen": "MINERÍA DE CARBÓN · EXPLOSIÓN DE GRISÚ",
        "tipoRiesgo": "Atmósferas Explosivas y Cumplimiento Normativo Minero",
        "parrafos": [
            "El 19 de febrero de 2006, a las 02:10 horas, la mina de carbón Pasta de Conchos en San Juan de Sabinas, Coahuila, México, sufrió una catastrófica explosión de gas metano y polvo de carbón que colapsó los túneles a más de 150 metros de profundidad. Sesenta y cinco mineros del turno nocturno quedaron atrapados para siempre en el interior.",
            "Meses antes del siniestro, inspecciones oficiales y reportes de los trabajadores habían detectado fallas severas en el sistema de ventilación principal, falta de espolvoreo de roca caliza para neutralizar el polvo combustible y deficiencias en los detectores fijos de metano, los cuales operaban con fallas recurrentes sin que la empresa suspendiera las labores de extracción.",
            "La tragedia de Pasta de Conchos conmocionó a México y derivó en recomendaciones de la CNDH y la OIT, exigiendo la reforma de las normas oficiales NOM-032-STPS sobre seguridad en minas subterráneas de carbón, la clausura preventiva inmediata ante concentraciones de metano superiores al 1% y la prohibición de pozos artesanales ('pocitos') sin salidas de emergencia."
        ],
        "puntosClave": [
            "Operación continua con niveles peligrosos de gas metano por encima del límite máximo permisible.",
            "Omisión del espolvoreo con polvo inerte de caliza, permitiendo que el polvo de carbón propagara la explosión.",
            "Desatención a actas de la Comisión de Seguridad e Higiene que advertían sobre fallas de ventilación.",
            "Obligatoriedad de sistemas de monitoreo continuo de gas telemetrizados con corte automático de energía eléctrica."
        ],
        "pregunta": "¿Existe en su mina o planta un mecanismo real e inmediato para detener el trabajo cuando un detector de gas supera el umbral de advertencia?",
        "fuente": "Comisión Nacional de los Derechos Humanos (Recomendación CNDH 26/2006) & Secretaría del Trabajo y Previsión Social (STPS)",
        "guionLargo": (
            "El 19 de febrero de 2006, una explosión de gas metano y polvo de carbón sepultó a 65 mineros en la mina Pasta de Conchos, en Coahuila, México. "
            "Reportes previos ya habían denunciado que los ventiladores funcionaban deficientemente y que no se espolvoreaba caliza para neutralizar "
            "el polvo explosivo, pero la producción continuó sin corregir las observaciones. Una chispa desató la onda expansiva mortal. "
            "Pasta de Conchos dejó una marca imborrable en la minería: cuando los reportes de los trabajadores y las alertas de gas son ignorados, "
            "el costo humano es incalculable."
        ),
        "guionReel": "19 de febrero de 2006: La tragedia de Pasta de Conchos. 65 mineros atrapados tras advertencias de gas ignoradas. La lección de la NOM-032."
    },
    {
        "id": "2027-051",
        "fecha": "20 FEBRERO",
        "fechaPublicacion": "2027-02-20",
        "expediente": "#051 (2027)",
        "carpeta": "2003-02-20-incendio-the-station-nightclub-espuma-poliuretano",
        "titular": "FUEGO EN EL ESCENARIO: EL INCENDIO DE THE STATION",
        "palabraResaltada": "ESCENARIO",
        "subtitulo": "Pirotecnia bajo techo, espuma acústica de poliuretano no tratada y estampida mortal en Rhode Island.",
        "etiquetaImagen": "PROTECCIÓN CONTRA INCENDIOS · NFPA 101",
        "tipoRiesgo": "Evacuación de Emergencia y Materiales Inflamables",
        "parrafos": [
            "El 20 de febrero de 2003, en West Warwick, Rhode Island, la banda de rock Great White inició su concierto en el club nocturno The Station encendiendo pirotecnia de fuentes de chispas en el escenario. En menos de 40 segundos, las chispas encendieron la espuma de poliuretano colocada en las paredes para aislamiento acústico, desatando un fuego que mató a 100 personas y dejó heridas a más de 200.",
            "La espuma instalada no tenía tratamiento ignífugo y generó una densa nube de cianuro de hidrógeno y monóxido de carbono a velocidad fulgurante. La multitud aterrada se volcó en masa hacia la única puerta por la que habían entrado (la entrada principal), ignorando las salidas laterales de emergencia, provocando un atascamiento humano mortal en el vestíbulo estrecho.",
            "La investigación del NIST modificó radicalmente el Código de Seguridad Humana NFPA 101: se prohibió la pirotecnia en recintos cerrados sin permisos extremos, se exigieron rociadores automáticos obligatorios en clubes para más de 100 personas y se impuso el entrenamiento obligatorio de guías de evacuación y puertas batientes con barra antipánico."
        ],
        "puntosClave": [
            "Uso de espuma de embalaje o poliuretano acústico no ignífugo que actúa como combustible de rápida ignición.",
            "Tendencia psicológica de las multitudes a huir únicamente por la misma puerta por donde ingresaron.",
            "Efecto asfixiante letal del gas cianhídrico desprendido por plásticos en los primeros 60 segundos.",
            "Obligatoriedad de rociadores automáticos y personal entrenado para dirigir a la gente hacia salidas de emergencia secundarias."
        ],
        "pregunta": "¿Están los materiales de revestimiento y aislación acústica de sus salas u oficinas certificados como autoextinguibles bajo normas de fuego?",
        "fuente": "National Institute of Standards and Technology (NIST NCSTAR 2, The Station Nightclub Fire) & NFPA 101",
        "guionLargo": (
            "El 20 de febrero de 2003, una lluvia de chispas pirotécnicas en un concierto dentro del club The Station en Rhode Island "
            "encendió la espuma plástica del techo. En un minuto y medio, el recinto fue devorado por el fuego y gases venenosos de cianuro, "
            "dejando 100 personas fallecidas. El pánico llevó a cientos de jóvenes a aplastarse en la puerta principal mientras las salidas laterales "
            "estaban vacías. El siniestro forzó a la NFPA a exigir rociadores obligatorios y prohibir materiales acústicos inflamables. "
            "Un fuego no da tiempo: en un recinto cerrado, las salidas despejadas son la única línea de vida."
        ),
        "guionReel": "20 de febrero de 2003: El incendio en el club The Station. 100 muertos por espuma acústica inflamable y una puerta colapsada. La gran lección de la NFPA 101."
    },
    {
        "id": "2027-052",
        "fecha": "21 FEBRERO",
        "fechaPublicacion": "2027-02-21",
        "expediente": "#052 (2027)",
        "carpeta": "1985-02-21-fuga-quimica-aldicarb-union-carbide-institute",
        "titular": "LA ALARMA TARDÍA: LA FUGA EN INSTITUTE, VIRGINIA OCCIDENTAL",
        "palabraResaltada": "ALARMA",
        "subtitulo": "Sobrepresión térmica, liberación de 2.000 litros de aldicarb oxima y la reforma comunitaria de EPCRA.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · LEY EPCRA",
        "tipoRiesgo": "Riesgo Químico y Notificación Comunitaria",
        "parrafos": [
            "En febrero de 1985 (tras la conmoción de Bhopal meses antes), la planta de Union Carbide en Institute, Virginia Occidental —la única planta gemela en EE. UU. que fabricaba los mismos pesticidas— sufrió una reacción exotérmica incontrolada en un tanque de almacenamiento con 2.000 litros de aldicarb oxima y cloruro de metileno, rompiendo los discos de ruptura y liberando una nube tóxica sobre la población.",
            "Más de 135 residentes locales fueron hospitalizados con náuseas, quemaduras en ojos y problemas respiratorios. La investigación de la EPA y OSHA descubrió que los operadores demoraron más de 20 minutos en activar las sirenas públicas de emergencia por temor a causar pánico, mientras que los sistemas computarizados de dispersión de plumas no estaban calibrados adecuadamente.",
            "El incidente en suelo estadounidense demostró que el riesgo químico no era exclusivo de países en desarrollo y catalizó la aprobación histórica del Título III de SARA (EPCRA), creando los Comités Locales de Planificación de Emergencias (LEPC) y el derecho de las comunidades a saber qué sustancias químicas se manejan en sus vecindarios."
        ],
        "puntosClave": [
            "Demora inaceptable en la activación de alarmas públicas de emergencia ante fugas tóxicas.",
            "Reacciones exotérmicas fuera de control por sobrellenado y falla en la refrigeración de tanques de reacción.",
            "Necesidad de sistemas de tratamiento de vapores de emergencia (lavadores de gases y quemadores) en serie con discos de ruptura.",
            "Promulgación de la Ley EPCRA (Emergency Planning and Community Right-to-Know Act) y transparencia pública obligatoria."
        ],
        "pregunta": "¿Cuenta su instalación con procedimientos automáticos de notificación comunitaria que no dependan de la 'autorización gerencial' en una fuga tóxica?",
        "fuente": "U.S. Environmental Protection Agency (EPA Chemical Accident Investigation) & OSHA Special Task Force Report",
        "guionLargo": (
            "En febrero de 1985, apenas semanas después del desastre de Bhopal, la planta gemela de Union Carbide en Virginia Occidental "
            "sufrió una fuga de pesticidas que hospitalizó a más de 130 vecinos. Los directivos demoraron 20 minutos en hacer sonar las sirenas de alerta "
            "para no alarmar a la población, permitiendo que la nube tóxica cubriera la ciudad. Este hecho conmocionó a los Estados Unidos y "
            "dio origen a la Ley EPCRA, obligando a las industrias a transparentar sus riesgos químicos con la comunidad y a activar alarmas comunitarias inmediatas."
        ),
        "guionReel": "21 de febrero de 1985: La fuga tóxica en Union Carbide Institute. 20 minutos de silencio que intoxicaron a un pueblo. El nacimiento de la Ley EPCRA."
    },
    {
        "id": "2027-053",
        "fecha": "22 FEBRERO",
        "fechaPublicacion": "2027-02-22",
        "expediente": "#053 (2027)",
        "carpeta": "2012-02-22-tragedia-ferroviaria-once-buenos-aires-tren-sarmiento",
        "titular": "IMPACTO EN EL ANDÉN: LA TRAGEDIA DE ONCE",
        "palabraResaltada": "IMPACTO",
        "subtitulo": "Paragolpes rígido, falla de frenado en hora punta y cabalgamiento de vagones con 51 víctimas en Argentina.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · MANTENIMIENTO PREDICTIVO",
        "tipoRiesgo": "Mantenimiento Ferroviario y Protección en Fin de Vía",
        "parrafos": [
            "El 22 de febrero de 2012, a las 08:33 horas, la formación número 16 de la línea de trenes Sarmiento ingresó a la estación terminal de Once en Buenos Aires y no logró detener su marcha, impactando a 26 km/h contra el paragolpes de final de andén. Murieron 51 personas y más de 780 resultaron heridas en plena hora punta matinal.",
            "La investigación judicial y pericial demostró que el tren operaba con graves deficiencias de mantenimiento crónico: compresores de aire defectuosos, zapatas de freno de madera no reglamentarias y un sistema de paragolpes hidráulico en la estación que estaba anulado y rígido, absorbiendo cero energía del impacto. Esto causó que el segundo vagón se incrustara casi siete metros dentro del primero (cabalgamiento estructural).",
            "La tragedia de Once marcó un antes y un después en el transporte argentino: conllevó condenas penales históricas por corrupción y negligencia a directivos y funcionarios, la renovación total de la flota ferroviaria, la instalación obligatoria de frenado automático (sistema ATS) y la modernización de paragolpes con absorción cinética deformable."
        ],
        "puntosClave": [
            "Falta de mantenimiento predictivo y uso de repuestos caseros en sistemas críticos de frenado por aire comprimido.",
            "Inoperancia de los sistemas de amortiguación de impacto en toperas y paragolpes de fin de vía.",
            "Colapso estructural y fenómeno de 'telescopaje' o cabalgamiento por falta de diseño antiescalamiento en acoples.",
            "Obligatoriedad de implementar sistemas de frenado automático de trenes (ATS) ante exceso de velocidad terminal."
        ],
        "pregunta": "¿Están los sistemas de parada de emergencia y finales de carrera de sus puentes grúa o equipos móviles funcionando con amortiguación real comprobada?",
        "fuente": "Tribunal Oral en lo Criminal Federal N° 2 de Buenos Aires (Sentencia Causa Once) & Peritajes Técnicos Ferroviarios",
        "guionLargo": (
            "El 22 de febrero de 2012, un tren cargado de pasajeros no pudo frenar al entrar a la estación de Once en Buenos Aires e impactó "
            "contra la topera de final de andén a 26 km/h. Murieron 51 personas y casi 800 resultaron heridas. El tren tenía compresores de freno dañados "
            "por falta de inversión y el paragolpes de la estación estaba trabado, sin disipar energía. El segundo vagón se incrustó en el primero. "
            "La tragedia de Once expuso que recortar presupuesto en mantenimiento crítico de frenos no es ahorro, sino un homicidio por negligencia."
        ),
        "guionReel": "22 de febrero de 2012: La tragedia de Once en Buenos Aires. 51 muertos por frenos deteriorados y falta de mantenimiento. La lección del sistema ATS."
    },
    {
        "id": "2027-054",
        "fecha": "23 FEBRERO",
        "fechaPublicacion": "2027-02-23",
        "expediente": "#054 (2027)",
        "carpeta": "1991-02-23-incendio-rascacielos-one-meridian-plaza-filadelfia",
        "titular": "PRESIÓN CERO: EL INCENDIO DE ONE MERIDIAN PLAZA",
        "palabraResaltada": "PRESIÓN",
        "subtitulo": "Válvulas reguladoras de presión mal calibradas, falta de agua para mangueras y 19 horas de fuego en Filadelfia.",
        "etiquetaImagen": "REDES CONTRA INCENDIOS · NFPA 14",
        "tipoRiesgo": "Combate de Incendios en Altura e Hidráulica de Edificios",
        "parrafos": [
            "El 23 de febrero de 1991, en Filadelfia, un incendio originado por trapos empapados en aceite de linaza en el piso 22 del rascacielos One Meridian Plaza ardió descontroladamente durante más de 19 horas, devorando 8 plantas y costando la vida a tres bomberos que quedaron atrapados y sin aire.",
            "Al intentar combatir el fuego, los bomberos conectaron sus mangueras a las columnas húmedas de la red vertical (standpipe), pero descubrieron con horror que la presión de agua era prácticamente nula. Las válvulas reductoras de presión (PRV) de cada piso habían sido calibradas de fábrica por técnicos incompetentes a valores tan bajos que impedían alimentar los pitones de ataque.",
            "El incendio solo se detuvo cuando las llamas alcanzaron el piso 30, el cual contaba con rociadores automáticos instalados recientemente. La tragedia impulsó la revisión de la norma NFPA 14, exigiendo pruebas de flujo real y calibración con manómetros in situ de todas las válvulas PRV en rascacielos, así como la obligatoriedad de rociadores en edificios en altura."
        ],
        "puntosClave": [
            "Calibración incorrecta de válvulas reguladoras de presión (PRV) en columnas de incendios que inutilizan mangueras.",
            "Autoignición de trapos con aceites vegetales dejados sin desechar en recipientes metálicos herméticos de seguridad.",
            "Efectividad indiscutible de los rociadores automáticos, que detuvieron el fuego al llegar al primer piso protegido.",
            "Protocolos rigurosos de pruebas hidrostáticas y de flujo dinámico con bombas principales en redes edilicias de emergencia."
        ],
        "pregunta": "¿Se prueban sus tomas de mangueras contra incendios con flujo y presión real o solo se verifican visualmente en una inspección estática?",
        "fuente": "U.S. Fire Administration (USFA Technical Report TR-049, One Meridian Plaza Fire) & NFPA 14",
        "guionLargo": (
            "El 23 de febrero de 1991, en Filadelfia, el rascacielos One Meridian Plaza se convirtió en una trampa de fuego de 19 horas que costó la vida "
            "a tres bomberos. Al conectar las mangueras en el piso 22, no salía agua: las válvulas reductoras de presión habían sido mal graduadas "
            "de fábrica, dejándolos indefensos ante el fuego. El incendio solo se detuvo cuando topó con el primer piso equipado con rociadores automáticos. "
            "La lección de ingeniería hidráulica fue contundente: todo sistema de extinción debe probarse con flujo y presión dinámica real, jamás sobre el papel."
        ),
        "guionReel": "23 de febrero de 1991: El incendio de One Meridian Plaza. Válvulas de agua sin presión que costaron la vida a 3 bomberos. La lección de la NFPA 14."
    },
    {
        "id": "2027-055",
        "fecha": "24 FEBRERO",
        "fechaPublicacion": "2027-02-24",
        "expediente": "#055 (2027)",
        "carpeta": "1989-02-24-descompresion-vuelo-united-airlines-811-boeing-747",
        "titular": "BRECHA EN EL PACÍFICO: EL VUELO UNITED AIRLINES 811",
        "palabraResaltada": "BRECHA",
        "subtitulo": "Apertura súbita de compuerta de carga delantera, descompresión explosiva y rediseño de pestillos en Boeing 747.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · FATIGA ESTRUCTURAL",
        "tipoRiesgo": "Integridad de Cabina Presurizada y Diseño Mecánico de Cierre",
        "parrafos": [
            "El 24 de febrero de 1989, el vuelo 811 de United Airlines, un Boeing 747-122 con 355 personas a bordo, despegó de Honolulu rumbo a Auckland. Al alcanzar los 23.000 pies de altura, la compuerta de carga delantera derecha se desprendió violentamente en pleno vuelo, provocando una descompresión explosiva que arrancó varias filas de asientos, eyectando al vacío a 9 pasajeros.",
            "A pesar de los severos daños estructurales en fuselaje y la falla de dos motores por ingestión de restos, los pilotos lograron regresar y aterrizar de emergencia milagrosamente en Honolulu. La investigación inicial culpó indebidamente al personal de tierra, pero el hallazgo de la compuerta en el fondo del océano demostró un cortocircuito eléctrico que accionó el motor de pestillos de aluminio débiles, los cuales se doblaron por presión interna.",
            "La NTSB forzó a Boeing a reemplazar todos los pestillos de aluminio por acero macizo de alta resistencia en las compuertas de carga de apertura hacia afuera, e impuso sistemas de bloqueo mecánico redundante que impiden físicamente que los pestillos se muevan si el avión está presurizado."
        ],
        "puntosClave": [
            "Uso de materiales mecánicos insuficientes (pestillos de aluminio) sometidos a sobrepresión de cabina.",
            "Vulnerabilidad de cableados eléctricos que pueden activar actuadores de apertura por cortocircuito fortuito.",
            "Diseño inherentemente seguro de puertas: preferir puertas tipo tapón (plug doors) que se sellan por la propia presión interna.",
            "Reemplazo obligatorio por pestillos de acero forjado y microinterruptores de confirmación física de bloqueo visual."
        ],
        "pregunta": "¿Tienen sus recipientes o compuertas a presión enclavamientos mecánicos directos que impidan físicamente la apertura mientras exista presión interna residual?",
        "fuente": "National Transportation Safety Board (NTSB Aircraft Accident Report AAR-92-02, United 811)",
        "guionLargo": (
            "El 24 de febrero de 1989, un Boeing 747 de United Airlines sufrió una descompresión explosiva sobre el océano Pacífico cuando su compuerta "
            "de carga delantera se abrió en pleno ascenso, arrancando asientos y costando la vida a nueve pasajeros. La causa no fue error humano, "
            "sino una falla de diseño: pestillos de aluminio débiles y un cable pelado que activó el motor de apertura en pleno vuelo. "
            "Boeing fue obligada a cambiar los pestillos por acero de alta resistencia y bloqueos mecánicos a prueba de fallos. La ingeniería jamás debe confiar en un solo circuito eléctrico para contener presión mortal."
        ),
        "guionReel": "24 de febrero de 1989: El vuelo United 811 sobre el Pacífico. Una puerta de carga que se abrió a 7.000 metros de altura. La lección de los enclavamientos mecánicos."
    },
    {
        "id": "2027-056",
        "fecha": "25 FEBRERO",
        "fechaPublicacion": "2027-02-25",
        "expediente": "#056 (2027)",
        "carpeta": "1991-02-25-error-software-sistema-patriot-dharan-truncamiento",
        "titular": "EL SEGUNDO PERDIDO: LA FALLA DEL MISIL PATRIOT EN DHARAN",
        "palabraResaltada": "PERDIDO",
        "subtitulo": "Truncamiento de punto flotante de 24 bits, desvío de reloj de 0.34 segundos y 28 soldados muertos en Arabia Saudita.",
        "etiquetaImagen": "INGENIERÍA DE SOFTWARE · SISTEMAS CRÍTICOS",
        "tipoRiesgo": "Software de Seguridad Crítica y Acumulación de Error",
        "parrafos": [
            "El 25 de febrero de 1991, durante la Guerra del Golfo, una batería de misiles antiaéreos Patriot del ejército estadounidense en Dharan, Arabia Saudita, no logró rastrear ni interceptar un misil Scud enemigo entrante. El misil impactó directamente contra un cuartel militar, cobrando la vida de 28 soldados e hiriendo a cerca de un centenar.",
            "La Oficina de Contabilidad General (GAO) descubrió que la causa fue un error de software en la conversión de tiempo: el reloj interno calculaba el tiempo en décimas de segundo usando un registro de coma flotante de 24 bits. El número 1/10 tiene una expansión binaria infinita; al truncarse a 24 bits, se perdía una fracción infinitesimal de segundo en cada ciclo.",
            "La batería había permanecido encendida de forma continua durante más de 100 horas. Tras ese tiempo acumulado, el reloj del sistema se desfasó en 0.34 segundos. A la velocidad de Mach 5 del misil entrante, 0.34 segundos significaron un error de más de 680 metros en la ventana de cálculo del radar, haciendo que el sistema 'mirara' hacia una porción de cielo vacía y considerara al blanco como una señal falsa.",
            "Este siniestro es el ejemplo por excelencia en ingeniería de software crítico: demostró que los sistemas diseñados para operar de forma intermitente acumulan desviaciones catastróficas cuando se usan en régimen continuo sin reiniciar o corregir la aritmética de redondeo."
        ],
        "puntosClave": [
            "Acumulación progresiva de errores infinitesimales de truncamiento numérico en bucles de tiempo prolongados.",
            "Uso continuo de un sistema diseñado originalmente para operar pocas horas y apagarse.",
            "Falta de coherencia en el código: se corrigió la subrutina de conversión de tiempo en algunas partes del programa, pero no en todas.",
            "Obligatoriedad de pruebas de estrés temporal y auditorías de aritmética de punto flotante en sistemas embebidos de seguridad."
        ],
        "pregunta": "¿Se verifican en sus sistemas de control automático (PLC o SCADA) los posibles desbordamientos o desvíos de tiempo tras meses de operación ininterrumpida?",
        "fuente": "U.S. General Accounting Office (GAO Report IMTEC-92-26, Patriot Missile Software Problem)",
        "guionLargo": (
            "El 25 de febrero de 1991, en Arabia Saudita, una batería de misiles Patriot no interceptó un proyectil Scud entrante, causando 28 muertes en un cuartel. "
            "El misil no falló por hardware, sino por un error microscópico de software: al convertir décimas de segundo a números binarios de 24 bits, "
            "el sistema recortaba decimales. Al operar más de 100 horas sin reiniciarse, el error sumó apenas un tercio de segundo, suficiente para que el radar "
            "buscara el misil 600 metros lejos de su posición real. La ingeniería de software de seguridad nos enseña que hasta la más mínima imprecisión matemática "
            "puede costar vidas si no se prueba para condiciones extremas de uso continuo."
        ),
        "guionReel": "25 de febrero de 1991: El error de software del misil Patriot. 0.34 segundos de desvío matemático que costaron 28 vidas. Lecciones de sistemas críticos."
    },
    {
        "id": "2027-057",
        "fecha": "26 FEBRERO",
        "fechaPublicacion": "2027-02-26",
        "expediente": "#057 (2027)",
        "carpeta": "1972-02-26-ruptura-presa-lodos-buffalo-creek-west-virginia",
        "titular": "EL TSUNAMI NEGRO: EL COLAPSO DE BUFFALO CREEK",
        "palabraResaltada": "TSUNAMI",
        "subtitulo": "Presa de relaves construida con escombros de carbón, falta de aliviadero y 125 muertos en Virginia Occidental.",
        "etiquetaImagen": "GESTIÓN DE RELAVES · INGENIERÍA DE PRESAS",
        "tipoRiesgo": "Seguridad de Presas Mineras e Impacto Social",
        "parrafos": [
            "El 26 de febrero de 1972, en el valle de Buffalo Creek, Virginia Occidental, la presa de relaves mineros N.° 3 de la Pittston Coal Company colapsó tras intensas lluvias invernales. Más de 500.000 metros cúbicos de agua negra y lodos densos de carbón formaron una ola de más de seis metros de altura que arrasó 16 comunidades a lo largo de 24 kilómetros, matando a 125 personas y dejando a 4.000 sin hogar.",
            "La presa era una estructura precaria construida enteramente con estériles y desechos de carbón sin compactar, cimentada directamente sobre los lodos blandos y no consolidados de una balsa previa. Carecía totalmente de aliviadero de emergencia de hormigón; cuando el agua subió, simplemente sobrepasó la corona erosionando la estructura en minutos.",
            "El desastre impulsó la Ley Federal de Seguridad de Presas en EE. UU., forzó la creación de regulaciones estrictas de la MSHA para depósitos de residuos mineros y sentó un precedente histórico en litigios por daños psicológicos y trauma comunitario contra negligencias corporativas sistemáticas."
        ],
        "puntosClave": [
            "Uso irresponsable de escombros de extracción de carbón como material de dique sin ingeniería ni compactación.",
            "Ausencia absoluta de aliviaderos de emergencia capaces de desaguar crecidas fluviales extraordinarias.",
            "Cimentación de presas sobre capas de relaves blandos y saturados con riesgo de colapso de base.",
            "Inspección geotécnica independiente obligatoria y planes de acción ante emergencias (PAE) para comunidades aguas abajo."
        ],
        "pregunta": "¿Cuenta la presa de relaves o balsa de decantación de su empresa con aliviaderos de emergencia libres de obstrucción para soportar crecidas máximas?",
        "fuente": "U.S. Department of the Interior Buffalo Creek Task Force & West Virginia Ad Hoc Commission Report (1972)",
        "guionLargo": (
            "El 26 de febrero de 1972, en Virginia Occidental, la presa de desechos de carbón de Buffalo Creek colapsó tras fuertes lluvias, "
            "liberando una ola de lodo negro de seis metros que arrasó dieciséis pueblos y mató a 125 personas. La empresa minera había levantado "
            "el dique arrojando rocas y escombros de carbón sin compactar ni instalar un solo canal de desagüe de emergencia. El agua rebalsó "
            "y pulverizó el dique en segundos. La catástrofe de Buffalo Creek demostró que improvisar depósitos de relaves sin ingeniería geotécnica "
            "convierte las cuencas mineras en una trampa mortal para las poblaciones vecinas."
        ),
        "guionReel": "26 de febrero de 1972: El colapso de Buffalo Creek. 125 vidas sepultadas por un dique minero construido con basura de carbón. Ingeniería de presas."
    },
    {
        "id": "2027-058",
        "fecha": "27 FEBRERO",
        "fechaPublicacion": "2027-02-27",
        "expediente": "#058 (2027)",
        "carpeta": "2010-02-27-megaterremoto-tsunami-chile-27f-resistencia-industrial",
        "titular": "LA PRUEBA DEL 27F: EL GRAN TERREMOTO DE CHILE",
        "palabraResaltada": "PRUEBA",
        "subtitulo": "Sismo 8.8 Mw, parada segura de refinerías y colapso de alerta temprana de tsunamis en Biobío y Maule.",
        "etiquetaImagen": "DISEÑO SISMORRESISTENTE · RIESGOS NATECH",
        "tipoRiesgo": "Riesgo Sísmico, Paradas de Planta y Alerta de Tsunamis",
        "parrafos": [
            "El 27 de febrero de 2010, a las 03:34 horas, un megaterremoto de magnitud 8.8 Mw sacudió el centro-sur de Chile, liberando una energía descomunal a lo largo de 500 kilómetros de la zona de subducción de Nazca. El movimiento telúrico y el posterior tsunami costaron 525 vidas y causaron daños por más de 30.000 millones de dólares.",
            "En el plano industrial, el 27F fue la prueba de fuego de la norma chilena NCh433 y NCh2369 para diseño sismorresistente industrial: a pesar del sismo extremo, la refinería Biobío de ENAP y la planta petroquímica de Talcahuano activaron exitosamente sus válvulas de corte sísmico automático y paradas de emergencia seguras, evitando incendios masivos en sus unidades de proceso.",
            "Sin embargo, la tragedia expuso fallas graves de comunicación en la cadena de mando de las agencias de emergencia estatales (SHOA y ONEMI), que cancelaron indebidamente la alerta de tsunami mientras olas gigantes arrasaban los puertos de Dichato, Constitución y Talcahuano, forzando una modernización total de los sistemas de boyas DART y alerta celular SAE."
        ],
        "puntosClave": [
            "Efectividad de la norma NCh2369 en anclajes dúctiles y amortiguadores en tanques e instalaciones petroquímicas.",
            "Activación exitosa de sistemas instrumentados de seguridad (SIS) con disparo automático por acelerómetros sísmicos.",
            "Falla institucional crítica en la comunicación de alerta de tsunami hacia poblaciones costeras.",
            "Principio de auto-evacuación inmediata: ante un sismo que dificulte mantenerse en pie en zona costera, retirarse hacia zonas altas sin esperar sirenas."
        ],
        "pregunta": "¿Tienen sus unidades de hidrocarburos o productos químicos sistemas de corte automático vinculados a acelerógrafos para aislar inventarios durante un sismo?",
        "fuente": "Centro Sismológico Nacional (CSN Universidad de Chile) & EERI Special Earthquake Report 27F",
        "guionLargo": (
            "El 27 de febrero de 2010, un terremoto de magnitud 8.8 sacudió a Chile, seguido de un violento tsunami en las costas del sur. "
            "En el sector industrial, la aplicación estricta de normas sismorresistentes y válvulas de corte automático en las refinerías evitó fugas "
            "e incendios catastróficos en plantas petroquímicas. Pero la demora y confusión en la alerta del tsunami demostró que la tecnología "
            "no sirve si la comunicación de emergencia falla. La gran lección del 27F es el auto-cuidado: si un sismo no te permite mantenerte en pie "
            "en la costa, evacúa de inmediato hacia zonas altas sin dudar."
        ),
        "guionReel": "27 de febrero de 2010: El terremoto y tsunami del 27F en Chile. La ingeniería que salvó refinerías y la lección de la alerta de tsunami."
    },
    {
        "id": "2027-059",
        "fecha": "28 FEBRERO",
        "fechaPublicacion": "2027-02-28",
        "expediente": "#059 (2027)",
        "carpeta": "1975-02-28-accidente-metro-moorgate-londres-sistema-frenado",
        "titular": "TÚNEL SIN FRENO: EL ACCIDENTE DEL METRO DE MOORGATE",
        "palabraResaltada": "TÚNEL",
        "subtitulo": "Entrada a alta velocidad a vía muerta, choque contra muro ciego y creación del dispositivo Moorgate Control.",
        "etiquetaImagen": "SEGURIDAD EN TRANSPORTE SUBTERRÁNEO · FERROCARRILES",
        "tipoRiesgo": "Frenado Automático en Vías Ciegas y Factores Fisiológicos",
        "parrafos": [
            "El 28 de febrero de 1975, a las 08:46 de la mañana, un tren subterráneo de la Northern City Line de Londres entró a gran velocidad a la estación terminal de Moorgate. En lugar de frenar al llegar al andén, el convoy continuó acelerando a casi 60 km/h, atravesó el tope final de vía y se incrustó violentamente contra el muro ciego del túnel de hormigón.",
            "El impacto compactó los tres primeros vagones en un espacio de apenas 20 metros dentro del tubo oscuro, cobrando la vida de 43 personas (incluido el conductor) y dejando a 74 heridos graves en el peor desastre de la historia del metro londinense.",
            "La investigación descartó fallas mecánicas en los frenos; el conductor permaneció erguido con la mano en el mando sin aplicar el freno ni cubrirse el rostro, en un estado de incapacitación súbita o distracción inexplicable. Como consecuencia directa, el metro de Londres implementó el circuito de seguridad 'Moorgate Control' (TOC), que aplica automáticamente los frenos de emergencia si un tren entra a una estación terminal con velocidad excesiva, independientemente de la acción del maquinista."
        ],
        "puntosClave": [
            "Peligro letal de confiar exclusivamente en la intervención humana en aproximaciones a finales de vía ciegos.",
            "Incapacidad de los paragolpes tradicionales para absorber la energía cinética de un tren a plena velocidad.",
            "Instalación de sensores de velocidad de vía fija que activan el frenado de emergencia ('Moorgate Control').",
            "Diseño de cabinas y acoples con deformación programada para evitar el acuñamiento y aplastamiento de vagones."
        ],
        "pregunta": "¿Cuenta la maquinaria crítica de su planta con paradas automáticas redundantes e independientes si el operador sufre una descompensación física repentina?",
        "fuente": "Department of the Environment Railway Inspectorate (Report on the Moorgate Tube Crash, Lt. Col. I.K.A. McNaughton, 1976)",
        "guionLargo": (
            "El 28 de febrero de 1975, un tren del metro de Londres entró a toda velocidad a la estación terminal de Moorgate y se estrelló "
            "directamente contra el muro de concreto del final del túnel. Murieron 43 personas y los primeros vagones se compactaron como un acordeón. "
            "El conductor nunca intentó frenar, probablemente por un desmayo repentino o bloqueo mental. De este terrible siniestro nació "
            "el sistema 'Moorgate Control', una tecnología que mide la velocidad del tren al entrar a una estación terminal y acciona los frenos "
            "de emergencia automáticamente si el operador no reduce la marcha. La seguridad nunca debe depender de una sola persona."
        ),
        "guionReel": "28 de febrero de 1975: La tragedia del metro de Moorgate en Londres. 43 muertos al chocar contra un muro ciego. El invento del frenado Moorgate Control."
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
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes de Febrero en {SRC_DEV_INDEX_PATH}...")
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
    old_badge_text = "31 expedientes (Enero 100% completo)"
    new_badge_text = "59 expedientes (Enero y Febrero 100% completos)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Mes de Enero 100% investigado (31 expedientes)"
    new_modal_badge_text = "Enero y Febrero 100% investigados (59 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente con 59 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR MAESTRO EDICIÓN 2027: MES DE FEBRERO COMPLETO")
    print(f"   28 DÍAS (CASOS #032 AL #059) CON SÍNTESIS Y COMPILACIÓN ÚNICA")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []
    total_casos = len(FEBRERO_2027_DATA)

    for idx, h in enumerate(FEBRERO_2027_DATA, 1):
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
    print("\n🚀 Iniciando despliegue de Febrero 2027 a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_febrero.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Mes de Febrero 2027 completo (#032 a #059) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡MES DE FEBRERO 2027 COMPLETADO AL 100%! (Expedientes #032 al #059 en producción)\n")

if __name__ == "__main__":
    main()
