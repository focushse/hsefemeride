# -*- coding: utf-8 -*-
"""
Generador Agéntico Automatizado para Lote 16: Expedientes #163 a #172 (5 de diciembre al 14 de diciembre)
Cumplimiento estricto de la regla de anclaje documental:
- Cada audio y guion incluye en los primeros segundos: Fecha exacta, Lugar preciso y Empresa u Organismo.
- Prohibición de anonimato o generalidades; crónica técnica real y verificable.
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

LOTE_16_DATA = [
    {
        "id": "163",
        "logo": "FOCUS HSE",
        "fecha": "05 DICIEMBRE",
        "fechaPublicacion": "2026-12-05",
        "expediente": "Expediente #163",
        "carpeta": "1984-12-05-crisis-sanitaria-neutralizacion-union-carbide-bhopal-india",
        "titular": "EL GAS RESIDUAL: LA CRISIS DE NEUTRALIZACIÓN TRAS LA TRAGEDIA DE BHOPAL",
        "palabraResaltada": "SALVAGUARDAS EN CASCADA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta de Pesticidas Union Carbide India Limited (UCIL), Bhopal, India - 1984",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Toxicología Industrial y Emergencias Externas",
        "parrafos": [
            "El 5 de diciembre de 1984, dos días después de la fuga catastrófica de 42 toneladas de isocianato de metilo en la planta de pesticidas de Union Carbide en Bhopal, India, la crisis humanitaria y toxicológica se profundizó al colapsar por completo los hospitales locales y descubrirse toneladas de químicos letales aún atrapados en los tanques contiguos.",
            "Las investigaciones posteriores revelaron que durante la fase crítica se intentó neutralizar el inventario remanente con hidróxido de sodio y quemar vapores en la antorcha, pero los sistemas de seguridad de procesos estaban fuera de servicio por reducción de costos: la planta de refrigeración de freón estaba apagada, el lavador de gases no tenía flujo suficiente de sosa y la antorcha de venteo había sido desmantelada para reparación.",
            "La ausencia de planes de evacuación coordinados y la retención inicial de información técnica sobre la toxicidad del isocianato de metilo agravaron la catástrofe que cobró miles de vidas. La lección: jamás desactivar salvaguardas críticas de forma simultánea, mantener redundancia en la neutralización de inventarios tóxicos y establecer protocolos transparentes de respuesta comunitaria."
        ],
        "puntosClave": [
            {"icono": "shield-alert", "titulo": "Mantenimiento innegociable de salvaguardas críticas", "texto": "Prohibir terminantemente la operación o almacenamiento de reactivos hiperreactivos si los sistemas de refrigeración, lavado químico o antorchas están fuera de servicio."},
            {"icono": "activity", "titulo": "Planes de respuesta ante emergencias externas (HAZMAT)", "texto": "Articular con autoridades civiles, hospitales y comunidades protocolos de alerta temprana, refugio en sitio y antídotos específicos validados."},
            {"icono": "database", "titulo": "Minimización de inventarios peligrosos (Inherently Safer Design)", "texto": "Aplicar principios de diseño intrínsecamente seguro para procesar químicos letales sobre la marcha, evitando acumular grandes tonelajes presurizados."}
        ],
        "pregunta": "¿Tiene tu planta planes de respuesta externa comunicados a los centros médicos de la zona ante fugas de sustancias tóxicas?",
        "fuente": "Fuente: Reporte de Investigación Oficial del Council of Scientific and Industrial Research (CSIR) de la India y peritajes internacionales sobre el Desastre de Bhopal (1984-1985).",
        "guionReel": (
            "El 5 de diciembre de 1984, en Bhopal, India, la tragedia de Union Carbide empeoraba mientras intentaban neutralizar el gas letal que quedaba en los tanques.\n\n"
            "Tras la fuga masiva de isocianato de metilo, descubrieron que los tanques vecinos aún tenían toneladas de veneno presurizado.\n\n"
            "Todas las barreras de defensa habían sido apagadas para ahorrar dinero: la refrigeración desconectada, el lavador de gases sin bomba y la antorcha desarmada.\n\n"
            "Los hospitales colapsaron a ciegas sin saber qué químico causaba los edemas pulmonares que mataban a miles.\n\n"
            "¿La lección de Focus HSE? Nunca desactives barreras críticas simultáneas y diseña plantas intrínsecamente seguras. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El cinco de diciembre de mil novecientos ochenta y cuatro, en la ciudad de Bhopal, estado de Madhya Pradesh, India, la planta de pesticidas de la corporación Union Carbide India Limited atravesaba el momento más crítico de su historia, investigado por el Consejo de Investigaciones Científicas e Industriales de la India.\n\n"
            "Apenas cuarenta y ocho horas después de la fuga inicial de cuarenta y dos toneladas de isocianato de metilo gaseoso, el pánico se apoderó de la región cuando los ingenieros intentaron desesperadamente neutralizar los remanentes químicos en los tanques de almacenamiento sesenta y diez y sesenta y once.\n\n"
            "La catástrofe dejó en evidencia la descomposición total de la seguridad de procesos provocada por recortes financieros sistemáticos. La unidad de refrigeración de freón que debía mantener el compuesto por debajo de cinco grados Celsius había sido drenada meses antes para ahorrar energía.\n\n"
            "El lavador de gases con solución de soda cáustica carecía de caudal operativo suficiente y la antorcha de combustión de emergencia se encontraba desarticulada por tareas de mantenimiento no coordinadas, dejando la instalación sin una sola barrera de mitigación disponible.\n\n"
            "Además, la falta de comunicación transparente hacia los hospitales y autoridades municipales impidió la administración temprana de tratamientos respiratorios adecuados, multiplicando las víctimas en los barrios populares lindantes a la fábrica.\n\n"
            "Bhopal enseñó al mundo industrial que desactivar salvaguardas críticas para recortar presupuestos transforma a una fábrica química en una amenaza incontrolable. La disciplina operativa y la protección comunitaria deben ser innegociables. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The corroded chemical processing pipes and storage tanks of the Union Carbide pesticide plant in Bhopal, India, 1984. "
            "Industrial emergency atmosphere with dense evening haze, emergency floodlights illuminating tangled rusty steel valve manifolds and industrial gauges. "
            "First responders and technicians wearing early industrial respirators and protective boots near concrete chemical containment dikes. Authentic 35mm film grain, sombre dramatic historical documentary style."
        )
    },
    {
        "id": "164",
        "logo": "FOCUS HSE",
        "fecha": "06 DICIEMBRE",
        "fechaPublicacion": "2026-12-06",
        "expediente": "Expediente #164",
        "carpeta": "1907-12-06-explosion-metano-polvo-carbon-fairmont-coal-monongah",
        "titular": "EL INFIERNO SUBTERRÁNEO: LA EXPLOSIÓN DE METANO Y CARBÓN EN MONONGAH",
        "palabraResaltada": "ATMÓSFERAS EXPLOSIVAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Minas N.° 6 y N.° 8, Fairmont Coal Company, Monongah, Virginia Occidental, EE.UU. - 1907",
        "tipoRiesgo": "Minería Subterránea / Atmósferas Explosivas (Grisú y Polvo de Carbón)",
        "parrafos": [
            "El 6 de diciembre de 1907, en las minas subterráneas de carbón N.° 6 y N.° 8 de la empresa Fairmont Coal Company en Monongah, Virginia Occidental, se produjo una gigantesca explosión que causó la muerte confirmada de al menos 362 trabajadores, constituyendo el mayor desastre minero registrado en los Estados Unidos.",
            "La investigación del Servicio Geológico de los Estados Unidos (USGS) determinó que una ignición inicial localizada de gas grisú (metano) o el estallido de un disparo de pólvora negra suspendió el polvo fino de carbón acumulado en las galerías, desatando una explosión en cadena violenta y supersónica que recorrió kilómetros de túneles.",
            "Los pozos de ventilación quedaron completamente pulverizados por la onda expansiva y el monóxido de carbono asfixió a los sobrevivientes que no murieron por el colapso de las rocas. La tragedia dio origen a la creación de la Oficina de Minas de Estados Unidos (Bureau of Mines) e impulsó la pulverización con polvo de roca caliza inerte para neutralizar el carbón combustible."
        ],
        "puntosClave": [
            {"icono": "wind", "titulo": "Ventilación forzada y dilución de metano", "texto": "Garantizar caudal de aire permanente y continuo en frentes de avance subterráneos para mantener el metano por debajo del 1% del volumen."},
            {"icono": "shield-check", "titulo": "Inertización de polvo combustible con caliza", "texto": "Aplicar polvo de roca incombustible en pisos, techos y paredes de galerías para inhibir la propagación de deflagraciones de carbón."},
            {"icono": "flame", "titulo": "Eliminación estricta de fuentes de ignición", "texto": "Prohibir llamas abiertas, lámparas no certificadas y explosivos no permitidos en labores con presencia de polvo o gas inflamable."}
        ],
        "pregunta": "¿Mides continuamente la acumulación de polvos combustibles y la concentración de gases en tus áreas cerradas de procesamiento?",
        "fuente": "Fuente: Informe de Investigación de Accidentes Mineros de la United States Geological Survey (USGS) y el Department of the Interior sobre el Desastre de Monongah (1908).",
        "guionReel": (
            "El 6 de diciembre de 1907, en Virginia Occidental, ocurrió el peor desastre minero de Estados Unidos: 362 mineros murieron atrapados en Monongah.\n\n"
            "En las minas 6 y 8 de Fairmont Coal, una chispa o dinamita común encendió una pequeña bolsa de gas metano.\n\n"
            "La onda sacudió las paredes de los túneles y levantó toneladas de polvo seco de carbón. El polvo suspendido explotó como pólvora en cadena a lo largo de kilómetros bajo tierra.\n\n"
            "Los ventiladores gigantes volaron por el aire y el monóxido de carbono no dejó sobrevivientes.\n\n"
            "¿La lección de Focus HSE? Inertizar el polvo de carbón con roca caliza, ventilar al máximo y monitorear el metano en tiempo real. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El seis de diciembre de mil novecientos siete, en el condado de Marion, Virginia Occidental, Estados Unidos, las minas subterráneas de carbón número seis y número ocho de la compañía Fairmont Coal Company sufrieron la deflagración más mortífera de la historia minera estadounidense, investigada por peritos del Servicio Geológico Nacional.\n\n"
            "Esa mañana, más de cuatrocientos mineros e inmigrantes trabajaban en galerías interconectadas a cientos de metros bajo la superficie. Según las reconstrucciones forenses, un cable eléctrico cortado o el uso indiscriminado de explosivos convencionales detonó una acumulación de gas grisú en uno de los frentes ciegos de perforación.\n\n"
            "Lo que podría haber sido una explosión contenida se transformó en un cataclismo cuando la onda de presión levantó de las paredes, pisos y carros mineros millones de partículas secas de polvo de carbón bituminoso.\n\n"
            "El polvo en suspensión actuó como un combustible devastador, generando una detonación secundaria que arrasó con fuerza supersónica todos los túneles, derribando vigas maestras y expulsando los ventiladores mecánicos situados en las bocaminas exteriores.\n\n"
            "Los mineros que sobrevivieron a la llamarada inicial sucumbieron asfixiados por el aire viciado de monóxido de carbono, conocido como el temido 'aire negro'. Esta tragedia conmocionó al Congreso estadounidense e impulsó la creación de la Oficina Federal de Minas, estableciendo la técnica obligatoria del espolvoreo con caliza inerte para neutralizar el polvo explosivo.\n\n"
            "Ignorar el polvo combustible es convivir con una bomba latente en cualquier industria. La ventilación y la inertización salvan vidas subterráneas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The shattered entrance portal of a deep underground coal mine in Monongah, West Virginia, 1907. "
            "Dense smoke and steam billowing from dark tunnel opening, surrounded by splintered timber roof supports and buckled iron mine cart tracks. "
            "Early 20th century rescue miners with pickaxes and vintage safety lamps gathering near the hillside entrance under winter morning overcast skies. Historic black and white photojournalism aesthetic, authentic grit, 35mm lens."
        )
    },
    {
        "id": "165",
        "logo": "FOCUS HSE",
        "fecha": "06 DICIEMBRE",
        "fechaPublicacion": "2026-12-06",
        "expediente": "Expediente #165",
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
        "fuente": "Fuente: Actas de la Real Comisión de Investigación de la Explosión de Halifax (Wreck Commissioner's Inquiry, Canada, 1917-1918).",
        "guionReel": (
            "El 6 de diciembre de 1917, en Halifax, Canadá, ocurrió la explosión más grande antes de la bomba atómica: murieron casi 2.000 personas.\n\n"
            "En un canal angosto, el carguero SS Mont-Blanc, cargado con 3.000 toneladas de TNT y ácido pícrico, chocó despacio contra otro barco.\n\n"
            "El golpe tiró tambores de combustible en la cubierta y empezó un fuego incontrolable. El barco flotó en llamas directo hacia los muelles llenos de gente mirando el espectáculo.\n\n"
            "Nadie izó la bandera de advertencia de explosivos. Minutos después, el barco estalló pulverizando la ciudad entera y creando un tsunami de 18 metros.\n\n"
            "¿La lección de Focus HSE? Señalizar claramente las cargas peligrosas y jamás mover explosivos cerca de ciudades. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El seis de diciembre de mil novecientos diecisiete, en el estrecho de acceso al puerto de Halifax, Nueva Escocia, Canadá, el carguero francés Saint-Malo Mont-Blanc, fletado para transportar municiones de guerra, colisionó con el vapor noruego Imo, en un suceso investigado formalmente por la Comisión de Accidentes Marítimos de Canadá.\n\n"
            "El Mont-Blanc transportaba en sus bodegas un arsenal descomunal: dos mil trescientas toneladas de ácido pícrico húmedo y seco, doscientas toneladas de trinitrotolueno, sesenta toneladas de nitrocelulosa y, sobre su cubierta descubierta, cientos de tambores de benzol altamente volátil.\n\n"
            "Al maniobrar en un canal estrecho con tráfico confuso y sin un orden de prioridad claro, las proas de ambas naves se rozaron a escasos nudos de velocidad. El metal chirriante generó chispas que encendieron los vapores del benzol derramado.\n\n"
            "Por temor a ataques submarinos, las autoridades militares no habían izado la bandera roja de advertencia de explosivos, por lo que los bomberos locales y cientos de civiles en las orillas se congregaron a contemplar el incendio sin sospechar la magnitud del peligro.\n\n"
            "A las nueve y cuatro de la mañana, el calor extremo desató la detonación masiva de la carga. La energía liberada equivalió a casi tres kilotones de potencia, evaporando el buque, creando una ola destructiva de dieciocho metros y devastando dos kilómetros cuadrados de la ciudad con un saldo de dos mil fallecidos y nueve mil heridos.\n\n"
            "La catástrofe de Halifax forzó al mundo a regular el Código Marítimo Internacional de Mercancías Peligrosas. El manejo de sustancias críticas exige señalización visible, distancias de resguardo y control estricto del tráfico. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic harbor of Halifax, Nova Scotia, winter 1917. "
            "A smoking cargo steamship engulfed in bright orange flames in a narrow ocean channel between industrial docks. "
            "Wooden harbor warehouses, steam tugboats, and distant shores blanketed with early winter snow under a dark column of black smoke rising into the sky. "
            "Historical realism, authentic naval architecture of World War I era merchant vessels, dramatic high-contrast documentary framing, 35mm lens."
        )
    },
    {
        "id": "166",
        "logo": "FOCUS HSE",
        "fecha": "07 DICIEMBRE",
        "fechaPublicacion": "2026-12-07",
        "expediente": "Expediente #166",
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
        "fuente": "Fuente: Reporte de Investigación de Incendios de la National Fire Protection Association (NFPA) sobre el desastre del Hotel Winecoff (Enero 1947).",
        "guionReel": (
            "El 7 de diciembre de 1946, en Atlanta, 119 personas murieron en el Hotel Winecoff, un edificio que vendían como 'imposible de quemar'.\n\n"
            "El hotel tenía estructura de hormigón armado, pero cometieron un error de diseño imperdonable: una sola escalera central abierta para 15 pisos.\n\n"
            "Un colchón ardió en el piso 3. La escalera actuó como una chimenea gigante que succionó el humo caliente hasta la azotea.\n\n"
            "Los pasillos se llenaron de gases letales en minutos. No había escaleras de incendio exteriores ni rociadores. Los huéspedes quedaron atrapados en sus cuartos sin salida.\n\n"
            "¿La lección de Focus HSE? Toda estructura debe tener dos vías de escape protegidas y puertas cortafuego que cierren solas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El siete de diciembre de mil novecientos cuarenta y seis, en la avenida Peachtree de Atlanta, Georgia, el prestigioso Hotel Winecoff de quince plantas protagonizó el siniestro más letal de la hotelería estadounidense, investigado por la Asociación Nacional de Protección contra Incendios, la NFPA.\n\n"
            "El establecimiento se promocionaba comercialmente como un rascacielos a prueba de fuego gracias a su robusto esqueleto de vigas de acero revestidas en concreto. Sin embargo, los proyectistas obviaron los principios elementales de la seguridad humana ante emergencias.\n\n"
            "El edificio carecía de escaleras exteriores de incendio, no poseía detectores térmicos ni rociadores automáticos, y los pasillos estaban comunicados por una única escalera interior de caracol completamente desprotegida, sin puertas de compartimentación que frenaran el tiro térmico.\n\n"
            "Cerca de las tres de la madrugada, un fuego originado en el tercer piso por un cigarrillo mal apagado encendió el papel mural y los zócalos de madera. La escalera central se convirtió instantáneamente en un conducto vertical de succión que canalizó llamas y monóxido de carbono hacia los pisos superiores.\n\n"
            "En cuestión de minutos, la única ruta de descenso quedó bloqueada por un calor insoportable y humo denso, dejando a casi trescientos huéspedes confinados en sus habitaciones, muchos de los cuales perecieron asfixiados o al arrojarse desesperadamente al vacío.\n\n"
            "La catástrofe del Winecoff impulsó la creación del Código de Seguridad Humana NFPA ciento uno. Ninguna pared de concreto salva vidas si los pasajes de evacuación se convierten en trampas de humo. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic brick facade of a 15-story 1940s skyscraper hotel on a city corner at night. "
            "Billowing thick dark smoke pouring from upper hotel windows into the cold night sky. "
            "Vintage 1940s red fire engines with chrome searchlights turned upward, wooden aerial ladders extended toward mid-level windows, crowded street cordoned off by emergency personnel. "
            "Atmospheric historic realism, cinematic 35mm film grain, moody nocturnal emergency lighting."
        )
    },
    {
        "id": "167",
        "logo": "FOCUS HSE",
        "fecha": "09 DICIEMBRE",
        "fechaPublicacion": "2026-12-09",
        "expediente": "Expediente #167",
        "carpeta": "1970-12-09-explosion-craqueo-catalitico-humble-oil-bayway-linden",
        "titular": "EL CRAQUEO DESBORDADO: EXPLOSIÓN EN LA REFINERÍA BAYWAY DE HUMBLE OIL",
        "palabraResaltada": "INTEGRIDAD MECÁNICA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Unidad de Craqueo Catalítico, Refinería Bayway, Humble Oil (Exxon), Linden, Nueva Jersey, EE.UU. - 1970",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Refinación de Petróleo / Recipientes a Presión",
        "parrafos": [
            "El 9 de diciembre de 1970, en la gran refinería de petróleo Bayway operada por la firma Humble Oil & Refining Company (posteriormente Exxon) en Linden, Nueva Jersey, una colosal explosión en la unidad de craqueo catalítico fluido (FCC) sacudió la costa este, hiriendo a decenas de operarios y causando daños estructurales severos en kilómetros a la redonda.",
            "La catástrofe fue provocada por una ruptura violenta en una línea de hidrocarburos calientes a alta presión debido a corrosión severa bajo aislamiento y fallas de fatiga térmica no detectadas. La liberación instantánea de hidrocarburos pesados a más de 450 °C se autoignición al contacto con el aire ambiente, envolviendo las torres de fraccionamiento en una bola de fuego de cientos de metros de altura.",
            "La onda expansiva rompió vidrios en edificios residenciales cruzando el río hasta Staten Island en Nueva York. La lección: programas rigurosos de inspección no destructiva (NDT) mediante ultrasonido para medición de espesores en líneas de proceso caliente, monitoreo continuo de vibraciones y válvulas de corte rápido con actuador ignífugo."
        ],
        "puntosClave": [
            {"icono": "gauge", "titulo": "Inspección no destructiva por ultrasonido (NDT)", "texto": "Medición periódica de pérdida de espesores por corrosión y erosión en curvas y codos de unidades de craqueo catalítico."},
            {"icono": "shield-alert", "titulo": "Aislamiento ignífugo de actuadores de corte ESD", "texto": "Proteger térmicamente los sistemas de cierre de emergencia para garantizar que las válvulas cierren aun expuestas al fuego directo."},
            {"icono": "flame", "titulo": "Control de corrosión bajo aislamiento térmico (CUI)", "texto": "Implementar programas de remoción de revestimientos para detectar humedad y picaduras ocultas en cañerías calientes."}
        ],
        "pregunta": "¿Verificas con ultrasonido el espesor de las tuberías sometidas a flujo abrasivo y alta temperatura en tus unidades de proceso?",
        "fuente": "Fuente: Reporte Técnico de Incidentes Mayores de la American Petroleum Institute (API) y peritajes de seguridad industrial de New Jersey Department of Environmental Protection (1971).",
        "guionReel": (
            "El 9 de diciembre de 1970, en Nueva Jersey, la refinería Bayway de Humble Oil voló en pedazos y la onda sacudió hasta Nueva York.\n\n"
            "En la torre de craqueo catalítico, una cañería de petróleo caliente a 450 grados se partió de golpe por corrosión oculta bajo el aislante.\n\n"
            "El hidrocarburo hirviendo salió a presión y se prendió fuego solo en el aire.\n\n"
            "Una bola de fuego gigante cubrió toda la planta e hirió a decenas de operarios que no tuvieron tiempo de correr.\n\n"
            "¿La lección de Focus HSE? Mide espesores de metal con ultrasonido y protege las válvulas de corte para que cierren en pleno incendio. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El nueve de diciembre de mil novecientos setenta, en el complejo petroquímico de la refinería Bayway en Linden, Nueva Jersey, propiedad de la compañía Humble Oil & Refining Company, una explosión de magnitud catastrófica sacudió el cordón industrial del área metropolitana, documentada por el Instituto Americano del Petróleo.\n\n"
            "La falla se desencadenó en el corazón operativo de la planta: la unidad de craqueo catalítico fluido, encargada de romper las moléculas pesadas de crudo a presiones elevadas y temperaturas superiores a los cuatrocientos cincuenta grados Celsius.\n\n"
            "Una sección crítica de tubería de recirculación que conectaba el reactor con las torres de fraccionamiento sufrió una rotura catastrófica de pared delgada. La investigación determinó que la erosión interna generada por las microesferas de catalizador, combinada con corrosión galvánica bajo la cubierta térmica, había reducido el espesor del acero al carbono a una fracción milimétrica de su diseño original.\n\n"
            "Al fracturarse el conducto presurizado, toneladas de hidrocarburos calientes emergieron a la atmósfera en forma de aerosol inflamable, autoignicionándose de manera casi instantánea por encima de su temperatura de autoignición. La explosión destruyó los racks de servicios auxiliares y quebró ventanales a más de diez kilómetros de distancia, al otro lado de la bahía de Newark.\n\n"
            "El siniestro de Bayway aceleró la adopción del estándar API quinientos setenta para inspección de tuberías en servicio. Las cañerías que operan a alta temperatura no avisan antes de romperse si no se monitorean sus paredes con ensayos no destructivos. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial skyline of the Bayway Oil Refinery in Linden, New Jersey, 1970. "
            "Giant catalytic cracking towers and fractionating columns surrounded by towering plumes of black oily smoke and industrial emergency flares. "
            "Heavy steel structural framing twisted by heat, emergency fire monitor water cannons spraying massive streams onto scorched piping racks. "
            "Dramatic industrial photography, high-contrast, grit and realistic atmospheric haze, 35mm lens."
        )
    },
    {
        "id": "168",
        "logo": "FOCUS HSE",
        "fecha": "10 DICIEMBRE",
        "fechaPublicacion": "2026-12-10",
        "expediente": "Expediente #168",
        "carpeta": "1984-12-10-explosion-evacuacion-bote-salvavidas-petrobras-enchova-central",
        "titular": "LA CAÍDA EN EL OCÉANO: EXPLOSIÓN Y EVACUACIÓN FALLIDA EN ENCHOVA CENTRAL",
        "palabraResaltada": "EVACUACIÓN OFFSHORE",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Plataforma Offshore Enchova Central (PCE-1), Cuenca de Campos, Río de Janeiro, Brasil - 1984",
        "tipoRiesgo": "Seguridad en Minería y Petróleo Costa Afuera (Offshore) / Evacuación y Rescate",
        "parrafos": [
            "El 10 de diciembre de 1984, en la plataforma petrolífera marina Enchova Central (PCE-1) de la estatal Petrobras en la Cuenca de Campos, costa de Río de Janeiro, una serie de fallas graves durante operaciones de reacondicionamiento y control de pozo desató un violento reventón de gas que obligó a evacuar a decenas de trabajadores, culminando con la muerte de 37 personas.",
            "Aunque el incendio en cubierta era voraz, la gran mayoría de las víctimas fatales no murieron por las llamas del pozo, sino durante la maniobra de abandono: uno de los pescantes de izaje del bote salvavidas cerrado (TEMPSC) sufrió una falla mecánica o de desenganche prematuro mientras descendía con más de 20 metros de caída libre, estrellándose violentamente contra el oleaje del Atlántico.",
            "La investigación de la Marina de Brasil y Petrobras descubrió fallas graves en el mantenimiento del mecanismo de zafado de los cables de sustentación y falta de simulacros prácticos bajo condiciones meteorológicas desfavorables. La lección: los sistemas de evacuación offshore deben contar con mantenimiento predictivo certificado, pruebas periódicas de carga y entrenamiento riguroso de la tripulación en zafado hidrostático."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Inspección y certificación de pescantes y botes", "texto": "Mantenimiento preventivo riguroso a cables de acero, poleas y ganchos de liberación bajo carga en botes salvavidas (TEMPSC)."},
            {"icono": "users", "titulo": "Simulacros reales de abandono bajo condiciones de estrés", "texto": "Entrenar a todo el personal offshore en procedimientos de embarque rápido y liberación hidrostática con roles de mando claros."},
            {"icono": "anchor", "titulo": "Control primario y secundario de pozos (Well Control)", "texto": "Inspección operativa y pruebas de presión innegociables a los preventores de reventón (BOP) antes de intervenir formaciones gasíferas."}
        ],
        "pregunta": "¿Verificas el mecanismo de liberación rápida de tus botes salvavidas o balsas de rescate con pruebas certificadas de carga?",
        "fuente": "Fuente: Informe de Investigación de la Marina de Brasil (Directoria de Portos e Costas) y peritaje técnico de Petrobras sobre el desastre de la plataforma Enchova (1985).",
        "guionReel": (
            "El 10 de diciembre de 1984, frente a las costas de Brasil, 37 petroleros murieron en la plataforma Enchova Central de Petrobras.\n\n"
            "Un pozo de gas reventó en cubierta y provocó un incendio feroz. La tripulación corrió a los botes salvavidas para escapar.\n\n"
            "Pero la peor trampa no fue el fuego: cuando bajaban una cápsula salvavidas cerrada con decenas de hombres, los cables fallaron a mitad de camino.\n\n"
            "El bote cayó al vacío desde más de 20 metros y se estrelló contra el mar destrozándose por completo.\n\n"
            "¿La lección de Focus HSE? Los equipos de rescate y botes deben tener mantenimiento militar y pruebas reales de carga. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diez de diciembre de mil novecientos ochenta y cuatro, en las aguas profundas de la Cuenca de Campos, a más de ochenta kilómetros de la costa de Río de Janeiro, Brasil, la plataforma fija Enchova Central, conocida como PCE-1 y operada por Petrobras, vivió una de las mayores catástrofes costa afuera de América del Sur, investigada por las autoridades navales brasileñas.\n\n"
            "Durante maniobras de perforación y reacondicionamiento de pozos productores, una repentina surgencia de gas a alta presión superó las barreras de lodo de perforación, generando un reventón incontrolado que se encendió de inmediato en la cubierta de producción.\n\n"
            "Ante el avance inminente del fuego, se activó la alarma general de abandono de plataforma. Decenas de trabajadores abordaron el bote salvavidas totalmente cerrado número uno, diseñado específicamente para resistir llamas flotantes sobre el hidrocarburo marino.\n\n"
            "Sin embargo, durante el descenso suspendido de los cables del pescante principal, el mecanismo de liberación rápida de gancho sufrió una falla mecánica catastrófica. La embarcación se soltó de proa y cayó desbalanceada al océano desde una altura de más de veinte metros, impactando contra el agua a gran velocidad antes de zozobrar.\n\n"
            "Treinta y siete operarios perdieron la vida en el impacto contra las olas y el fondo del casco, demostrando que de nada sirve contar con botes de escape modernos si los sistemas mecánicos de suspensión carecen de lubricación, certificación de fatiga y peritajes periódicos.\n\n"
            "En altamar, la supervivencia de la dotación depende exclusivamente de la confiabilidad de sus equipos de salvamento. El entrenamiento y el mantenimiento de pescantes marcan la línea entre el rescate y el luto. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic expanse of the Atlantic Ocean at twilight with an offshore oil drilling platform on the horizon. "
            "Rough choppy sea swells reflecting the distant orange glow of an emergency gas burnoff flare stack on the oil rig deck. "
            "In the foreground, an orange enclosed freefall / davit lifeboat suspended from heavy steel crane arms over the turbulent ocean spray. "
            "Authentic maritime photojournalism, cold salt mist, metallic textures of offshore structural steel, 35mm lens."
        )
    },
    {
        "id": "169",
        "logo": "FOCUS HSE",
        "fecha": "11 DICIEMBRE",
        "fechaPublicacion": "2026-12-11",
        "expediente": "Expediente #169",
        "carpeta": "2005-12-11-sobrellenado-gasolina-explosion-nube-vapor-total-buncefield",
        "titular": "EL REBALSE INVISIBLE: LA MONSTRUOSA DETONACIÓN EN LA TERMINAL DE BUNCEFIELD",
        "palabraResaltada": "SISTEMAS INSTRUMENTADOS (SIS)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Terminal de Almacenamiento de Combustible Buncefield, Total UK / HOSL, Hemel Hempstead, Reino Unido - 2005",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Almacenamiento de Combustibles / Sobrellenado",
        "parrafos": [
            "El 11 de diciembre de 2005, en la terminal de almacenamiento de petróleo de Buncefield, operada conjuntamente por Total UK y Hertfordshire Oil Storage Ltd en Hemel Hempstead, Reino Unido, se produjo la mayor explosión pacífica en la historia moderna de Europa, que destruyó más de 20 tanques de almacenamiento y consumió millones de litros de combustible durante días.",
            "La catástrofe se inició durante el bombeo nocturno de gasolina súper al tanque 912. El transmisor de nivel del tanque se trabó marcando un valor falso estático, mientras que el interruptor independiente de alto-alto nivel (HI-HI level switch) estaba inoperativo porque se le había retirado un candado de calibración durante un mantenimiento previo. La gasolina se desbordó por el techo flotante durante horas, pulverizándose en una densa niebla de vapor de más de 300.000 litros que se esparció por el complejo.",
            "Al contactar la chispa de un generador de una estación de bombeo de incendios, la nube detonó con una onda expansiva de magnitud 2,4 en la escala de Richter que destruyó edificios a cientos de metros. La investigación del Health and Safety Executive (HSE) del Reino Unido revolucionó las normas globales de prevención de sobrellenado (API 2350 e IEC 61511), exigiendo sistemas de corte automático (SIS) totalmente independientes con clasificación SIL."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Independencia total del sistema de seguridad (SIS)", "texto": "El interruptor de corte por sobrellenado (HI-HI) debe ser completamente independiente del lazo de control y telemedición de proceso."},
            {"icono": "activity", "titulo": "Pruebas funcionales periódicas con registro auditable", "texto": "Ejecutar pruebas físicas de flotadores y sensores de nivel con intervalos fijos para garantizar que no estén mecánicamente trabados."},
            {"icono": "database", "titulo": "Contención secundaria y diseño de cubetas estancas", "texto": "Diseñar muros de retención de derrames que impidan la fuga de líquidos inflamables y minimicen la formación de nubes de vapor."}
        ],
        "pregunta": "¿Tus tanques de almacenamiento tienen alarmas de sobrellenado independientes con capacidad para cortar automáticamente el bombeo?",
        "fuente": "Fuente: Reporte Final de Investigación de la Junta de Incidentes Mayores de Buncefield (Buncefield Major Incident Investigation Board - MIIB / HSE UK, 2008).",
        "guionReel": (
            "El 11 de diciembre de 2005, en Inglaterra, la terminal de Buncefield explotó con la fuerza de un terremoto en el mayor incendio de Europa.\n\n"
            "Bombeaban gasolina a un tanque gigante de noche. El medidor digital de nivel se trabó y el interruptor de emergencia estaba roto por falta de mantenimiento.\n\n"
            "El combustible se desbordó por el techo durante horas. Cientos de miles de litros cayeron en cascada formando una nube blanca gigante de gas invisible.\n\n"
            "La nube tocó un motor eléctrico y detonó demoliendo 20 tanques y sacudiendo Londres a 40 kilómetros.\n\n"
            "¿La lección de Focus HSE? Los sistemas de corte de emergencia deben ser 100% independientes del control diario y probarse periódicamente. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El once de diciembre de dos mil cinco, en la terminal de almacenamiento de combustible de Buncefield, situada en Hemel Hempstead, condado de Hertfordshire, Reino Unido, se produjo la deflagración no nuclear más potente de Europa en tiempos de paz, investigada exhaustivamente por el Ejecutivo de Salud y Seguridad británico, el HSE.\n\n"
            "Esa madrugada gélida, la terminal recibía una inyección masiva de gasolina sin plomo a través del poliducto principal hacia el tanque de almacenamiento vertical número novecientos doce. Cerca de las tres de la mañana, el servomedidor de nivel principal se trabó mecánicamente, reportando en las pantallas del cuarto de control una altura fija y normal.\n\n"
            "La última barrera de defensa, un interruptor de corte automático por sobrellenado independiente, no se disparó debido a que el personal de instrumentación no había recolocado el pasador de prueba tras una calibración anterior, dejando el sistema enclavado en posición inerte.\n\n"
            "Sin alarmas que advirtieran a los operadores, la gasolina comenzó a derramarse libremente por los respiraderos del techo del tanque a razón de cientos de metros cúbicos por hora. La caída libre de líquido desde quince metros de altura pulverizó el combustible en una espesa niebla de vapor de hidrocarburo que rebasó los muros de contención y se expandió por los estacionamientos circundantes.\n\n"
            "A las seis de la mañana, la nube encontró una fuente de ignición en un generador diésel auxiliar. La detonación resultante midió dos coma cuatro grados en los sismógrafos, destruyó edificios corporativos contiguos y originó un fuego dantesco que ardió durante cinco días.\n\n"
            "Buncefield redefinió el estándar internacional API dos mil trescientos cincuenta para la prevención de sobrellenado en tanques. La instrumentación crítica no admite complacencia ni mantenimiento sin verificación cruzada. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial aftermath of the massive Buncefield oil storage depot explosion in Hemel Hempstead, UK, 2005. "
            "Giant blackened steel storage tanks buckled and collapsed under colossal pillars of thick black carbon smoke ascending miles into the dawn sky. "
            "Industrial fire service vehicles spraying specialized foam onto twisted structural pipe racks and ruptured containment bund walls. "
            "Dramatic emergency response photojournalism, wide panoramic composition, 35mm lens authentic documentary realism."
        )
    },
    {
        "id": "170",
        "logo": "FOCUS HSE",
        "fecha": "12 DICIEMBRE",
        "fechaPublicacion": "2026-12-12",
        "expediente": "Expediente #170",
        "carpeta": "1988-12-12-falla-cableado-senalizacion-triple-colision-trenes-clapham-junction",
        "titular": "EL CABLE SUELTO: LA TRIPLE COLISIÓN FERROVIARIA DE CLAPHAM JUNCTION",
        "palabraResaltada": "GESTIÓN DEL CAMBIO (MOC)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Intercambiador Ferroviario de Clapham Junction, British Rail, Londres, Reino Unido - 1988",
        "tipoRiesgo": "Seguridad Ferroviaria y Transporte / Integridad de Sistemas de Señalización / Factores Humanos",
        "parrafos": [
            "El 12 de diciembre de 1988, durante la hora punta de la mañana en las inmediaciones de la concurrida estación de Clapham Junction en el suroeste de Londres, tres trenes de pasajeros de la empresa estatal British Rail colisionaron violentamente, provocando 35 muertos y casi 500 heridos en uno de los peores desastres del transporte británico.",
            "La tragedia se desencadenó cuando un técnico de señalización experimentado, que trabajaba bajo fatiga extrema y turnos de siete días continuos, intervino un armario de relés para modernizar la red pero no retiró ni aisló con cinta un cable viejo redundante, limitándose a doblarlo hacia atrás. Semanas después, el cable suelto hizo contacto con una regleta energizada, provocando que una señal luminosa se quedara fija en 'vía libre' (verde) cuando la vía estaba ocupada.",
            "Un tren de pasajeros redujo la velocidad para reportar la anomalía y fue embestido por detrás a toda velocidad por un segundo convoy guiado por el falso semáforo en verde, descarrilando hacia la vía contraria donde chocó con un tercer tren vacío. La investigación judicial encabezada por Anthony Hidden sentó las bases modernas de la gestión de la fatiga, la gestión del cambio (MOC) y la verificación cruzada obligatoria en trabajos críticos de instrumentación y control."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Gestión estricta de la desconexión de cables (MOC)", "texto": "Prohibir abandonar cables obsoletos dentro de armarios de control; todo conductor intervenido debe cortarse en su origen, aislarse y etiquetarse."},
            {"icono": "clock", "titulo": "Límites estrictos a la fatiga laboral y horas extras", "texto": "Reglamentar descansos obligatorios para evitar que personal técnico de seguridad trabaje semanas corridas con degradación cognitiva."},
            {"icono": "check-square", "titulo": "Verificación y prueba funcional cruzada independiente", "texto": "Exigir que un segundo inspector certificado pruebe y firme la integridad del sistema antes de rehabilitar cualquier lazo de control o señal."}
        ],
        "pregunta": "¿Exiges una prueba funcional con firma independiente tras cualquier intervención eléctrica o de control en tu planta?",
        "fuente": "Fuente: Informe de la Investigación Oficial sobre el Accidente Ferroviario de Clapham Junction (The Hidden Report, Department of Transport, UK, 1989).",
        "guionReel": (
            "El 12 de diciembre de 1988, en Londres, 35 personas murieron en Clapham Junction por un simple cable doblado en un armario eléctrico.\n\n"
            "Un técnico de señales, agotado por semanas sin descanso, modificó un gabinete de control. Desconectó un cable viejo pero no lo cortó ni lo aisló: solo lo dobló.\n\n"
            "Con las vibraciones, la punta del cable tocó un borne con corriente y encendió una señal verde falsa.\n\n"
            "Un tren de pasajeros avanzó confiado a toda velocidad y chocó de atrás a otro convoy detenido, provocando una triple colisión brutal.\n\n"
            "¿La lección de Focus HSE? Jamás dejes cables sueltos en armarios, audita los trabajos con un segundo técnico y controla la fatiga. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El doce de diciembre de mil novecientos ochenta y ocho, en el transitado intercambiador de Clapham Junction, en el sur de Londres, Reino Unido, tres formaciones ferroviarias repletas de pasajeros de la compañía estatal British Rail protagonizaron una colisión en cadena que cobró la vida de treinta y cinco personas, investigada por la célebre comisión judicial de Anthony Hidden.\n\n"
            "Minutos antes de las ocho de la mañana, el tren expreso de Basingstoke redujo la marcha ante una señal que titilaba de manera sospechosa. Detrás de él, a gran velocidad, se aproximaba el convoy de Bournemouth, cuyo maquinista aceleró al observar una señal luminosa de vía libre en verde impecable.\n\n"
            "El semáforo estaba mintiendo. Semanas antes, durante obras de modernización del sistema de enclavamientos, un técnico electricista veterano que acumulaba trece semanas de trabajo ininterrumpido sin un solo día de descanso desconectó un cable de alimentación obsoleto. En lugar de retirarlo por completo o aislar sus bornes con capuchón termoencogible, simplemente dobló el extremo de cobre hacia un lado.\n\n"
            "Con el paso constante de los trenes y las vibraciones mecánicas de las vías, el extremo expuesto rozó un terminal energizado contiguo, puenteando el circuito de vía y forzando la señal a mantenerse en verde permanente a pesar de que la vía estaba ocupada por el convoy precedente.\n\n"
            "El impacto trasero fue demoledor, proyectando coches de pasajeros contra una tercera formación que transitaba por el andén opuesto. El Informe Hidden transformó para siempre los estándares de gestión de la fatiga en el trabajo y estableció la obligación irrestricta de inspección independiente y pruebas funcionales de extremo a extremo.\n\n"
            "En sistemas de control y automatización, un cable mal terminado anula la tecnología más avanzada del planeta. La prolijidad técnica salva vidas humanas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic commuter railway junction at Clapham in London, December 1988 morning fog. "
            "Modern passenger train carriages derailed and twisted along multiple track switches, surrounded by railway signal gantries with colored warning lights. "
            "Emergency paramedics and police working alongside gravel ballast tracks in morning mist. Authentic British railway photojournalism, cold damp atmosphere, 35mm film grain."
        )
    },
    {
        "id": "171",
        "logo": "FOCUS HSE",
        "fecha": "13 DICIEMBRE",
        "fechaPublicacion": "2026-12-13",
        "expediente": "Expediente #171",
        "carpeta": "1994-12-13-explosion-neutralizador-nitrato-amonio-terra-industries-port-neal",
        "titular": "EL REACTOR ACIDIFICADO: EXPLOSIÓN DE NITRATO DE AMONIO EN TERRA INDUSTRIES",
        "palabraResaltada": "REACTORES QUÍMICOS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta de Fertilizantes Terra Industries, Port Neal, Iowa, EE.UU. - 1994",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Reacciones Químicas Exotérmicas / Fertilizantes",
        "parrafos": [
            "El 13 de diciembre de 1994, en el complejo de producción de fertilizantes de la empresa Terra Industries en Port Neal, cerca de Sioux City, Iowa, una violenta explosión destruyó la planta de nitrato de amonio, provocando la muerte de 4 trabajadores, heridas a otros 18 y la liberación de una tóxica nube de amoníaco anhidro que obligó a evacuar las zonas rurales linderas.",
            "La investigación de la Agencia de Protección Ambiental (EPA) y OSHA reveló que el neutralizador continuo, donde se hacía reaccionar amoníaco gaseoso con ácido nítrico, quedó cargado con una mezcla ácida estancada tras una parada imprevista. Durante más de 8 horas, los operadores inyectaron vapor vivo para mantener caliente la solución sin verificar que el pH se había vuelto extremadamente ácido (inferior a 2) y sin agitación mecánica activa.",
            "Bajo alta temperatura, confinamiento y acidez crítica, el nitrato de amonio se descompuso en una reacción en cadena exotérmica descontrolada (runaway reaction) que detonó el neutralizador de 20 toneladas con la potencia equivalente a dinamita militar. La lección: en reactores químicos, el monitoreo redundante de temperatura y pH acoplado a dilución automática o parada segura por enclavamiento es una barrera ineludible."
        ],
        "puntosClave": [
            {"icono": "thermometer", "titulo": "Enclavamiento automático por sobretemperatura y pH", "texto": "Monitorear continuamente el pH en neutralizadores de nitrato de amonio y cortar el suministro de vapor si el valor desciende de límites neutros seguros."},
            {"icono": "shield-alert", "titulo": "Procedimientos estrictos para paradas y esperas", "texto": "Prohibir calentar o inyectar vapor a soluciones reactivas estancadas durante paradas de planta sin flujo de producto ni circulación activa."},
            {"icono": "wind", "titulo": "Detección y aislamiento de tanques de amoníaco anhidro", "texto": "Implementar válvulas de cierre por exceso de flujo y monitoreo perimetral de amoníaco para proteger a brigadistas y comunidades vecinas."}
        ],
        "pregunta": "¿Tienen tus reactores químicos enclavamientos que corten el calentamiento auxiliar si se pierde la agitación o se altera el pH?",
        "fuente": "Fuente: Reporte de Investigación de Accidentes Químicos de la United States Environmental Protection Agency (EPA Region 7) y OSHA sobre Terra Industries en Port Neal, Iowa (1996).",
        "guionReel": (
            "El 13 de diciembre de 1994, en Iowa, una fábrica de fertilizantes de Terra Industries voló por el aire por dejar un reactor desatendido.\n\n"
            "En el neutralizador mezclaban amoníaco con ácido nítrico para hacer nitrato de amonio. Hubo una falla y pararon la máquina pero dejaron el químico adentro.\n\n"
            "Para que no se enfriara, le metieron vapor directo durante 8 horas. Nadie midió el pH que se volvió ácido como una batería.\n\n"
            "El nitrato de amonio ácido y recalentado entró en reacción en cadena y estalló con la fuerza de 20 toneladas de dinamita, matando a 4 operarios.\n\n"
            "¿La lección de Focus HSE? Jamás calientes un químico estancado sin agitación ni control automático de pH. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El trece de diciembre de mil novecientos noventa y cuatro, en la planta de productos químicos y fertilizantes de la empresa Terra Industries, situada en Port Neal, cerca de Sioux City, estado de Iowa, una descomposición térmica explosiva arrasó la unidad de producción de nitrato de amonio, investigada por la Agencia de Protección Ambiental de Estados Unidos y la OSHA.\n\n"
            "En esta instalación, el nitrato de amonio se sintetizaba continuamente neutralizando gas amoníaco anhidro con ácido nítrico concentrado dentro de un reactor neutralizador vertical de gran volumen. Debido a problemas en la unidad de síntesis previa, los operadores detuvieron la alimentación de amoníaco pero dejaron el recipiente lleno con más de veinte mil litros de solución acuosa.\n\n"
            "Con el fin de evitar que la mezcla se cristalizara durante la espera, el personal abrió manualmente una línea de inyección de vapor de alta presión directamente en el fondo del neutralizador. Durante más de ocho horas, el reactor permaneció en ebullición estancada sin agitación mecánica, sin flujo de reposición y sin que se realizaran tomas de muestra analítica de acidez.\n\n"
            "Sin el aporte básico de amoníaco, el pH de la mezcla cayó a niveles extremadamente ácidos por debajo de dos, transformando la solución en un compuesto químicamente inestable e hiperreactivo. Al alcanzar los ciento setenta grados Celsius, el nitrato de amonio inició una reacción exotérmica descontrolada de autodescomposición.\n\n"
            "La sobrepresión rompió el tanque en una detonación fulminante que desintegró el edificio de proceso, cobró la vida de cuatro trabajadores, causó dieciocho heridos graves y destruyó las cañerías de amoníaco de refrigeración contiguas, desatando una fuga química que obligó a evacuar las granjas vecinas.\n\n"
            "El desastre de Port Neal evidenció que los reactores químicos en condición de espera son tan peligrosos como en plena marcha. Calentar sustancias reactivas sin instrumentación redundante y enclavamientos de corte térmico es una falta inaceptable. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial aftermath of the chemical fertilizer plant explosion in Port Neal, Iowa, winter 1994. "
            "A sprawling crater and mangled structural steel beams where a chemical neutralizer vessel once stood surrounded by frost-covered agricultural fields. "
            "Industrial emergency response vehicles with hazardous material crews in Level A chemical protection suits assessing broken ammonia lines in cold morning light. "
            "Authentic gritty documentary realism, bleak winter lighting, 35mm lens."
        )
    },
    {
        "id": "172",
        "logo": "FOCUS HSE",
        "fecha": "14 DICIEMBRE",
        "fechaPublicacion": "2026-12-14",
        "expediente": "Expediente #172",
        "carpeta": "1995-12-14-fuga-butadieno-incendio-explosion-texas-petrochemicals-houston",
        "titular": "LA NUBE PESADA: INCENDIO Y EXPLOSIÓN DE BUTADIENO EN TEXAS PETROCHEMICALS",
        "palabraResaltada": "DETECCIÓN Y CORTE ESD",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Complejo Petroquímico Texas Petrochemicals Corporation (TPC), Houston, Texas, EE.UU. - 1995",
        "tipoRiesgo": "Seguridad de Procesos (PSM) / Hidrocarburos Altamente Inflamables / Detección y Corte ESD",
        "parrafos": [
            "El 14 de diciembre de 1995, en el complejo petroquímico de la empresa Texas Petrochemicals Corporation (TPC) a orillas del canal de navegación de Houston, Texas, una fuga masiva de butadieno e isobutileno gaseoso originó una explosión violenta e incendios masivos que movilizaron a decenas de brigadas industriales y obligaron a evacuar comunidades vecinas.",
            "La fuga se desató por la falla catastrófica de un sello mecánico en una bomba de recirculación de hidrocarburos ligeros C4 en una de las unidades de fraccionamiento. Al ser gases notablemente más pesados que el aire, el butadieno derramado no ascendió a la atmósfera libre, sino que se desplazó a ras del piso formando una densa capa invisible sobre los patios de maniobra hasta encontrar una fuente de ignición en un calentador de fuego directo ubicado a decenas de metros.",
            "La deflagración provocó sobrepresión en recipientes contiguos e incendió múltiples racks de tuberías, tardando horas en ser controlado debido a que las válvulas manuales de aislamiento quedaron envueltas por las llamas. La lección: instalación obligatoria de sellos mecánicos dobles presurizados con fluido barrera en bombas de butadieno, detectores fijos de gas inflamable por barrera infrarroja y válvulas de parada de emergencia (ESD) operables a control remoto."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Sellos mecánicos dobles presurizados (Plan API 53)", "texto": "Utilizar sistemas de sellado de alta confiabilidad con fluido barrera neutro y alarma de fuga para bombas que manejen butadieno o gases licuados."},
            {"icono": "gauge", "titulo": "Detección óptica infrarroja de gases pesados a nivel de piso", "texto": "Distribuir sensores de hidrocarburos a ras de suelo en áreas de bombas para alertar tempranamente antes de que la nube alcance zonas calientes."},
            {"icono": "power", "titulo": "Válvulas de aislamiento de emergencia (ROSOV / ESD)", "texto": "Instalar válvulas motorizadas accionables a distancia desde el cuarto de control para aislar inventarios sin exponer a los operadores al fuego."}
        ],
        "pregunta": "¿Pueden tus operadores aislar remotamente el inventario de una bomba incendiada sin tener que acercarse a cerrar válvulas manuales?",
        "fuente": "Fuente: Reporte Técnico de Incidentes Industriales Mayores de OSHA Region 6 y la Comisión de Calidad Ambiental de Texas (TCEQ) sobre el incendio de Texas Petrochemicals (1996).",
        "guionReel": (
            "El 14 de diciembre de 1995, en Houston, Texas, la petroquímica TPC ardió durante horas por una bomba rota que escupió gas butadieno.\n\n"
            "El sello mecánico de una bomba falló y miles de litros de hidrocarburo salieron a presión. Este gas es más pesado que el aire y no se eleva: repta como una alfombra invisible por el piso.\n\n"
            "La nube avanzó cien metros hasta un horno encendido y explotó en una bola de fuego gigante.\n\n"
            "Nadie pudo cortar el gas porque las válvulas eran manuales y estaban tapadas por las llamas.\n\n"
            "¿La lección de Focus HSE? Usa sellos dobles con alarma, detectores a ras de suelo y válvulas de corte remoto para cortar el combustible sin quemarte. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El catorce de diciembre de mil novecientos noventa y cinco, en el complejo petroquímico de la corporación Texas Petrochemicals, ubicado sobre el corredor industrial de Houston, Texas, una fuga masiva de butadieno e hidrocarburos volátiles desencadenó un incendio y una explosión de magnitud crítica, investigada por la OSHA y autoridades ambientales texanas.\n\n"
            "La emergencia comenzó en la sección de bombas de proceso de la unidad de extracción de monómeros. El sello mecánico simple de una de las bombas principales de recirculación sufrió una fractura por vibración y fatiga de materiales, liberando un chorro presurizado de butadieno líquido que se vaporizó instantáneamente al contacto con la presión atmosférica.\n\n"
            "Debido a que el vapor de butadieno es casi el doble de pesado que el aire atmosférico, la fuga no se dispersó verticalmente, sino que formó una capa densa y concentrada que avanzó reptando sobre el pavimento a lo largo de los callejones de servicio.\n\n"
            "Al alcanzar un calentador de fuego directo ubicado en una unidad adyacente, la mezcla aire-gas detonó en una onda de deflagración que encendió la bomba averiada y los racks de cañerías adyacentes. Los operadores no pudieron mitigar la fuga en sus inicios porque la planta carecía de válvulas de aislamiento operadas por control remoto, obligando a las brigadas a combatir el siniestro con líneas cargadas hasta agotar el inventario del recipiente de succión.\n\n"
            "El incidente de Texas Petrochemicals impulsó la obligatoriedad del estándar API seiscientos ochenta y dos para sellado mecánico en bombas y la instalación de válvulas de corte de accionamiento remoto conocidas como ROSOV. El control de inventarios inflamables exige tecnología de aislamiento a distancia. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic industrial petrochemical complex of Houston, Texas, night scene 1995. "
            "Massive petrochemical fractionating towers and industrial flare stacks reflected in wet asphalt after heavy emergency firefighting water deluge. "
            "Industrial fire brigade trucks with monitor nozzles spraying foam blankets over complex steel pipe networks. Dramatic high-contrast emergency lighting, gritty realism, 35mm lens."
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

    # Gradiente sutil
    for y in range(height):
        alpha = int(255 * (y / height) * 0.45)
        draw.line([(0, y), (width, y)], fill=(2, 6, 23, alpha))

    # Rejilla técnica sutil
    grid_color = (51, 65, 85, 45)
    for x in range(0, width, 80):
        draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, 80):
        draw.line([(0, y), (width, y)], fill=grid_color, width=1)

    # Bordes luminosos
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

    # Header de Focus HSE
    draw.text((120, 120), "FOCUS HSE  |  ARCHIVO HISTÓRICO DE CASOS REALES", fill=(148, 163, 184, 255), font=font_header)

    # Badge de Fecha y Expediente
    badge_bg = (234, 179, 8, 255)
    draw.rounded_rectangle([120, 180, 560, 250], radius=10, fill=badge_bg)
    draw.text((140, 190), f"{historia['fecha']}  •  #{historia['id']}", fill=(15, 23, 42, 255), font=font_badge)

    # Categoría de riesgo
    draw.rectangle([120, 275, 960, 315], fill=(30, 41, 59, 230))
    draw.text((130, 280), f"RIESGO: {historia['tipoRiesgo'].upper()}", fill=(226, 232, 240, 255), font=font_footer)

    # Título principal multilínea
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

    # Etiqueta de lugar/empresa
    curr_y += 20
    draw.text((120, curr_y), f"📍 {historia['etiquetaImagen']}", fill=(148, 163, 184, 255), font=font_sub)

    # Subtítulo preventivo
    curr_y += 60
    draw.text((120, curr_y), f"💡 Lección: {historia['palabraResaltada']} - {historia['subtitulo']}", fill=(203, 213, 225, 255), font=font_sub)

    # Footer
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

    print(f"✓ {SRC_DEV_INDEX_PATH} actualizado exitosamente con Lote 16 (#{historias_procesadas[0]['id']} a #{historias_procesadas[-1]['id']}).")

def main():
    print("Iniciando motor Kokoro para Lote 16 (#163 a #172)...\n")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)

    print("=======================================================")
    print("Iniciando procesamiento de 10 historias del Lote 16 (#163 a #172)")
    print("=======================================================\n")

    historias_procesadas = []

    for h in LOTE_16_DATA:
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

    # Inyección en src_dev/index.html
    inyectar_en_src_dev(historias_procesadas)

    # Ejecutar compilación y ofuscación protegida para producción
    print("\nEjecutando build_protected.js para actualizar index.html en producción...")
    build_cmd = ["node", BUILD_PROTECTED_PATH]
    build_res = subprocess.run(build_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(build_res.stdout)
    if build_res.returncode != 0:
        print(f"⚠️ Advertencia en build_protected: {build_res.stderr}")

    print("\n🎉 ¡LOTE 16 COMPLETADO AL 100%! (Expedientes #163 a #172 procesados e inyectados)\n")

if __name__ == "__main__":
    main()
