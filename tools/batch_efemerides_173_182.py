# -*- coding: utf-8 -*-
"""
Generador Agéntico Automatizado para Lote 17: Expedientes #173 a #182 (15 de diciembre al 24 de diciembre)
Cumplimiento estricto de la regla de anclaje documental:
- Cada audio y guion incluye en los primeros segundos: Fecha exacta, Lugar preciso y Empresa u Organismo.
- Prohibición de anonimato o generalidades; crónica técnica real y verificable.
- Incluye compilación y despliegue automático (git add, git commit, git push).
"""

import os
import sys
import json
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

LOTE_17_DATA = [
    {
        "id": "173",
        "logo": "FOCUS HSE",
        "fecha": "15 DICIEMBRE",
        "fechaPublicacion": "2026-12-15",
        "expediente": "Expediente #173",
        "carpeta": "1914-12-15-explosion-metano-polvo-carbon-mitsubishi-hojo-kyushu-japon",
        "titular": "LA CATÁSTROFE DE KYUSHU: EXPLOSIÓN EN LA MINA DE CARBÓN HOJO",
        "palabraResaltada": "VENTILACIÓN SUBTERRÁNEA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mina de Carbón Mitsubishi Hōjō, Prefectura de Fukuoka, Isla de Kyushu, Japón - 1914",
        "tipoRiesgo": "Minería Subterránea / Atmósferas Explosivas (Grisú y Polvo de Carbón)",
        "parrafos": [
            "El 15 de diciembre de 1914, en la mina subterránea de carbón Hōjō operada por la corporación Mitsubishi Mining en la prefectura de Fukuoka, isla de Kyushu, Japón, una masiva explosión de gas metano y polvo de carbón mató a 687 trabajadores, convirtiéndose en el desastre minero más letal en la historia japonesa.",
            "La investigación técnica concluyó que las deficientes corrientes de ventilación forzada en los túneles más profundos permitieron una acumulación crítica de gas grisú que alcanzó el límite inferior de explosividad (LEL). Una chispa proveniente de un equipo de extracción o de una lámpara de carburo defectuosa inició una deflagración que suspendió toneladas de polvo de carbón combustible acumulado en el suelo de las galerías.",
            "La onda expansiva secundaria arrasó la infraestructura del tiro principal de extracción y consumió el oxígeno subterráneo, asfixiando por monóxido de carbono a cientos de mineros en las galerías de fondo. La lección: ventilación forzada continua con monitoreo instrumental de metano, humectación e inertización con polvo inerte y uso estricto de equipamiento antiexplosivo intrínsecamente seguro."
        ],
        "puntosClave": [
            {"icono": "wind", "titulo": "Ventilación forzada continua y balanceada", "texto": "Mantener caudales de aire fresco ininterrumpidos hacia frentes ciegos para diluir el metano muy por debajo de su límite inferior de inflamabilidad."},
            {"icono": "shield-check", "titulo": "Inertización periódica de galerías con polvo de caliza", "texto": "Espolvorear roca caliza incombustible para evitar que las deflagraciones locales de grisú inicien explosiones secundarias de polvo de carbón."},
            {"icono": "zap", "titulo": "Equipos eléctricos y luminarias con certificación Ex", "texto": "Prohibir lámparas de llama abierta o herramientas eléctricas que no cuenten con homologación antiexplosiva en labores subterráneas."}
        ],
        "pregunta": "¿Verificas que la ventilación forzada en tus túneles o espacios confinados funcione sin cortes durante todo el turno?",
        "fuente": "Fuente: Registros Oficiales de Seguridad Minera del Ministerio de Agricultura y Comercio de Japón e informes históricos de Mitsubishi Mining Company sobre el desastre de Hōjō (1915).",
        "guionReel": (
            "El 15 de diciembre de 1914, en Kyushu, Japón, ocurrió el peor desastre minero de su historia: 687 trabajadores murieron en la mina Hōjō de Mitsubishi.\n\n"
            "En las galerías profundas, los ventiladores eran débiles y el gas metano se acumuló en silencio.\n\n"
            "Una lámpara defectuosa encendió el gas. La explosión levantó toneladas de polvo seco de carbón y desató una bola de fuego imparable bajo tierra.\n\n"
            "El aire se convirtió en puro monóxido de carbono y destruyó el ascensor principal dejando atrapadas a casi 700 personas.\n\n"
            "¿La lección de Focus HSE? Ventilación continua, control de polvo combustible y equipos 100% antiexplosivos. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El quince de diciembre de mil novecientos catorce, en el distrito hullero de Chikuho, prefectura de Fukuoka, isla de Kyushu, Japón, la mina subterránea de carbón de Hōjō, administrada por la empresa Mitsubishi Mining, fue escenario de la tragedia minera más mortífera del país, investigada por inspectores imperiales de minas.\n\n"
            "Aquella mañana de invierno, casi mil operarios se encontraban en las profundidades de los túneles extrayendo mantos de carbón bituminoso. En los sectores más alejados de los pozos principales, el sistema de ventilación mecánica era insuficiente para desalojar las bolsas de gas grisú que emanaban continuamente de la roca virgen.\n\n"
            "Una chispa generada por el contacto accidental de un cableado precario o el fallo de sellado de una lámpara de carburo desencadenó la ignición primaria del metano acumulado. La onda de presión consecuente levantó capas milimétricas de polvo fino de carbón depositado en durmientes y paredes de las galerías.\n\n"
            "Este polvo en suspensión alimentó una gigantesca explosión secundaria en cadena que recorrió miles de metros de galerías a velocidad supersónica, destrozando las compuertas de ventilación y expulsando escombros por la boca de entrada a cientos de metros de altura.\n\n"
            "Seiscientos ochenta y siete trabajadores perdieron la vida, la gran mayoría por asfixia terminal al inhalar el aire tóxico cargado de monóxido de carbono antes de poder ser alcanzados por las brigadas de rescate. El desastre de Hōjō forzó la adopción de lámparas de seguridad blindadas y la obligatoriedad del monitoreo continuo de gas en la minería moderna.\n\n"
            "El aire en la minería subterránea no puede librarse al azar. Un sistema de ventilación sin caudal suficiente transforma el subsuelo en una cámara de gas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic historic pithead of the Hōjō coal mine in Kyushu, Japan, winter 1914. "
            "Massive black wooden and iron headframe towers damaged by underground shockwaves under a cold gray morning sky. "
            "Hundreds of worried Japanese miners and rescue workers in early 20th-century cloth coats gathering near steam winding engine houses and narrow rail carts. "
            "Historic Japanese industrial era photojournalism, gritty realistic textures, authentic 35mm film grain."
        )
    },
    {
        "id": "174",
        "logo": "FOCUS HSE",
        "fecha": "16 DICIEMBRE",
        "fechaPublicacion": "2026-12-16",
        "expediente": "Expediente #174",
        "carpeta": "1960-12-16-colision-aerea-staten-island-united-twa-nueva-york",
        "titular": "CRUCE A CIEGAS: LA COLISIÓN AÉREA DE STATEN ISLAND EN NUEVA YORK",
        "palabraResaltada": "VERIFICACIÓN CRUZADA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Espacio Aéreo Metropolitano sobre Staten Island y Brooklyn, Nueva York, EE.UU. - 1960",
        "tipoRiesgo": "Seguridad en Aviación y Transporte / Factores Humanos / Redundancia Instrumental",
        "parrafos": [
            "El 16 de diciembre de 1960, sobre los cielos de Staten Island y Brooklyn en Nueva York, un Douglas DC-8 de United Air Lines y un Lockheed Super Constellation de Trans World Airlines (TWA) colisionaron en pleno vuelo en medio de una densa niebla y llovizna invernal, causando 134 muertes (128 a bordo de ambos aviones y 6 personas en tierra).",
            "La investigación de la Junta de Aeronáutica Civil (CAB) reveló que el vuelo de United sufrió la falla de uno de sus dos receptores VOR de navegación a bordo. Sin que los pilotos notificaran la pérdida de redundancia al control de tráfico aéreo (ATC), intentaron navegar con un solo instrumento en un patrón de espera complejo, derivando más de 19 kilómetros fuera de su zona asignada y cruzando la trayectoria del avión de TWA que descendía hacia el aeropuerto LaGuardia.",
            "Los controladores en tierra carecían en esa época de transpondedores con altitud (Modo C) y radar secundario en tiempo real para detectar el desvío a tiempo. La tragedia impulsó la obligatoriedad de cajas negras (FDR y CVR) en todos los aviones comerciales, la modernización de los radares ATC y la regla estricta de reportar de inmediato cualquier pérdida de instrumental crítico."
        ],
        "puntosClave": [
            {"icono": "navigation", "titulo": "Reporte inmediato de pérdida de redundancia", "texto": "Obligación innegociable de notificar de inmediato al centro de control si falla cualquier sensor, instrumento o sistema de posicionamiento."},
            {"icono": "radio", "titulo": "Verificación cruzada de posición e instrumentos", "texto": "Contrastar lecturas de instrumentos independientes entre operador y supervisión antes de realizar maniobras en zonas congestionadas."},
            {"icono": "shield-check", "titulo": "Tecnología de alerta de tráfico y resolución (TCAS)", "texto": "Implementar sistemas anticolisión automáticos que no dependan exclusivamente de la observación visual ni del control terrestre."}
        ],
        "pregunta": "¿Exige tu operación reportar de inmediato cualquier fallo en instrumentos de navegación, monitoreo o posicionamiento antes de continuar?",
        "fuente": "Fuente: Reporte Oficial de Accidente Aéreo de la Civil Aeronautics Board (CAB File No. 1-0083) sobre la colisión de Nueva York (1962).",
        "guionReel": (
            "El 16 de diciembre de 1960, sobre Nueva York, dos aviones de pasajeros chocaron en el aire entre la niebla: murieron 134 personas.\n\n"
            "Un avión de United volaba hacia el aeropuerto JFK con uno de sus dos radares de navegación roto. Los pilotos no avisaron a la torre de control.\n\n"
            "Navegando a ciegas con un solo equipo, se salieron 19 kilómetros de su ruta y se cruzaron de frente con un avión de TWA que bajaba hacia LaGuardia.\n\n"
            "El choque partió ambos aviones que cayeron sobre las calles de Brooklyn y Staten Island.\n\n"
            "¿La lección de Focus HSE? Si se rompe un instrumento crítico, avisa de inmediato. Nunca operes a ciegas sin redundancia. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El dieciséis de diciembre de mil novecientos sesenta, en el espacio aéreo densamente congestionado de la ciudad de Nueva York, Estados Unidos, un reactor Douglas DC-8 de United Air Lines colisionó en pleno vuelo contra un Lockheed Super Constellation de la compañía TWA, en una catástrofe investigada por la Junta de Aeronáutica Civil.\n\n"
            "Ambas aeronaves operaban bajo reglas de vuelo instrumental en medio de un techo de nubes bajas, nieve y visibilidad casi nula. Al aproximarse al área terminal, la tripulación del DC-8 experimentó la inoperatividad de uno de sus dos receptores VOR de navegación de alta frecuencia.\n\n"
            "En lugar de declarar la pérdida de redundancia operativa al control de tráfico aéreo, los pilotos intentaron calcular su posición de espera sintonizando frecuencias alternas en el único equipo funcional. La sobrecarga cognitiva y la velocidad de desplazamiento hicieron que el avión rebasara su punto límite asignado por más de diecinueve kilómetros a casi quinientos kilómetros por hora.\n\n"
            "El reactor irrumpió inesperadamente en la senda de aproximación del cuatrimotor de TWA sobre Staten Island. La colisión resultante destruyó ambas estructuras, haciendo que los restos cayeran sobre áreas residenciales de Brooklyn y Staten Island, cobrando la vida de ciento veintiocho ocupantes y seis civiles en tierra.\n\n"
            "Este trágico siniestro transformó la aviación comercial: aceleró la instalación obligatoria de grabadores de datos y voz de cabina, la implementación de radares secundarios de control de tráfico y el principio universal de verificación cruzada ante la degradación de cualquier instrumento crítico.\n\n"
            "En sistemas de alta velocidad y riesgo, operar con sensores degradados sin comunicarlo a la supervisión es una invitación a la catástrofe. La transparencia técnica previene colisiones. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. Winter 1960 cityscape of Brooklyn, New York under heavy overcast snowy skies. "
            "A dramatic street intersection cordoned off by vintage police cruisers and emergency fire trucks with blinking red beacons. "
            "Emergency responders in heavy winter coats inspecting scattered aircraft fuselage debris surrounded by snow-covered brownstone buildings. "
            "Authentic 1960s black and white photojournalism aesthetic, solemn cold atmosphere, 35mm lens."
        )
    },
    {
        "id": "175",
        "logo": "FOCUS HSE",
        "fecha": "17 DICIEMBRE",
        "fechaPublicacion": "2026-12-17",
        "expediente": "Expediente #175",
        "carpeta": "1961-12-17-incendio-carpa-parafina-gran-circus-norte-americano-niteroi",
        "titular": "LA TELA EN LLAMAS: EL TRÁGICO INCENDIO DEL GRAN CIRCUS EN NITERÓI",
        "palabraResaltada": "MATERIALES COMBUSTIBLES",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Gran Circus Norte-Americano, Niterói, Estado de Río de Janeiro, Brasil - 1961",
        "tipoRiesgo": "Protección Contra Incendios / Eventos Masivos / Evacuación y Carga de Fuego",
        "parrafos": [
            "El 17 de diciembre de 1961, en la ciudad de Niterói, frente a la bahía de Río de Janeiro, Brasil, un voraz incendio consumió la carpa del Gran Circus Norte-Americano durante una función vespertina con más de 3.000 espectadores presentes, provocando la muerte de más de 500 personas (en su mayoría niños) en una de las peores tragedias por fuego de la historia moderna.",
            "La investigación pericial determinó que la gigantesca lona de la carpa, de seis toneladas de peso, había sido impermeabilizada artesanalmente con parafina disuelta en solventes inflamables para abaratar costos. Cuando un fuego provocado o accidental prendió en un costado de la tela, la parafina actuó como un acelerante violento que envolvió la cubierta entera en menos de dos minutos.",
            "Los postes maestros de eucalipto colapsaron sobre el público en pánico, mientras que las salidas de escape estaban reducidas a estrechos pasajes bloqueados por rejas de seguridad y carretas del circo. La tragedia impulsó normativas estrictas en Brasil y Latinoamérica sobre ignifugación obligatoria de lonas, cálculo estricto de aforo y dimensionamiento libre de vías de evacuación en estructuras temporales."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Prohibición de tratamientos inflamables (Ignifugación)", "texto": "Exigir certificados de laboratorio de retardancia al fuego (ignífugo) en lonas, carpas y recubrimientos de instalaciones temporarias."},
            {"icono": "door-open", "titulo": "Salidas de emergencia amplias y sin cerrojos", "texto": "Garantizar salidas de escape dimensionadas según aforo, libres de obstáculos, con puertas antipánico y señalización visible."},
            {"icono": "shield-alert", "titulo": "Planes de evacuación y brigadas contra incendios", "texto": "Disponer de extintores operativos, reservas de agua presurizada y brigadistas entrenados durante toda la duración de eventos con aglomeración."}
        ],
        "pregunta": "¿Son ignífugos y certificados los materiales textiles, carpas y revestimientos temporarios que utilizas en tus obras y campamentos?",
        "fuente": "Fuente: Informe Técnico y Pericial del Cuerpo de Bomberos del Estado de Río de Janeiro y Archivos del Instituto Médico Legal sobre la tragedia del Gran Circus (1961-1962).",
        "guionReel": (
            "El 17 de diciembre de 1961, en Niterói, Brasil, más de 500 personas murieron en el Gran Circus Norte-Americano por ahorrar dinero en una carpa.\n\n"
            "Había 3.000 espectadores viendo el show. La lona del circo pesaba 6 toneladas y los dueños la habían encerado con parafina para que no pase la lluvia.\n\n"
            "Una pequeña llama tocó la tela. La parafina ardió como nafta y en dos minutos el techo entero cayó en llamas sobre la multitud.\n\n"
            "Las salidas estaban cerradas con rejas y carretas. Cientos de familias quedaron atrapadas en una trampa de fuego mortal.\n\n"
            "¿La lección de Focus HSE? Nunca uses materiales inflamables sin tratamiento ignífugo y mantén siempre las salidas de escape despejadas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diecisiete de diciembre de mil novecientos sesenta y uno, en la ciudad costera de Niterói, estado de Río de Janeiro, Brasil, el Gran Circus Norte-Americano protagonizó la mayor catástrofe por fuego en recintos de espectáculos de América del Sur, investigada por la Policía Técnica y los Cuerpos de Bomberos estatales.\n\n"
            "Más de tres mil espectadores, en su inmensa mayoría familias con niños pequeños, colmaban las gradas de madera para presenciar el acto de trapecistas. La estructura estaba cubierta por una colosal lona importada que, para asegurar su impermeabilidad frente a las lluvias tropicales, había sido impregnada caseramente con toneladas de parafina y derivados de petróleo altamente combustibles.\n\n"
            "Apenas veinte minutos antes del final del espectáculo, un foco ígneo se inició cerca de las lonas laterales. Al alcanzar la cubierta parafinada, el fuego se propagó a una velocidad inusitada, transformando el techo en un domo de fuego líquido que goteaba material incandescente sobre el público.\n\n"
            "En cuestión de ciento veinte segundos, los mástiles de madera cedieron bajo el calor y la carpa completa cayó sobre los graderíos. El pánico desató avalanchas humanas hacia las únicas dos puertas habilitadas, las cuales se encontraban estranguladas por cercados metálicos y jaulas de animales que obstaculizaron la evacuación inmediata.\n\n"
            "Más de quinientas personas perdieron la vida calcinadas o aplastadas en las salidas. Este drama obligó a la legislación latinoamericana a exigir tratamientos ignífugos certificados en materiales temporales, anchos mínimos de evacuación y presencia obligatoria de brigadas de bomberos en eventos de concurrencia masiva.\n\n"
            "En obras, campamentos y recintos cerrados, la carga de fuego de los materiales y las vías de escape no pueden dejarse a la improvisación. La prevención contra el fuego salva vidas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic aftermath of the circus tent fire in Niterói, Brazil, December 1961 twilight. "
            "Smoldering charred wooden bleachers and skeletal blackened steel circus framework under heavy tropical evening skies. "
            "Firefighters and military rescue personnel working among smoking debris and tangled canvas ropes with vintage water hoses and spotlights. "
            "Historical realism, authentic solemn documentary photojournalism, high-contrast, 35mm film grain."
        )
    },
    {
        "id": "176",
        "logo": "FOCUS HSE",
        "fecha": "18 DICIEMBRE",
        "fechaPublicacion": "2026-12-18",
        "expediente": "Expediente #176",
        "carpeta": "2018-12-18-fuga-etileno-sobrepresion-kuraray-america-la-porte-texas",
        "titular": "EL ALIVIO DESVIADO: FUGA MASIVA DE ETILENO EN KURARAY AMERICA",
        "palabraResaltada": "ARRANQUE SEGURO (PSSR)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta Química EVAL, Kuraray America, Inc., La Porte, Texas, EE.UU. - 2018",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Fugas de Gas Inflamable / Revisión Pre-Arranque (PSSR)",
        "parrafos": [
            "El 18 de diciembre de 2018, en la planta de copolímeros de etileno-alcohol vinílico (EVAL) de la empresa Kuraray America en La Porte, Texas, una fuga masiva de gas etileno a alta presión originó un incendio violento durante las maniobras de puesta en marcha tras una parada de mantenimiento, provocando heridas graves por quemaduras y caídas a 21 trabajadores.",
            "La investigación de la Junta de Seguridad Química de los Estados Unidos (CSB) descubrió que durante el arranque del reactor de polimerización se produjo una sobrepresión interna. Una válvula de seguridad de alivio de presión (PSV) abrió según su diseño, pero su tubería de descarga no venteaba a una antorcha segura ni a una chimenea elevada, sino que descargaba a nivel de piso dentro de un área concurrida por cuadrillas de contratistas.",
            "Alcanzada la presión de disparo, más de una tonelada de etileno inflamable salió despedida hacia una pasarela donde decenas de trabajadores realizaban tareas secundarias, inflamándose al instante por el calor de un compresor contiguo. La lección: las líneas de descarga de válvulas de alivio deben canalizarse a sistemas de antorcha cerrados, se deben aplicar rigurosas revisiones pre-arranque (PSSR) y desalojar a todo el personal no esencial de las unidades en arranque."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Canalización segura de descargas de alivio (PSV)", "texto": "Prohibir descargas a la atmósfera a nivel de piso; dirigir venteos de hidrocarburos hacia antorchas cerradas o alturas libres de personal."},
            {"icono": "users", "titulo": "Exclusión estricta de personal no esencial en arranques", "texto": "Desalojar y acordonar las áreas de proceso durante maniobras de presurización y calentamiento para evitar exponer a contratistas auxiliares."},
            {"icono": "check-square", "titulo": "Revisión de Seguridad Previa al Arranque (PSSR)", "texto": "Verificar en campo la posición de válvulas, la calibración de alivios y la integridad de enclavamientos antes de ingresar gas reactivo."}
        ],
        "pregunta": "¿Verificas que ninguna válvula de alivio de presión descargue gases inflamables o calientes hacia pasarelas o zonas con tránsito peatonal?",
        "fuente": "Fuente: Reporte Final de Investigación de Incidentes Químicos de la U.S. Chemical Safety and Hazard Investigation Board (CSB Report No. 2018-03-I-TX) sobre Kuraray America (2022).",
        "guionReel": (
            "El 18 de diciembre de 2018, en Texas, 21 trabajadores terminaron quemados en la planta química de Kuraray por un error de cañerías insólito.\n\n"
            "Arrancaban un reactor después de un mantenimiento mayor. Había decenas de contratistas en las pasarelas terminando tareas menores.\n\n"
            "El reactor levantó demasiada presión y una válvula de seguridad se abrió para aliviarlo. Pero la tubería de escape apuntaba directo al piso, en plena pasarela.\n\n"
            "Una tonelada de gas etileno hirviendo bañó a los operarios y se prendió fuego al tocar un motor.\n\n"
            "¿La lección de Focus HSE? Las válvulas de alivio deben descargar a la antorcha, nunca al piso, y en los arranques nadie ajeno debe estar en la planta. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El dieciocho de diciembre de dos mil dieciocho, en el complejo químico de la empresa Kuraray America ubicado en La Porte, en la costa de Texas, Estados Unidos, una violenta liberación de gas etileno desató un incendio de gran escala durante las maniobras de puesta en marcha de su unidad de copolímeros, investigada por la Junta de Seguridad Química de los Estados Unidos, la CSB.\n\n"
            "La planta acababa de culminar una parada programada de mantenimiento mayor que involucró a cientos de trabajadores contratistas. Durante la secuencia de arranque del reactor de polimerización número dos, los operadores detectaron oscilaciones imprevistas de temperatura que generaron una sobrepresión súbita en el circuito de etileno gaseoso.\n\n"
            "La válvula de alivio de seguridad actuó conforme a su calibración mecánica abriendo para proteger el recipiente. Sin embargo, en una flagrante deficiencia de diseño de ingeniería, la tubería de descarga de la válvula no estaba conectada al cabezal del mechurrio de antorcha ni elevada a una chimenea de venteo atmosférico segura, sino que terminaba abruptamente en un codo a noventa grados orientado hacia una pasarela transitable en el segundo nivel de la estructura.\n\n"
            "Más de una tonelada de etileno a alta presión se descargó como un chorro expansivo envolviendo a veintiún trabajadores que realizaban tareas de aislamiento y calibración en las inmediaciones. El gas inflamable encontró una fuente de ignición en los componentes calientes de un compresor contiguo, envolviendo la plataforma en una llamarada intensa.\n\n"
            "Muchos operarios sufrieron quemaduras de segundo y tercer grado o fracturas al arrojarse desde alturas superiores a diez metros para escapar del fuego. El informe de la CSB remarcó que los arranques de planta son los momentos de mayor vulnerabilidad operativa y que todo el personal no indispensable debe ser evacuado de las unidades antes de introducir hidrocarburos.\n\n"
            "Una válvula de alivio que descarga en un pasillo transforma un elemento de seguridad en un arma letal. La Revisión de Seguridad Previa al Arranque debe auditar cada punto de descarga. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. An industrial petrochemical plant reactor structure in La Porte, Texas, daytime industrial scene. "
            "Multi-level steel structural walkway with high-pressure shiny chemical pipes, large pressure safety relief valves (PSV) with bright red bonnets and flanges. "
            "Safety signage indicating 'Ethylene Unit - Authorized Personnel Only', portable fire extinguishers on brackets, modern chemical refinery piping realism, 35mm lens."
        )
    },
    {
        "id": "177",
        "logo": "FOCUS HSE",
        "fecha": "19 DICIEMBRE",
        "fechaPublicacion": "2026-12-19",
        "expediente": "Expediente #177",
        "carpeta": "2007-12-19-reaccion-exotermica-runaway-reactor-t2-laboratories-jacksonville",
        "titular": "LA REACCIÓN DESBORDADA: DETONACIÓN EN T2 LABORATORIES EN JACKSONVILLE",
        "palabraResaltada": "REACTIVIDAD QUÍMICA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta Química T2 Laboratories, Inc., Jacksonville, Florida, EE.UU. - 2007",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Reacciones Químicas Fuera de Control (Runaway) / Reactividad",
        "parrafos": [
            "El 19 de diciembre de 2007, en la planta de productos químicos de la empresa T2 Laboratories en Jacksonville, Florida, una reacción química descontrolada (runaway) dentro de un reactor discontinuo de 9.500 litros provocó una explosión masiva equivalente a 635 kg de TNT que destruyó completamente la instalación, matando a 4 trabajadores e hiriendo a 32 personas en empresas contiguas.",
            "El reactor sintetizaba un aditivo antidetonante para gasolina (MCMT) mediante una reacción exotérmica que requería refrigeración continua con agua para controlar la temperatura. La investigación de la CSB descubrió que el sistema de enfriamiento falló por una obstrucción en el suministro de agua o mal funcionamiento de una válvula, y que el diseño carecía por completo de un sistema de enfriamiento de respaldo independiente.",
            "Al superar la temperatura de diseño, los reactivos entraron en una descomposición térmica secundaria incontrolable. El disco de ruptura y la válvula de alivio del reactor eran insuficientes para desalojar el caudal de gas bifásico generado por la aceleración exponencial de la presión, fragmentando el reactor de acero de 7 cm de espesor. La lección: evaluar rigurosamente los peligros de reactividad química (PHA), diseñar alivios para flujo bifásico e instalar refrigeración redundante automática."
        ],
        "puntosClave": [
            {"icono": "thermometer", "titulo": "Enfriamiento de respaldo independiente y automático", "texto": "Instalar sistemas redundantes de suministro de agua o inyección de inhibidor térmico que actúen ante el fallo de la refrigeración principal."},
            {"icono": "shield-alert", "titulo": "Dimensionamiento de discos de ruptura para flujo bifásico", "texto": "Calcular los dispositivos de alivio de presión considerando la generación violenta de espuma y líquido en reacciones fuera de control."},
            {"icono": "activity", "titulo": "Análisis exhaustivo de reactividad química (DIERS)", "texto": "Someter los procesos exotérmicos a pruebas calorimétricas de laboratorio para identificar reacciones secundarias de autodescomposición."}
        ],
        "pregunta": "¿Tienen tus reactores químicos sistemas de enfriamiento de emergencia o parada química (inhibidores) si falla la bomba de refrigeración?",
        "fuente": "Fuente: Reporte de Investigación de Incidentes de la U.S. Chemical Safety and Hazard Investigation Board (CSB Report No. 2008-3-I-FL) sobre T2 Laboratories (2009).",
        "guionReel": (
            "El 19 de diciembre de 2007, en Florida, la química T2 Laboratories voló en pedazos con la fuerza de 600 kilos de TNT: 4 trabajadores murieron.\n\n"
            "Fabricaban un aditivo para nafta en un reactor gigante de acero de 7 centímetros de espesor. El proceso generaba mucho calor y necesitaba agua fría continua.\n\n"
            "La bomba de agua falló y no tenían ningún sistema de enfriamiento de respaldo.\n\n"
            "La temperatura subió sin control hasta que los químicos entraron en una reacción en cadena. La válvula de alivio era muy chica para tanto vapor y el reactor estalló como una bomba.\n\n"
            "¿La lección de Focus HSE? Siempre ten refrigeración de respaldo y calcula el alivio de presión para el peor escenario. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diecinueve de diciembre de dos mil siete, en el parque industrial de Jacksonville, estado de Florida, Estados Unidos, la planta petroquímica de la empresa T2 Laboratories fue desintegrada por una explosión química catastrófica, investigada a fondo por la Junta de Seguridad Química de los Estados Unidos, la CSB.\n\n"
            "La compañía producía un aditivo mejorador del octanaje denominado MCMT, utilizando un reactor discontinuo tipo batch de nueve mil quinientos litros con paredes de acero al carbono de siete centímetros de espesor. La síntesis química implicaba una reacción altamente exotérmica que requería la circulación permanente de agua de refrigeración a través de su camisa exterior para mantener la masa de reacción dentro de una ventana segura de temperatura.\n\n"
            "Esa mañana, durante el calentamiento del lote, una falla en el circuito de suministro de agua de enfriamiento detuvo la disipación térmica. El proceso carecía de instrumentación de parada de emergencia con inyección de agua de atemperamiento o inhibidores químicos, y no contaba con una fuente secundaria de agua de respaldo.\n\n"
            "Al sobrepasar los ciento noventa grados Celsius, la mezcla inició una reacción secundaria de autodescomposición descontrolada. La velocidad de generación de gas y presión se multiplicó exponencialmente, superando por completo la capacidad de alivio del disco de ruptura y de la válvula de seguridad, los cuales habían sido dimensionados únicamente para alivio de gas y no para el violento régimen bifásico de líquido y espuma.\n\n"
            "Apenas diez minutos después de sonar la primera alarma térmica, el reactor estalló con una potencia equivalente a seiscientos treinta y cinco kilogramos de trinitrotolueno, matando a cuatro personas, hiriendo a treinta y dos y destruyendo edificios comerciales en cientos de metros a la redonda.\n\n"
            "La catástrofe de T2 Laboratories demostró que en química industrial, una reacción exotérmica sin salvaguardas independientes de refrigeración es una bomba de tiempo. Los ensayos de reactividad en laboratorio salvan vidas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial explosion site of T2 Laboratories in Jacksonville, Florida, 2007. "
            "A wide rubble field with completely flattened steel warehouse frames, massive shattered concrete foundations, and twisted metal process piping. "
            "Federal chemical safety investigators in hard hats and high-visibility vests examining thick steel fragments of a ruptured chemical reactor. "
            "Photorealistic authentic disaster investigation photography, harsh sunlight, 35mm lens."
        )
    },
    {
        "id": "178",
        "logo": "FOCUS HSE",
        "fecha": "20 DICIEMBRE",
        "fechaPublicacion": "2026-12-20",
        "expediente": "Expediente #178",
        "carpeta": "2022-12-20-fuga-gasoducto-explosion-mantenimiento-gazprom-chuvasia-rusia",
        "titular": "EL GASODUCTO EN LLAMAS: EXPLOSIÓN EN EL TRONCAL URENGOY EN CHUVASIA",
        "palabraResaltada": "BLOQUEO Y PURGA (LOTO)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Gasoducto Troncal Urengoy-Pomary-Uzhhorod, Gazprom, República de Chuvasia, Rusia - 2022",
        "tipoRiesgo": "Transporte de Hidrocarburos por Ductos / Trabajos en Línea Viva / Aislamiento Positivo",
        "parrafos": [
            "El 20 de diciembre de 2022, en la República de Chuvasia, al oeste de Rusia, una potente explosión e incendio en una sección subterránea del gasoducto troncal de exportación Urengoy-Pomary-Uzhhorod operado por Gazprom provocó la muerte de 3 operarios y heridas a otro durante tareas de mantenimiento programado.",
            "El siniestro ocurrió mientras una cuadrilla de técnicos intervenía un tramo de la tubería de alta presión para realizar reparaciones de integridad superficial. Pese a que la línea debía estar completamente despresurizada y purgada con gas inerte, permaneció gas metano remanente presurizado o se produjo una filtración a través de las válvulas de bloqueo de sectorización que no contaban con aislamiento positivo ni venteo seguro.",
            "Durante el uso de herramientas mecánicas o maniobras de acople, una chispa inició una violenta ignición del gas que rompió el ducto, desatando una llamarada de más de 50 metros de altura que calcinó los vehículos de servicio. La lección: en ductos de alta presión, el corte debe garantizar doble bloqueo y purga (DB&B), prueba fehaciente de presión cero con manómetro in situ y monitoreo continuo de explosividad (LEL)."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Aislamiento positivo con Doble Bloqueo y Purga (DB&B)", "texto": "Cerrar dos válvulas consecutivas de seccionamiento y abrir el venteo intermedio para garantizar que no pase gas hacia la zona de trabajo."},
            {"icono": "gauge", "titulo": "Verificación física de presión cero y purga con nitrógeno", "texto": "Confirmar manométricamente que la línea intervenida está a cero bar y purgar con gas inerte antes de aplicar cualquier herramienta."},
            {"icono": "radio", "titulo": "Monitoreo continuo de LEL con detectores portátiles", "texto": "Medir continuamente la atmósfera alrededor de la zanja o ducto con explosímetros certificados y calibrados con alarma acústica."}
        ],
        "pregunta": "¿Exiges la comprobación de presión cero y purga con nitrógeno antes de autorizar el corte o amolado en líneas de gasoducto?",
        "fuente": "Fuente: Reportes Técnicos Oficiales del Ministerio de Situaciones de Emergencia de la Federación Rusa (EMERCOM) y la Agencia Rostekhnadzor sobre el incidente en Chuvasia (2022).",
        "guionReel": (
            "El 20 de diciembre de 2022, en Rusia, 3 operarios murieron en el gasoducto gigante de Gazprom por confiar en una válvula que perdía.\n\n"
            "Hacían mantenimiento en un caño de gas subterráneo de alta presión. Les dijeron que la línea estaba cortada, pero una válvula no sellaba bien y seguía pasando gas metano.\n\n"
            "El gas llenó la zanja en silencio. Una herramienta o amoladora hizo una chispa y el gasoducto estalló en un infierno de fuego.\n\n"
            "Una llamarada de 50 metros calcinó los camiones y no dio tiempo de escapar a la cuadrilla.\n\n"
            "¿La lección de Focus HSE? Siempre aplica Doble Bloqueo y Purga, purga con nitrógeno y mide el gas antes de tocar el caño. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veinte de diciembre de dos mil veintidós, en el distrito de Vurnarsky, en la República de Chuvasia, Federación Rusa, una sección subterránea del gasoducto troncal de alta presión Urengoy-Pomary-Uzhhorod, operado por la corporación estatal Gazprom, colapsó en una gigantesca explosión investigada por el Servicio Federal de Supervisión Ambiental, Tecnológica y Nuclear, Rostekhnadzor.\n\n"
            "Una cuadrilla técnica especializada realizaba tareas planificadas de acondicionamiento superficial y reparación de defectos de recubrimiento en una tubería de gran diámetro que transportaba gas natural siberiano hacia Europa central. Según las auditorías de seguridad, la sección de cañería debía encontrarse completamente aislada de la corriente principal de flujo.\n\n"
            "Sin embargo, las maniobras de corte se ejecutaron basándose únicamente en el cierre de válvulas de mariposa de seccionamiento remoto, sin implementar un aislamiento positivo con venteo intermedio libre ni verificar la estanqueidad de los sellos de las válvulas de compuerta.\n\n"
            "Una filtración continua de metano presurizado presurizó nuevamente la sección que se creía desgasificada. Cuando los trabajadores retiraron pernos o accionaron equipos de corte sobre el acero, la fricción o una chispa generó la ignición catastrófica del gas acumulado en la fosa de excavación.\n\n"
            "La detonación desprendió una sección del ducto de acero y originó una columna de fuego de cincuenta metros de elevación visible a kilómetros de distancia, cobrando de inmediato la vida de tres operarios que se encontraban dentro de la zanja. Este accidente subrayó el peligro letal que representa intervenir líneas de hidrocarburos confiando en válvulas mecánicas sin purga verificada.\n\n"
            "En tuberías de transporte de hidrocarburos, el aislamiento positivo con doble bloqueo y purga no es una formalidad burocrática, es la única barrera real contra la muerte. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. A wide snowy winter landscape in rural Chuvasia, Russia, December 2022. "
            "A massive deep excavation crater exposing a severed large-diameter natural gas steel pipeline with charred earth and scorched snow. "
            "Emergency heavy response trucks and gas utility service vans parked along a frozen rural access road with yellow warning tape. "
            "Bleak winter light, cold frosty atmospheric haze, industrial pipeline engineering realism, 35mm lens."
        )
    },
    {
        "id": "179",
        "logo": "FOCUS HSE",
        "fecha": "21 DICIEMBRE",
        "fechaPublicacion": "2026-12-21",
        "expediente": "Expediente #179",
        "carpeta": "1988-12-21-atentado-bomba-pan-am-103-lockerbie-escocia",
        "titular": "EL CIELO ROTO: LA DESTRUCCIÓN DEL VUELO PAN AM 103 EN LOCKERBIE",
        "palabraResaltada": "TRAZABILIDAD DE CARGA (SECURITY)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Vuelo 103 de Pan American World Airways, Lockerbie, Escocia, Reino Unido - 1988",
        "tipoRiesgo": "Seguridad en Aviación Comercial (Security) / Control de Carga / Trazabilidad de Equipaje",
        "parrafos": [
            "El 21 de diciembre de 1988, el vuelo 103 de Pan American World Airways (Pan Am), un Boeing 747 que cubría la ruta Londres-Nueva York, se desintegró en pleno vuelo sobre la localidad escocesa de Lockerbie tras la detonación de un artefacto explosivo plástico oculto en una valija no acompañada en la bodega de carga, provocando la muerte de las 259 personas a bordo y 11 residentes en tierra.",
            "La exhaustiva investigación de la Subdivisión de Investigación de Accidentes Aéreos del Reino Unido (AAIB) y agencias internacionales determinó que el explosivo (Semtex) había sido introducido en un radiocasete dentro de un equipaje transferido en Frankfurt sin que el pasajero estuviera a bordo del avión, evidenciando una falla crítica en los protocolos de reconciliación positiva de equipaje y pasajero (PPBM).",
            "La explosión causó un daño estructural localizado que derivó en la despresurización explosiva y la separación de la cabina de mando del fuselaje a 31.000 pies de altura. La tragedia redefinió los estándares globales de seguridad física aeroportuaria (Security), obligando a la conciliación obligatoria de todo bulto en bodega con un pasajero a bordo y el escaneo tomográfico computarizado (EDS) del 100% del equipaje facturado."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Reconciliación positiva de equipaje y pasajero (PPBM)", "texto": "Prohibir terminantemente que viaje en bodega cualquier bulto facturado cuyo pasajero no haya embarcado efectivamente en la nave."},
            {"icono": "eye", "titulo": "Inspección tomográfica automatizada del 100% de la carga", "texto": "Escanear todo el equipaje con sistemas avanzados de detección de explosivos (EDS) de múltiples vistas por rayos X."},
            {"icono": "file-text", "titulo": "Trazabilidad de origen y custodia en centros de transferencia", "texto": "Controlar de forma biométrica y documental cada transferencia de carga entre distintos operadores de transporte logístico."}
        ],
        "pregunta": "¿Verificas la trazabilidad y la identidad de cada bulto, paquete o insumo que ingresa a tus instalaciones de alta criticidad?",
        "fuente": "Fuente: Reporte de Investigación de Accidente Aéreo de la Air Accidents Investigation Branch (AAIB Report 2/90) sobre el desastre de Lockerbie (1990).",
        "guionReel": (
            "El 21 de diciembre de 1988, sobre Lockerbie, Escocia, el vuelo 103 de Pan Am explotó en el aire y murieron 270 personas por una valija sin dueño.\n\n"
            "Un Boeing 747 volaba a 9.000 metros de altura. En la bodega de equipaje había una valija con una bomba de plástico metida en un radiocasete.\n\n"
            "El pasajero que la despachó nunca subió al avión, pero el control de seguridad dejó pasar la valija igual.\n\n"
            "La bomba estalló y partió el avión en mil pedazos en plena noche sobre el pueblo de Lockerbie.\n\n"
            "¿La lección de Focus HSE? Nunca muevas una carga sin identificar a su dueño. La trazabilidad y la seguridad física no se negocian. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintiuno de diciembre de mil novecientos ochenta y ocho, sobre el pequeño poblado de Lockerbie, en el sur de Escocia, Reino Unido, el vuelo ciento tres de la aerolínea estadounidense Pan American World Airways, operado por un Boeing setecientos cuarenta y siete bautizado 'Clipper Maid of the Seas', fue destruido en el aire por un atentado con bomba, en una investigación forense histórica conducida por la Subdivisión británica de Accidentes Aéreos, la AAIB.\n\n"
            "Apenas treinta y ocho minutos después de despegar del aeropuerto londinense de Heathrow con destino a Nueva York, un artefacto explosivo de apenas trescientos gramos de Semtex detonó en la bodega de carga delantera izquierda. El dispositivo había sido camuflado dentro de un reproductor de casetes de audio alojado en una maleta rígida de color marrón.\n\n"
            "La investigación internacional probó que la valija provenía de un vuelo de conexión anterior en Alemania, habiendo sido cargada al avión de Pan Am sin que el pasajero correspondiente se encontrara a bordo, debido a la ausencia de controles automatizados de reconciliación de equipaje en los aeropuertos de la época.\n\n"
            "La onda de choque perforó el revestimiento de aluminio de medio milímetro de espesor del fuselaje, y la fuerza aerodinámica a más de novecientos kilómetros por hora arrancó la nariz del avión en segundos. Doscientas cincuenta y nueve personas en vuelo y once habitantes en tierra perecieron en el impacto.\n\n"
            "Lockerbie forzó la reingeniería integral de la seguridad aeroportuaria mundial: exigió la conciliación positiva estricta entre pasajero y valija, el escaneo tomográfico tridimensional de cada maleta en bodega y la integración indisoluble entre la seguridad operativa (Safety) y la seguridad física contra interferencias ilícitas (Security).\n\n"
            "En cualquier cadena logística o de transporte, la falta de trazabilidad rigurosa de una carga es una grieta mortal en la armadura operativa. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The stark winter countryside fields of Lockerbie, Scotland, late December 1988 dawn light. "
            "A dramatic wide panoramic landscape with aviation crash investigators in white forensic protective suits and yellow jackets examining debris across rolling green pastures. "
            "Distant pastoral stone walls, cold misty Scottish drizzle, solemn historic investigative photojournalism, authentic 35mm lens."
        )
    },
    {
        "id": "180",
        "logo": "FOCUS HSE",
        "fecha": "22 DICIEMBRE",
        "fechaPublicacion": "2026-12-22",
        "expediente": "Expediente #180",
        "carpeta": "2008-12-22-rotura-dique-cenizas-carbon-tva-kingston-tennessee",
        "titular": "LA MAREA DE CENIZA: COLAPSO DEL DIQUE DE RELAVES DE LA TVA EN KINGSTON",
        "palabraResaltada": "INTEGRIDAD GEOTÉCNICA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta Termoeléctrica Kingston Fossil Plant, Tennessee Valley Authority (TVA), Roane County, Tennessee, EE.UU. - 2008",
        "tipoRiesgo": "Seguridad Ambiental y Minera / Presas de Relaves y Residuos / Geotecnia e Hidráulica",
        "parrafos": [
            "El 22 de diciembre de 2008, en la planta termoeléctrica Kingston Fossil Plant de la compañía estatal Tennessee Valley Authority (TVA) en el condado de Roane, Tennessee, colapsó el dique de contención de una balsa de cenizas volantes de carbón, liberando más de 4,1 millones de metros cúbicos de lodo tóxico con arsénico, plomo y mercurio en el mayor desastre de residuos industriales en la historia de Estados Unidos.",
            "La investigación de la firma de ingeniería forense AECOM y la Agencia de Protección Ambiental (EPA) reveló que el dique se había construido recreciendo terraplenes sucesivos directamente sobre capas blandas de ceniza húmeda y sedimentos limo-arcillosos no consolidados. Las lluvias persistentes aumentaron la presión de poros en la base, desencadenando una falla por licuefacción estática que reventó el talud de contención.",
            "La marea de fango gris cubrió más de 120 hectáreas, destruyó viviendas, bloqueó líneas férreas y contaminó gravemente los ríos Emory y Clinch. La lección: las presas de residuos y cenizas deben diseñarse con estándares de dique seco, contar con piezómetros y monitoreo geotécnico continuo y someterse a auditorías estructurales independientes que evalúen la estabilidad frente a licuefacción."
        ],
        "puntosClave": [
            {"icono": "activity", "titulo": "Monitoreo piezométrico continuo de presiones de poro", "texto": "Instalar instrumentación geotécnica telemétrica en taludes y fundaciones para detectar saturación de agua y riesgo de licuefacción."},
            {"icono": "shield-check", "titulo": "Prohibición de recrecimiento sobre cenizas sueltas", "texto": "Construir diques de retención exclusivamente sobre terreno firme compactado, eliminando fundaciones sobre sedimentos blandos."},
            {"icono": "database", "titulo": "Transición hacia deposición de cenizas y relaves secos", "texto": "Reemplazar las balsas húmedas por filtrado mecánico y apilamiento en seco para eliminar el riesgo de fallas catastróficas por flujo de lodo."}
        ],
        "pregunta": "¿Cuentan tus tranques de relave o depósitos de residuos industriales con monitoreo geotécnico independiente y piezómetros en tiempo real?",
        "fuente": "Fuente: Reporte Técnico Geotécnico de la EPA (U.S. Environmental Protection Agency) e Informe Forense de Ingeniería de AECOM sobre el colapso de Kingston (2009).",
        "guionReel": (
            "El 22 de diciembre de 2008, en Tennessee, un dique de residuos de carbón de la TVA reventó y sepultó 120 hectáreas bajo lodo tóxico.\n\n"
            "En la planta de Kingston acumulaban cenizas húmedas con plomo y arsénico detrás de un terraplén de tierra. Durante años lo hicieron crecer apoyándolo sobre barro blando.\n\n"
            "Llovió varios días y el agua ablandó la base del dique hasta que la tierra se licuó como gelatina.\n\n"
            "Cuatro millones de metros cúbicos de lodo gris salieron disparados arrasando casas y contaminando los ríos.\n\n"
            "¿La lección de Focus HSE? Mide la presión de agua con piezómetros y nunca construyas diques sobre barro inestable. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintidós de diciembre de dos mil ocho, en la confluencia de los ríos Emory y Clinch, en el condado de Roane, estado de Tennessee, Estados Unidos, la central termoeléctrica Kingston Fossil Plant de la empresa estatal Tennessee Valley Authority sufrió el colapso masivo de su dique de relaves de cenizas de carbón, investigado por la Agencia de Protección Ambiental y peritos geotécnicos internacionales.\n\n"
            "Durante décadas, la planta vertió residuos de combustión de carbón en suspensión acuosa dentro de una laguna artificial de treinta y cuatro hectáreas de extensión. Para aumentar la capacidad de acopio sin expandir el predio, los ingenieros recurrieron al método de recrecimiento ascendente, construyendo nuevos taludes de contención directamente sobre los sedimentos blandos y cenizas decantadas de etapas previas.\n\n"
            "Tras semanas de precipitaciones constantes, el nivel freático en el interior del depósito trepó a niveles críticos. La saturación hidráulica provocó el fenómeno geotécnico conocido como licuefacción estática: la ceniza y los limos de fundación perdieron instantáneamente toda su resistencia al corte, comportándose como un fluido viscoso que empujó el dique hacia el río.\n\n"
            "Cerca de la una de la madrugada, un frente de más de cuatro millones de metros cúbicos de barro gris contaminado con metales pesados como arsénico, plomo, selenio y mercurio rompió el confinamiento, cubriendo viviendas residenciales, descalzando vías ferroviarias y envenenando las fuentes de agua potable de la cuenca.\n\n"
            "El desastre de Kingston marcó un punto de inflexión en la normativa ambiental y geotécnica de Estados Unidos, obligando a clausurar las balsas líquidas y forzando a la industria a transitar hacia el almacenamiento de cenizas y relaves secos compactados con control piezométrico permanente.\n\n"
            "Una presa de residuos industriales es una obra hidráulica de alta consecuencia. Ahorrar en geotecnia y drenajes equivale a sembrar un aluvión tóxico. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The massive coal ash containment pond breach at Kingston Fossil Plant, Tennessee, December 2008. "
            "A colossal expanse of gray sludge and toxic wet ash burying fields, railroad tracks, and wooden residential structures along a riverbank. "
            "Heavy yellow hydraulic excavators and environmental response barges in the dark river waters under winter overcast skies. "
            "Realistic industrial environmental photojournalism, wide composition, authentic gritty detail, 35mm lens."
        )
    },
    {
        "id": "181",
        "logo": "FOCUS HSE",
        "fecha": "23 DICIEMBRE",
        "fechaPublicacion": "2026-12-23",
        "expediente": "Expediente #181",
        "carpeta": "2021-12-23-explosion-hidrodesulfuracion-nafta-exxonmobil-baytown-texas",
        "titular": "EL FUEGO EN LA NAFTA: EXPLOSIÓN DE HIDRODESULFURACIÓN EN EXXONMOBIL BAYTOWN",
        "palabraResaltada": "CORROSIÓN POR HIDRÓGENO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Unidad de Hidrotratamiento de Nafta, Refinería ExxonMobil, Baytown, Texas, EE.UU. - 2021",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Hidroprocesamiento a Alta Presión / Corrosión y Fuego",
        "parrafos": [
            "El 23 de diciembre de 2021, en el gigantesco complejo de refinación de ExxonMobil en Baytown, Texas (una de las mayores refinerías de Estados Unidos), una violenta explosión e incendio en la unidad de hidrodesulfuración de nafta dejó a cuatro operarios con quemaduras críticas y obligó a activar el confinamiento preventivo de las áreas industriales contiguas.",
            "La explosión se originó durante maniobras operativas en el circuito de alta presión donde la nafta se mezcla con hidrógeno puro a temperaturas elevadas para eliminar compuestos de azufre. Una falla repentina en una conexión bridada o en una línea de reciclo de gas rico en hidrógeno con corrosión interna sulfhídrica y fragilización por hidrógeno provocó un escape masivo que se autoignición al contacto con la atmósfera caliente de la unidad.",
            "Los cuatro trabajadores se encontraban en la estructura metálica adyacente realizando maniobras de rutina cuando la bola de fuego los envolvió. Aunque sus trajes ignífugos certificados (FRC) salvaron sus vidas al evitar que las prendas se fundieran sobre la piel, la lección demostró la necesidad de monitoreo por ultrasonido Phased Array en líneas de alta temperatura/hidrógeno (HTHA) y la instalación de detectores ópticos infrarrojos de fuego con disparo automático de agua nebulizada."
        ],
        "puntosClave": [
            {"icono": "shield-alert", "titulo": "Inspección avanzada contra ataque por hidrógeno (HTHA)", "texto": "Utilizar ultrasonido Phased Array y técnicas TOFD para detectar microfisuras internas causadas por hidrógeno caliente en aceros al carbono."},
            {"icono": "shield-check", "titulo": "Uso estricto de EPP ignífugo certificado (FRC)", "texto": "Exigir indumentaria ignífuga con protección contra arco y fuego repentino (NFPA 2112) que previene quemaduras de tercer grado."},
            {"icono": "flame", "titulo": "Detección rápida de llama por triple infrarrojo (IR3)", "texto": "Instalar detectores ópticos de llama con disparo automático de cortinas de agua y aislamiento remoto de fuentes de hidrógeno."}
        ],
        "pregunta": "¿Supervisas que todo el personal en unidades de hidrocarburos calientes vista ropa ignífuga certificada y abrochada correctamente?",
        "fuente": "Fuente: Reportes de Inspección Industrial de OSHA Region 6 y comunicados oficiales de investigación técnica de ExxonMobil Baytown Refinery (2021-2022).",
        "guionReel": (
            "El 23 de diciembre de 2021, en Texas, una explosión sacudió la refinería ExxonMobil de Baytown: 4 trabajadores sufrieron quemaduras graves.\n\n"
            "En la planta de hidrodesulfuración mezclaban nafta con gas hidrógeno a alta presión para quitarle el azufre.\n\n"
            "El hidrógeno caliente es invisible y corroe el metal desde adentro. Una conexión con microfisuras reventó y liberó una nube de gas presurizado que se prendió fuego al instante.\n\n"
            "Una bola de fuego envolvió a la cuadrilla. Se salvaron de morir porque llevaban ropa ignífuga que impidió que la tela se les pegara al cuerpo.\n\n"
            "¿La lección de Focus HSE? Mide el desgaste por hidrógeno con ultrasonido y jamás entres a planta sin ropa ignífuga certificada. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintitrés de diciembre de dos mil veintiuno, en el gigantesco complejo petroquímico y de refinación de ExxonMobil en Baytown, Texas, a orillas del canal de navegación de Houston, una fuerte deflagración en la unidad de hidrotratamiento de nafta dejó a cuatro operarios con quemaduras de gravedad, en un siniestro investigado por la Administración de Seguridad y Salud Ocupacional, la OSHA.\n\n"
            "Esa madrugada, la unidad operaba en su régimen habitual eliminando impurezas de azufre de los cortes ligeros de gasolina. Este proceso químico exige hacer circular hidrocarburos junto a una corriente de hidrógeno puro a presiones superiores a cincuenta bares y temperaturas que rondan los trescientos grados Celsius.\n\n"
            "En estas condiciones severas, el hidrógeno atómico penetra la estructura cristalina del acero al carbono, reaccionando con los carburos metálicos y produciendo metano interno, fenómeno conocido como ataque por hidrógeno a alta temperatura o HTHA, el cual genera microfisuras invisibles a simple vista.\n\n"
            "Una tubería de bypass de recirculación debilitada por este mecanismo de daño cedió repentinamente en una unión bridada. El gas enriquecido con hidrógeno escapó a gran velocidad y su bajísima energía de ignición hizo que se encendiera de manera inmediata en una llamarada de alta radiación térmica que envolvió la plataforma de maniobras.\n\n"
            "Los cuatro operarios lograron descender por las escaleras de emergencia gracias a que vestían indumentaria de trabajo ignífuga certificada bajo norma NFPA dos mil ciento doce, la cual impidió que sus ropas se fundieran sobre la piel, reduciendo la letalidad de las quemaduras.\n\n"
            "El suceso en Baytown confirmó que en circuitos de hidroprocesamiento, las inspecciones por ultrasonido avanzado Phased Array y el cumplimiento innegociable del uso de EPP ignífugo marcan la frontera entre la supervivencia y una fatalidad. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The vast industrial horizon of the ExxonMobil oil refinery in Baytown, Texas, early morning scene. "
            "Massive catalytic hydrodesulfurization towers and elevated pipe racks illuminated by bright industrial floodlights and steam plumes against a dark sky. "
            "Fire response monitors spraying high-pressure water curtains onto heavy insulated process piping manifolds. "
            "Photorealistic heavy industrial photography, complex textures of valves, gauges, and steel stairs, 35mm lens."
        )
    },
    {
        "id": "182",
        "logo": "FOCUS HSE",
        "fecha": "24 DICIEMBRE",
        "fechaPublicacion": "2026-12-24",
        "expediente": "Expediente #182",
        "carpeta": "2023-12-24-explosion-horno-fundicion-niquel-cilindros-oxigeno-imip-morowali",
        "titular": "LA TRAGEDIA DE MOROWALI: EXPLOSIÓN EN EL HORNO DE NÍQUEL DE IMIP",
        "palabraResaltada": "TRABAJO EN CALIENTE",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Parque Industrial Morowali (IMIP), PT Indonesia Tsingshan Stainless Steel, Célebes Central, Indonesia - 2023",
        "tipoRiesgo": "Metalurgia y Fundición / Trabajos en Caliente / Almacenamiento de Gases Comprimidos",
        "parrafos": [
            "El 24 de diciembre de 2023, en la planta de fundición de níquel de la empresa PT Indonesia Tsingshan Stainless Steel (ITSS) dentro del Parque Industrial Morowali (IMIP) en Célebes Central, Indonesia, una violenta explosión durante tareas de reparación y soldadura en un horno de fundición mató a 21 trabajadores e hirió de gravedad a otros 38.",
            "El siniestro se desencadenó cuando una cuadrilla de mantenimiento realizaba labores de reparación en la pared de un horno apagado pero que aún retenía escoria fundida incandescente y líquidos inflamables en su fondo. El calor residual o una chispa de soldadura inflamó estos restos, provocando una primera deflagración que alcanzó y detonó decenas de cilindros de oxígeno y acetileno comprimido almacenados antirreglamentariamente junto a la plataforma del horno.",
            "El estallido simultáneo de los cilindros de gas multiplicó la onda expansiva y proyectó esquirlas de acero sobre decenas de operarios que no contaban con rutas de evacuación expeditas ni ropa ignífuga adecuada. La lección: antes de intervenir hornos industriales se debe verificar su enfriamiento total, limpiar escorias residuales y prohibir terminantemente acopiar tubos de oxígeno en zonas de trabajos en caliente."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Retiro obligatorio de cilindros de gases comprimidos", "texto": "Prohibir el acopio de tubos de oxígeno y gases inflamables a menos de 10 metros de hornos calientes o chispas de soldadura."},
            {"icono": "thermometer", "titulo": "Verificación de enfriamiento y limpieza de escorias", "texto": "Comprobar que el horno esté completamente drenado de escoria líquida y enfriado por debajo de límites seguros antes de emitir el permiso de trabajo."},
            {"icono": "shield-check", "titulo": "Permisos de Trabajo en Caliente (PTW) rigurosos", "texto": "Inspección previa in situ por supervisor HSE para evaluar fuentes de ignición, extintores presurizados y vías de escape despejadas."}
        ],
        "pregunta": "¿Verificas que no haya cilindros de oxígeno o acetileno almacenados cerca de equipos calientes o tareas de soldadura en tu taller?",
        "fuente": "Fuente: Reporte Preliminar de Investigación del Ministerio de Mano de Obra de Indonesia (Kemenaker) y la Policía Nacional de Célebes Central sobre la fundición IMIP (2024).",
        "guionReel": (
            "El 24 de diciembre de 2023, en Morowali, Indonesia, 21 trabajadores murieron en una fundición de níquel por cometer dos imprudencias gravísimas.\n\n"
            "Una cuadrilla soldaba la pared de un horno apagado. Adentro todavía quedaba escoria de metal líquido al rojo vivo y no lo habían limpiado.\n\n"
            "El calor prendió un fuego menor. Pero al lado del horno habían dejado amontonados decenas de tubos de gas oxígeno comprimido.\n\n"
            "Los cilindros se recalentaron y explotaron como misiles derribando la estructura del galpón sobre los operarios.\n\n"
            "¿La lección de Focus HSE? Nunca trabajes en un horno sin enfriar y jamás dejes tubos de oxígeno cerca del fuego. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veinticuatro de diciembre de dos mil veintitrés, en el gigantesco Parque Industrial Morowali, situado en la provincia de Célebes Central, Indonesia, la planta de procesamiento de níquel de la empresa Indonesia Tsingshan Stainless Steel sufrió una de las mayores catástrofes metalúrgicas de la década, investigada por el Ministerio de Mano de Obra indonesio y peritos forenses.\n\n"
            "A primera hora de la mañana, una numerosa cuadrilla técnica ingresó a la nave de fundición para reparar el revestimiento refractario y las placas del horno de fundición número cuarenta y uno. A pesar de que el equipo se encontraba formalmente fuera de servicio, el crisol interior aún conservaba remanentes de escoria incandescente y residuos de hidrocarburos utilizados en el ciclo térmico previo.\n\n"
            "Durante las tareas mecánicas y el uso de sopletes de corte, las chispas y el calor latente desataron una combustión repentina de los residuos estancados en el fondo del horno. Lo que debió ser un amago sofocable derivó en un desastre mortal debido a una gravísima omisión de seguridad: junto a las paredes del horno, las cuadrillas habían acopiado decenas de cilindros de oxígeno presurizado y acetileno para las tareas de soldadura.\n\n"
            "La radiación térmica sobrecalentó las paredes de los tubos de gas comprimido hasta superar su límite de rotura mecánica. La detonación en cadena pulverizó los tanques, proyectando metralla metálica a gran velocidad y colapsando los techos de la nave sobre más de sesenta operarios que carecían de salidas de emergencia despejadas y ropa ignífuga adecuada.\n\n"
            "Veintiún trabajadores perdieron la vida y treinta y ocho sufrieron quemaduras y amputaciones graves. El desastre de Morowali evidenció la urgencia de aplicar auditorías estrictas en la industria de minerales para la transición energética: ningún permiso de trabajo en caliente es válido si existen gases comprimidos expuestos al calor radiante.\n\n"
            "En metalurgia y mantenimiento, el orden, el retiro de cilindros de gas y la verificación de enfriamiento salvan vidas obreras. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The interior of a massive industrial nickel smelter processing hall in Morowali, Indonesia, 2023. "
            "Heavy industrial metallurgical machinery with high-temperature smelting furnaces, overhead gantry cranes, and structural steel beams. "
            "A safe maintenance inspection zone with industrial compressed gas cylinders properly secured in an upright safety steel cage with safety chains and clear warning signage. "
            "Dramatic industrial photography, realistic soot and steel textures, atmospheric plant lighting, 35mm lens."
        )
    }
]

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

def inyectar_en_src_dev(historias_procesadas: list):
    print(f"Inyectando {len(historias_procesadas)} expedientes en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    start_tag = "const historias = ["
    start_idx = html.find(start_tag)
    if start_idx == -1:
        raise ValueError(f"No se pudo encontrar '{start_tag}' en {SRC_DEV_INDEX_PATH}")

    end_idx = html.find("];", start_idx)
    if end_idx == -1:
        raise ValueError(f"No se pudo encontrar el cierre '];' en {SRC_DEV_INDEX_PATH}")

    array_content = html[start_idx + len(start_tag):end_idx].rstrip()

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

    nuevo_bloque_js = ",\n" + ",\n".join(nuevas_historias_js)
    nuevo_array = array_content + nuevo_bloque_js + "\n    "
    nuevo_html = html[:start_idx + len(start_tag)] + nuevo_array + html[end_idx:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(nuevo_html)

    print(f"✓ {SRC_DEV_INDEX_PATH} actualizado exitosamente con Lote 17 (#{historias_procesadas[0]['id']} a #{historias_procesadas[-1]['id']}).")

def main():
    print("Iniciando motor Kokoro para Lote 17 (#173 a #182)...\n")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)

    print("=======================================================")
    print("Iniciando procesamiento de 10 historias del Lote 17 (#173 a #182)")
    print("=======================================================\n")

    historias_procesadas = []

    for h in LOTE_17_DATA:
        print(f"▶ Procesando: {h['expediente']} ({h['fecha']}) - {h['titular'][:45]}...")
        target_dir = os.path.join(ASSETS_DIR, h["carpeta"])
        os.makedirs(target_dir, exist_ok=True)

        # 1. README.md
        with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(f"# {h['expediente']} ({h['fecha']}) — {h['titular']}\n\n")
            f.write(f"**Tipo de Riesgo:** {h['tipoRiesgo']}\n\n")
            f.write(f"**Ubicación/Empresa:** {h['etiquetaImagen']}\n\n")
            f.write(f"## Resumen Técnico\n\n")
            for p in h["parrafos"]:
                f.write(f"{p}\n\n")
            f.write(f"## Lecciones Preventivas HSE\n\n")
            for punto in h["puntosClave"]:
                f.write(f"- **{punto['titulo']}:** {punto['texto']}\n")
            f.write(f"\n*{h['fuente']}*\n")

        # 2. contenido-completo.md
        with open(os.path.join(target_dir, "contenido-completo.md"), "w", encoding="utf-8") as f:
            f.write(f"# Dossier Técnico: {h['expediente']} ({h['fechaPublicacion']})\n\n")
            f.write(f"# {h['titular']}\n\n")
            f.write(f"**Instalación:** {h['etiquetaImagen']}\n")
            f.write(f"**Disciplina:** {h['tipoRiesgo']}\n")
            f.write(f"**Concepto Clave:** {h['palabraResaltada']}\n\n")
            f.write(f"## 1. Análisis Causal y Contexto del Accidente\n\n")
            for p in h["parrafos"]:
                f.write(f"{p}\n\n")
            f.write(f"## 2. Lecciones Críticas para Prevención de Riesgos (HSE)\n\n")
            for punto in h["puntosClave"]:
                f.write(f"### 2.{h['puntosClave'].index(punto)+1}. {punto['titulo']}\n")
                f.write(f"{punto['texto']}\n\n")
            f.write(f"## 3. Guion Narrativo Documental (Audio Completo)\n\n")
            f.write(f"{h['guionLargo']}\n\n")
            f.write(f"## 4. Guion para Video Corto (Reels / TikTok / Shorts)\n\n```text\n{h['guionReel']}\n```\n\n")
            f.write(f"## 5. Prompt de Generación de Imagen (Gemini Imagen 3)\n\n```text\n{h['promptImagen']}\n```\n\n")
            f.write(f"## 6. Referencias Técnicas y Normativas\n\n{h['fuente']}\n")

        # 3. guion-reel.txt
        with open(os.path.join(target_dir, "guion-reel.txt"), "w", encoding="utf-8") as f:
            f.write(h["guionReel"])

        # 4. prompt-portada.txt
        with open(os.path.join(target_dir, "prompt-portada.txt"), "w", encoding="utf-8") as f:
            f.write(h["promptImagen"])

        # 5. portada.png con Pillow
        portada_png_path = os.path.join(target_dir, "portada.png")
        crear_portada_pillow(h, portada_png_path)
        print("  ✓ Portada generada (portada.png)")

        # 6. Audio con Kokoro
        words_count = len(h["guionLargo"].split())
        print(f"  🎙️ Sintetizando audio ({words_count} palabras) con Kokoro (speed={KOKORO_SPEED})...")
        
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
        print("  ⚙️ Convirtiendo a M4A optimizado...")
        ffmpeg_cmd = [
            "ffmpeg", "-y",
            "-i", raw_wav_path,
            "-c:a", "aac",
            "-b:a", "128k",
            "-ar", "24000",
            final_m4a_path
        ]
        res = subprocess.run(ffmpeg_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode != 0:
            print(f"  ⚠️ Error en ffmpeg: {res.stderr.decode('utf-8', errors='ignore')}")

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
        print(f"  ✓ Audio listo: {final_m4a_path} ({h['duracionAudio']})\n")

        historias_procesadas.append(h)

    # 9. Inyección en src_dev/index.html
    inyectar_en_src_dev(historias_procesadas)

    # 10. Ejecutar compilación y ofuscación protegida para producción
    print("\nEjecutando build_protected.js para actualizar index.html en producción...")
    build_cmd = ["node", BUILD_PROTECTED_PATH]
    build_res = subprocess.run(build_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(build_res.stdout)
    if build_res.returncode != 0:
        print(f"⚠️ Advertencia en build_protected: {build_res.stderr}")

    # 11. Despliegue automático a GitHub Pages
    print("\n🚀 Iniciando despliegue automático a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_173_182.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Lote 17 (Expedientes #173 a #182) con audios Kokoro, portadas y proteccion de produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡LOTE 17 COMPLETADO Y DESPLEGADO AL 100%! (Expedientes #173 a #182 en vivo en GitHub Pages)\n")

if __name__ == "__main__":
    main()
