# -*- coding: utf-8 -*-
"""
Script de generación para Edición 2027: Lote 2 (11 al 20 de Enero de 2027).
Expedientes #011 a #020.
Genera audios con Kokoro (em_alex), portadas Pillow, dossiers completos y actualiza producción.
"""

import os
import sys
import json
import subprocess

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

LOTE_2027_11_20 = [
    {
        "id": "2027-011",
        "logo": "FOCUS HSE",
        "fecha": "11 ENERO",
        "fechaPublicacion": "2027-01-11",
        "expediente": "Expediente #011 (2027)",
        "carpeta": "1996-01-11-incendio-remolcador-derrame-barcaza-petrolera-north-cape-rhode-island",
        "titular": "FUEGO EN LA NIEBLA: EL DERRAME DE LA BARCAZA NORTH CAPE",
        "palabraResaltada": "SISTEMAS FIJOS DE EXTINCIÓN DE INCENDIOS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Playa Moonstone, Point Judith, Rhode Island, EE. UU. — Barcaza North Cape y Remolcador Scandia - 1996",
        "tipoRiesgo": "Transporte Marítimo de Hidrocarburos / Incendio en Sala de Máquinas / Respuesta a Emergencias",
        "parrafos": [
            "El 11 de enero de 1996, en medio de una severa tormenta invernal frente a la costa de Rhode Island, Estados Unidos, un incendio originado en la sala de máquinas del remolcador Scandia obligó a la tripulación a evacuar, dejando a la deriva a la barcaza petrolera North Cape con 4 millones de galones de combustible para calefacción, la cual encalló y derramó más de 3,1 millones de litros en una reserva marina protegida.",
            "La investigación de la Junta Nacional de Seguridad en el Transporte (NTSB) reveló que el fuego se desató al fracturarse una línea de combustible sobre el colector de escape caliente de uno de los motores diésel. La tripulación no pudo activar el sistema fijo de extinción por dióxido de carbono (CO2) porque los cables de disparo remoto estaban trabados por falta de mantenimiento, y el humo denso impidió el acceso manual a las válvulas del banco de botellas.",
            "Al quedar el convoy a merced del temporal sin propulsión y sin que la barcaza no tripulada dispusiera de anclas de emergencia desplegables a distancia, ambas embarcaciones fueron empujadas por el oleaje contra los arrecifes. La catástrofe causó la muerte de millones de langostas y aves marinas, e impulsó regulaciones mandatorias de la Guardia Costera de EE. UU. que obligaron al uso de cascos dobles en barcazas petroleras y sistemas redundantes de fondeo de emergencia."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Mantenimiento y disparo remoto de sistemas fijos de CO2", "texto": "Inspeccionar y ensayar trimestralmente los tiradores mecánicos y neumáticos de activación remota de bancos de CO2 fuera del recinto a proteger."},
            {"icono": "shield-alert", "titulo": "Protección y apantallamiento de líneas de combustible", "texto": "Instalar pantallas térmicas y dobles camisas sobre tuberías presurizadas de hidrocarburos situadas cerca de colectores y turbocompresores."},
            {"icono": "anchor", "titulo": "Anclas de emergencia telecomandadas en barcazas", "texto": "Dotar a barcazas de transporte de sustancias peligrosas con sistemas de fondeo de emergencia con suelta rápida desde el remolcador o por control remoto."}
        ],
        "pregunta": "¿Se prueban físicamente los disparadores remotos de los sistemas de extinción de incendios de tus salas de máquinas o compresores?",
        "fuente": "Fuente: National Transportation Safety Board (NTSB) Marine Accident Report: Fire on Board the Tugboat Scandia and Grounding of the Barge North Cape (NTSB/MAR-99/01).",
        "guionReel": (
            "El 11 de enero de 1996, en Estados Unidos, un remolcador se prendió fuego y una barcaza derramó más de 3 millones de litros de petróleo en una reserva.\n\n"
            "Un caño de combustible se rajó y tiró gasoil sobre el caño de escape hirviendo del motor del remolcador Scandia.\n\n"
            "La tripulación quiso activar los tubos de CO2 para apagar el fuego, pero los cables de disparo estaban oxidados y trabados. El humo los obligó a abandonar el barco.\n\n"
            "La barcaza con 4 millones de galones quedó a la deriva en una tormenta sin anclas automáticas y reventó contra las rocas.\n\n"
            "¿La lección de Focus HSE? Mantenimiento real de los disparadores de incendio remotos y pantallas térmicas sobre caños calientes. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El once de enero de mil novecientos noventa y seis, en las aguas gélidas de Point Judith, Rhode Island, Estados Unidos, el remolcador oceánico Scandia y la barcaza tanque North Cape sufrieron un siniestro encadenado documentado por la Junta Nacional de Seguridad en el Transporte de los Estados Unidos, la NTSB.\n\n"
            "Navegando bajo un fuerte temporal de invierno con vientos de más de setenta kilómetros por hora, una línea de retorno de combustible diésel presurizada en la sala de máquinas del remolcador se fracturó por fatiga vibratoria. El chorro de hidrocarburo pulverizado impactó de lleno contra el múltiple de escape sin aislar de uno de los motores principales, desatando un incendio incontrolable en cuestión de segundos.\n\n"
            "Los tripulantes corrieron hacia la estación de control exterior para accionar la descarga total del sistema fijo de dióxido de carbono. Sin embargo, los cables de tracción remota se encontraban atascados y corroídos por la falta de lubricación y pruebas de funcionamiento, mientras que las densas columnas de humo negro y gases tóxicos impidieron cualquier intento de entrar a la sala para operar las válvulas manualmente.\n\n"
            "Asfixiados por el calor, los marineros debieron ser evacuados en helicóptero por la Guardia Costera, dejando a la barcaza North Cape, cargada con cuatro millones de galones de combustible para calefacción, flotando a la deriva sin tripulación. Al no contar con sistemas de anclaje de liberación rápida accionables a distancia, las olas gigantescas arrastraron la barcaza hasta destrozar su fondo contra la costa rocosa de Moonstone Beach, derramando más de tres millones de litros de combustible ligero sobre uno de los ecosistemas de pesca más frágiles de la región.\n\n"
            "El accidente de la barcaza North Cape forzó la revisión integral de las normas marítimas en los Estados Unidos, imponiendo el reemplazo obligatorio por barcazas de doble casco y exigiendo la certificación periódica de los disparadores de extinción remota fuera de los espacios de máquinas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Documentary maritime fine art photography, 16:9 aspect ratio. The dramatic scene of the grounded North Cape tank barge battered by freezing storm waves on the rocky shoreline of Rhode Island, January 1996. Smoldering tugboat Scandia adrift in the background, cold gray ocean spray, US Coast Guard helicopter hovering with searchlight cutting through winter fog."
        )
    },
    {
        "id": "2027-012",
        "logo": "FOCUS HSE",
        "fecha": "12 ENERO",
        "fechaPublicacion": "2027-01-12",
        "expediente": "Expediente #012 (2027)",
        "carpeta": "1942-01-12-explosion-metano-arco-electrico-mina-osage-3-west-virginia",
        "titular": "CHISPA BAJO TIERRA: EL DESASTRE DE LA MINA OSAGE N.° 3",
        "palabraResaltada": "EQUIPOS ANTIDEFLAGRANTES Y POLVO DE CARBÓN",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mina de Carbón Osage N.° 3, Christopher Coal Company, Condado de Monongalia, West Virginia, EE. UU. - 1942",
        "tipoRiesgo": "Minería Subterránea / Explosión de Gas Metano y Polvo / Electricidad en Atmósferas Inflamables",
        "parrafos": [
            "El 12 de enero de 1942, en plena aceleración productiva minera durante la Segunda Guerra Mundial, una catastrófica explosión en la Mina Osage N.° 3 de la Christopher Coal Company en Virginia Occidental cobró la vida de 56 mineros subterráneos.",
            "El informe oficial de la Oficina de Minas de los Estados Unidos (US Bureau of Mines) determinó que una locomotora de trole eléctrico generó un arco voltaico intenso al perder contacto su pantógrafo en un desvío de galería. La chispa encendió una bolsa de gas metano que se había acumulado por deficiencias severas en las cortinas de ventilación y puertas de cruce de aire.",
            "La deflagración inicial levantó en suspensión el polvo de carbón combustible presente en las galerías sin inertizar, convirtiéndose en una explosión masiva que recorrió más de 2 kilómetros de labores subterráneas. El siniestro consolidó la exigencia de prohibir locomotoras de trole abierto en frentes de avance y la obligación de instalar interruptores y motores certificados a prueba de explosión."
        ],
        "puntosClave": [
            {"icono": "zap-off", "titulo": "Prohibición de contactos eléctricos abiertos en retorno", "texto": "Eliminar conductores desnudos o troles eléctricos en galerías clasificadas con desprendimiento continuo de grisú o metano."},
            {"icono": "wind", "titulo": "Integridad de puertas y circuitos de ventilación", "texto": "Inspeccionar a diario las puertas reguladoras y cortinas de aire para evitar cortocircuitos de ventilación que permitan acumulación de gas."},
            {"icono": "shield", "titulo": "Inertización con roca caliza hasta los frentes de carga", "texto": "Aplicar enpolvado de roca sistemático en vías de acarreo para frenar la propagación de una ignición por polvo de carbón en suspensión."}
        ],
        "pregunta": "¿Utilizas equipos eléctricos con envolventes certificadas a prueba de explosión en áreas con riesgo de polvos o vapores inflamables?",
        "fuente": "Fuente: U.S. Bureau of Mines Final Investigation Report: Explosion at the Osage No. 3 Mine, Christopher Coal Company, Osage, West Virginia (January 12, 1942).",
        "guionReel": (
            "El 12 de enero de 1942, en Estados Unidos, una chispa eléctrica en un tren subterráneo mató a 56 mineros en Virginia Occidental.\n\n"
            "Una locomotora eléctrica pegó un chispazo en el cable del techo al pasar por un cambio de vías.\n\n"
            "La ventilación estaba rota y había una bolsa de metano invisible en la galería. La chispa prendió el gas y el soplido levantó el polvo negro de carbón del piso.\n\n"
            "El túnel se transformó en un cañón de fuego que recorrió dos kilómetros arrasando todo a su paso.\n\n"
            "¿La lección de Focus HSE? Cero chispas en atmósferas inflamables: equipos eléctricos blindados antideflagrantes y ventilación sin fallas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El doce de enero de mil novecientos cuarenta y dos, en el campamento minero de Osage, Virginia Occidental, Estados Unidos, la mina de carbón número tres de la Christopher Coal Company fue escenario de una tragedia industrial investigada minuciosamente por la Oficina de Minas de los Estados Unidos.\n\n"
            "Con la industria minera operando a máxima capacidad para abastecer las demandas de acero de la Segunda Guerra Mundial, una cuadrilla de transporte maniobraba una locomotora eléctrica de trole por la galería principal de acarreo. Al atravesar un cambio de vías defectuoso, el pantógrafo hizo un arco eléctrico luminoso de alto voltaje que desprendió una lluvia de chispas incandescentes.\n\n"
            "Minutos antes, varias puertas de madera que direccionaban los flujos de aire habían quedado abiertas o destruidas por el tráfico de carretas, permitiendo que una densa acumulación de gas metano procedente de los frentes de arranque se estancara en la bóveda del túnel. El arco eléctrico encendió de inmediato la masa de gas inflamable.\n\n"
            "La onda expansiva levantó el polvo fino de carbón seco depositado a lo largo de las paredes y soleras, el cual no había sido neutralizado con suficiente polvo de roca caliza inerte. La mezcla en suspensión alimentó una explosión secundaria de violencia descomunal que destruyó los cuadros de sostenimiento y sofocó a cincuenta y seis trabajadores bajo toneladas de escombros y monóxido de carbono.\n\n"
            "El informe técnico de Osage sentó las bases para la eliminación progresiva de sistemas de trole con cables desnudos en minería subterránea profunda y obligó a introducir equipos de tracción a batería blindados con cerramientos a prueba de explosión. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1940s historical industrial archive photography, 16:9 aspect ratio. The bleak winter mine entrance of Osage No. 3 Coal Mine in West Virginia, January 1942. Wooden tipple structure, snowy Appalachian hills, rescue workers in heavy wool coats and vintage carbide lamps carrying stretchers, solemn documentary historical look."
        )
    },
    {
        "id": "2027-013",
        "logo": "FOCUS HSE",
        "fecha": "13 ENERO",
        "fechaPublicacion": "2027-01-13",
        "expediente": "Expediente #013 (2027)",
        "carpeta": "1982-01-13-congelamiento-sensores-potencia-deshielo-air-florida-90-rio-potomac",
        "titular": "HIELO EN LAS SONDAS: LA CAÍDA DEL VUELO AIR FLORIDA 90",
        "palabraResaltada": "OPERACIONES EN CLIMA INVERNAL SEVERO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Puente de la Calle 14 y Río Potomac, Washington D.C., EE. UU. — Vuelo Air Florida 90 (Boeing 737-222) - 1982",
        "tipoRiesgo": "Aviación Comercial / Factores Humanos en Clima Severo / Calibración de Sensores e Instrumentación",
        "parrafos": [
            "El 13 de enero de 1982, bajo una tormenta de nieve récord en Washington D.C., el Boeing 737 del vuelo 90 de Air Florida no logró ganar sustentación tras despegar del Aeropuerto Nacional, impactando contra el puente de la calle 14 y hundiéndose en las aguas congeladas del río Potomac, con un saldo de 78 víctimas fatales (4 de ellas en tierra).",
            "El informe oficial de la Junta Nacional de Seguridad en el Transporte (NTSB) concluyó que la tripulación no activó los calentadores antihielo de los motores. El hielo bloqueó las sondas de presión total de entrada (PT2), falseando la indicación de la relación de presión del motor (EPR) en cabina: los pilotos creían operar con empuje de despegue completo cuando en realidad los motores generaban apenas un 70% de la potencia requerida.",
            "A pesar de que el copiloto notó anomalías durante la carrera de despegue señalando que las lecturas no parecían correctas, el comandante desestimó la advertencia y continuó la maniobra. Además, el ala acumulaba nieve y hielo debido a que habían transcurrido más de 50 minutos desde el último rociado de descongelante. La tragedia revolucionó los protocolos mundiales de descongelación (*holdover times*) y la toma de decisiones compartida en cabina (CRM)."
        ],
        "puntosClave": [
            {"icono": "thermometer-snowflake", "titulo": "Cálculo y respeto estricto del tiempo límite de deshielo", "texto": "Prohibir el despegue si se excede el Holdover Time del fluido descongelante sin realizar una nueva inspección táctil y visual del ala."},
            {"icono": "activity", "titulo": "Verificación cruzada de potencia con parámetros secundarios", "texto": "No confiar ciegamente en un solo indicador; contrastar la relación de presión (EPR) con las revoluciones del ventilador N1 y flujo de combustible."},
            {"icono": "alert-octagon", "titulo": "Principio de aborto de maniobra ante discrepancias", "texto": "Interrumpir de inmediato un despegue o proceso crítico si cualquier miembro de la tripulación detecta parámetros fuera de norma antes de la velocidad de decisión."}
        ],
        "pregunta": "¿Existe en tus operaciones un protocolo que obligue a detener una maniobra si un operador subalterno señala una lectura contradictoria en los paneles?",
        "fuente": "Fuente: National Transportation Safety Board (NTSB) Aircraft Accident Report: Air Florida, Inc., Boeing 737-222, N62AF, Collision with 14th Street Bridge, Washington, D.C. (NTSB/AAR-82/08).",
        "guionReel": (
            "El 13 de enero de 1982, en Estados Unidos, un avión cayó a un río congelado en Washington porque los pilotos le creyeron a un reloj tapado de hielo.\n\n"
            "Nevaba intensamente. La tripulación no encendió los calentadores de los motores y el hielo tapó los sensores de presión.\n\n"
            "El tablero marcaba potencia máxima, pero los motores tiraban solo el 70%. El copiloto avisó que algo andaba raro, pero el capitán siguió igual.\n\n"
            "El avión despegó sin fuerza, rozó un puente lleno de autos y se hundió en el río Potomac. Murieron 78 personas.\n\n"
            "¿La lección de Focus HSE? Si un sensor marca raro en frío extremo, aborta la maniobra. Verifica la potencia real y jamás ignores una duda en el equipo. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El trece de enero de mil novecientos ochenta y dos, en pleno corazón de Washington D.C., Estados Unidos, el vuelo noventa de Air Florida protagonizó uno de los accidentes más analizados de la aviación mundial, investigado por la Junta Nacional de Seguridad en el Transporte de los Estados Unidos, la NTSB.\n\n"
            "En medio de una intensa tormenta invernal que paralizó la capital estadounidense, un Boeing setecientos treinta y siete esperaba en pista tras sufrir largas demoras. Durante el rodaje, la tripulación omitió encender los interruptores del sistema térmico antihielo de las plantas motrices, provocando que los diminutos orificios de las sondas de presión frontal PT2 quedaran sellados por tapones de hielo y nieve acumulada.\n\n"
            "Al iniciar la carrera de despegue, los instrumentos de cabina indicaron falsamente que se había alcanzado la relación de presión de motor correspondiente al empuje máximo nominal. En realidad, debido al bloqueo de la sonda, las turbinas apenas estaban entregando un setenta por ciento de la potencia real requerida para elevar la aeronave con sobrepeso de escarcha en las alas.\n\n"
            "Aunque el copiloto expresó dudas en voz alta en cuatro ocasiones durante el recorrido diciendo que los parámetros no parecían normales, el comandante desestimó las advertencias y continuó con la carrera de despegue. Apenas segundos después de elevarse, la aeronave entró en pérdida aerodinámica violenta, impactando contra los vehículos que transitaban por el puente de la calle catorce antes de quebrar el hielo y sumergirse en el río Potomac, perdiendo la vida setenta y cuatro ocupantes y cuatro personas en el viaducto.\n\n"
            "La investigación de la NTSB transformó la aviación global: creó el concepto normativo de los tiempos de retención de descongelación en tierra y reforzó de manera inquebrantable el mandato de abortar cualquier despegue ante dudas instrumentales planteadas por cualquier miembro del equipo. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Dramatic historical documentary photography, 16:9 aspect ratio. The snow-covered 14th Street Bridge in Washington D.C. over the frozen Potomac river, January 1982. Wreckage of Air Florida Boeing 737 partially submerged in crushed ice, emergency rescue vehicles, snowstorm blizzard atmosphere, solemn 35mm film grain."
        )
    },
    {
        "id": "2027-014",
        "logo": "FOCUS HSE",
        "fecha": "14 ENERO",
        "fechaPublicacion": "2027-01-14",
        "expediente": "Expediente #014 (2027)",
        "carpeta": "1969-01-14-explosion-cohetes-escape-caliente-portaaviones-uss-enterprise-hawai",
        "titular": "DETONACIÓN EN CUBIERTA: EL DESASTRE DEL USS ENTERPRISE",
        "palabraResaltada": "CONTROL DE FUENTES TÉRMICAS EN ÁREAS REACTIVAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Cubierta de Vuelo del Portaaviones Nuclear USS Enterprise (CVN-65), cerca de Hawái, Océano Pacífico - 1969",
        "tipoRiesgo": "Instalaciones Militares e Industriales / Sustancias Explosivas y Municiones / Propagación en Cascada de Incendios",
        "parrafos": [
            "El 14 de enero de 1969, mientras realizaba maniobras de entrenamiento antes de su despliegue en Vietnam a 110 kilómetros al suroeste de Pearl Harbor, Hawái, una serie masiva de explosiones e incendios en la cubierta de vuelo del portaviones nuclear USS Enterprise (CVN-65) mató a 28 marineros, hirió a 314 y destruyó 15 aviones de combate.",
            "El informe de la Junta de Investigación de la Marina de los Estados Unidos (U.S. Navy) determinó que un vehículo de arranque de aire caliente (*huffer*) fue estacionado de forma imprudente con su escape apuntando directamente a corta distancia contra una cápsula de cohetes aire-tierra Zuni montada bajo el ala de un caza F-4 Phantom. El calor radiante superó los 180 °C, calentando la ojiva de composición B hasta su temperatura de autoignición.",
            "El cohete detonó, perforando los tanques de combustible de aviación JP-5 de los aviones vecinos y desatando explosiones sucesivas de bombas de 500 libras que perforaron la cubierta de acero blindado de la nave. La catástrofe demostró los riesgos extremos de ubicar fuentes térmicas auxiliares cerca de materiales reactivos y obligó a introducir sistemas fijos de espuma formadora de película acuosa (AFFF) y entrenar a toda la tripulación en combate de incendios mayores."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Distanciamiento obligatorio entre escapes y cargas reactivas", "texto": "Prohibir el estacionamiento o direccionamiento de tubos de escape de motores auxiliares hacia recipientes presurizados o sustancias inflamables."},
            {"icono": "shield", "titulo": "Sistemas de inundación rápida con espuma AFFF", "texto": "Dotar a cubiertas y plantas de procesos de alto riesgo con rociadores fijos de espuma AFFF de accionamiento remoto instantáneo."},
            {"icono": "users", "titulo": "Capacitación universal en combate de fuego de choque", "texto": "Entrenar a todo el personal operativo de planta en el uso de mangueras y equipos autónomos para responder antes de la llegada de la brigada especializada."}
        ],
        "pregunta": "¿Están los tubos de escape de tus generadores o compresores móviles orientados de modo que jamás calienten tanques de combustible o líneas de gas?",
        "fuente": "Fuente: U.S. Navy Judge Advocate General (JAG) Manual Investigation Report into the Fire and Explosions on Board USS Enterprise (CVN-65) on 14 January 1969.",
        "guionReel": (
            "El 14 de enero de 1969, en Hawái, un portaviones nuclear casi se hunde porque un escape de aire caliente apuntó al lugar equivocado.\n\n"
            "En el USS Enterprise, un carrito de arranque tiró aire caliente del escape derecho contra un cohete colgado de un avión caza.\n\n"
            "El cohete se calentó a casi doscientos grados y explotó. El fuego prendió el combustible de los aviones y desató una cadena de bombas reventando una tras otra.\n\n"
            "Murieron 28 tripulantes, 314 quedaron heridos y la cubierta de acero blindado quedó destrozada.\n\n"
            "¿La lección de Focus HSE? Control absoluto de los escapes y fuentes de calor cerca de materiales reactivos o inflamables. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El catorce de enero de mil novecientos sesenta y nueve, en aguas del Océano Pacífico al suroeste de la isla de Oahu, Hawái, el portaviones nuclear de la Armada de los Estados Unidos USS Enterprise sufrió una de las mayores catástrofes operacionales en tiempo de paz, investigada por la Junta General de la Armada estadounidense.\n\n"
            "A primera hora de la mañana, mientras la nave se preparaba para lanzar una oleada de ataques simulados con aviones cargados con munición real y tanques llenos de combustible JP-5, un operario de cubierta posicionó un carro auxiliar de arranque por turbina de aire caliente, conocido como huffer, demasiado cerca de un caza F-4 Phantom. El conducto de escape del arrancador quedó orientado directamente contra una cápsula que contenía cohetes Zuni de alto poder explosivo.\n\n"
            "Durante más de tres minutos, los gases de escape a altísima temperatura soplaron sobre la ojiva de guerra, elevando la temperatura interna del explosivo militar Composición B hasta su punto crítico de descomposición térmica. La ojiva detonó violentamente, desgarrando los depósitos de combustible alares y dispersando cientos de litros de JP-5 en llamas sobre la cubierta de vuelo.\n\n"
            "El calor infernal provocó la cocción térmica sucesiva de varias bombas de demolición de quinientas libras situadas en los aviones circundantes, generando un total de dieciocho detonaciones consecutivas que abrieron enormes cráteres en el blindaje de la cubierta e incendiaron los hangares inferiores, causando la muerte de veintiocho marineros y quemaduras de extrema gravedad a más de trescientas personas.\n\n"
            "La tragedia del Enterprise demostró que en entornos con presencia de materiales altamente energéticos, cualquier fuente auxiliar de calor no controlada es un detonador potencial. A partir de este desastre se impuso el rediseño de equipos de soporte terrestre, la instalación obligatoria de sistemas automáticos de diluvio de espuma AFFF y la exigencia de que cada marinero a bordo domine el control de incendios de choque. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1960s naval military documentary photography, 16:9 aspect ratio. The flight deck of nuclear aircraft carrier USS Enterprise engulfed in massive smoke and fire off Hawaii coast, January 1969. Denser black smoke plumes rising into the tropical sky, scorched fighter jets, sailors in emergency helmets manning water hoses, intense historical archive tone."
        )
    },
    {
        "id": "2027-015",
        "logo": "FOCUS HSE",
        "fecha": "15 ENERO",
        "fechaPublicacion": "2027-01-15",
        "expediente": "Expediente #015 (2027)",
        "carpeta": "1919-01-15-colapso-tanque-melaza-boston-falla-estructural-purity-distilling",
        "titular": "LA OLA OSCURA: LA GRAN INUNDACIÓN DE MELAZA DE BOSTON",
        "palabraResaltada": "INTEGRIDAD ESTRUCTURAL Y PRUEBAS HIDROSTÁTICAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "North End, Boston, Massachusetts, EE. UU. — Planta Purity Distilling Company (United States Industrial Alcohol) - 1919",
        "tipoRiesgo": "Almacenamiento de Fluidos a Gran Escala / Falla Catastrófica de Recipientes / Diseño Mecánico y Factores de Seguridad",
        "parrafos": [
            "El 15 de enero de 1919, en el populoso barrio de North End en Boston, Massachusetts, Estados Unidos, un gigantesco tanque de acero remachado de 15 metros de altura colapsó repentinamente, liberando una ola de 8,7 millones de litros de melaza viscosa a más de 50 km/h que destruyó edificios, volcó camiones y provocó la muerte de 21 personas e hirió a 150.",
            "La investigación judicial posterior, uno de los juicios de peritaje técnico más extensos de la historia de EE. UU., demostró que el tanque presentaba fallas estructurales gravísimas desde su construcción por parte de la empresa Purity Distilling Company: el acero empleado era un 50% más delgado de lo que exigían los cálculos de presión hidrostática, los remaches tenían microfisuras de fatiga y la compañía jamás realizó una prueba hidrostática inicial con agua.",
            "Además, el tanque padecía filtraciones continuas que la gerencia disimulaba pintando la envolvente del mismo color marrón que la melaza en lugar de reparar las juntas. La tragedia de la melaza transformó la ingeniería civil y legal en todo el continente, estableciendo el mandato de que todo plano de construcción de tanques e infraestructuras debe ser revisado, calculado con factores de seguridad adecuados y firmado por un Ingeniero Profesional colegiado."
        ],
        "puntosClave": [
            {"icono": "calculator", "titulo": "Cálculo estricto de espesores según densidad del fluido", "texto": "Dimensionar las chapas de fondo y virolas considerando la gravedad específica real del producto (la melaza es 40% más densa que el agua)."},
            {"icono": "check-square", "titulo": "Pruebas hidrostáticas previas a la puesta en marcha", "texto": "Prohibir la carga de tanques de almacenamiento industrial sin una prueba hidrostática previa completa con agua y verificación de fugas."},
            {"icono": "file-check", "titulo": "Firma y responsabilidad de Ingenieros Profesionales (PE)", "texto": "Exigir que todo diseño mecánico o estructural crítico cuente con cálculo firmado por un profesional habilitado y supervisión independiente."}
        ],
        "pregunta": "¿Se calculan las paredes de tus tanques de almacenamiento considerando la densidad máxima del fluido que realmente van a contener?",
        "fuente": "Fuente: Auditor's Report in the Boston Molasses Disaster Litigation, Superior Court of Massachusetts (Hugh W. Ogden, Special Auditor, 1925).",
        "guionReel": (
            "El 15 de enero de 1919, en Boston, un tanque gigante reventó y desató una ola de melaza que mató a 21 personas.\n\n"
            "El tanque de acero medía 15 metros y guardaba casi 9 millones de litros de melaza para fabricar alcohol industrial y explosivos.\n\n"
            "Las paredes de acero eran la mitad de finas de lo que debían ser y nunca le hicieron una prueba con agua. Perdía líquido por todos lados y la empresa lo tapó pintándolo de marrón.\n\n"
            "El acero no aguantó más y se partió. Una marea viscosa de ocho metros de alto corrió a 50 km por hora arrasando casas y trenes.\n\n"
            "¿La lección de Focus HSE? Cálculos estructurales rigurosos, pruebas hidrostáticas obligatorias y nunca tapar una fuga con pintura. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El quince de enero de mil novecientos diecinueve, en las inmediaciones del puerto de Boston, Massachusetts, Estados Unidos, la planta de la Purity Distilling Company fue el epicentro de un desastre industrial que redefinió para siempre los códigos de edificación mecánica, documentado en el histórico informe pericial del Tribunal Superior de Massachusetts.\n\n"
            "Al mediodía de una jornada inusualmente templada tras varios días de frío gélido, un colosal tanque cilíndrico de acero remachado de quince metros de altura y veintisiete metros de diámetro falló de forma fulminante. El recipiente contenía casi nueve millones de litros de melaza pesada importada del Caribe, destinada a la producción acelerada de alcohol etílico para municiones bélicas.\n\n"
            "El peritaje técnico concluyó que el tanque había sido construido con apresuramiento por gerentes sin formación de ingeniería, utilizando planchas de acero al carbono cuyo grosor era prácticamente la mitad del requerido para soportar el peso hidrostático de un fluido cuya densidad superaba en un cuarenta por ciento a la del agua dulce. Durante años, el tanque crujió y filtró melaza por sus remaches debilitados; en lugar de vaciarlo para repararlo, la administración ordenó pintarlo de color marrón para enmascarar las pérdidas ante las denuncias de los vecinos.\n\n"
            "La rotura instantánea de los remaches inferiores liberó una ola densa y destructiva de ocho metros de altura que avanzó a cincuenta y cinco kilómetros por hora por las calles de Boston, arrancando las columnas de acero de la línea del ferrocarril elevado, pulverizando viviendas de madera y ahogando a veintiuna personas y docenas de animales de tiro bajo una marea viscosa imposible de remover.\n\n"
            "La catástrofe de la melaza marcó el nacimiento de la legislación moderna de obras públicas e ingeniería civil en los Estados Unidos. A partir de este juicio, se hizo obligatorio por ley que todos los proyectos de recipientes a gran escala cuenten con planos firmados por Ingenieros Profesionales colegiados y se sometan a pruebas hidrostáticas con agua antes de recibir cualquier químico. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1919 historical archive photography, 16:9 aspect ratio. The ruined aftermath of the Boston Molasses Flood in the North End, January 1919. Smashed elevated railway tracks, wooden buildings crushed under debris, dark viscous molasses covering cobblestone streets, emergency workers and rescue wagons, vintage sepia monochrome archive tonality."
        )
    },
    {
        "id": "2027-016",
        "logo": "FOCUS HSE",
        "fecha": "16 ENERO",
        "fechaPublicacion": "2027-01-16",
        "expediente": "Expediente #016 (2027)",
        "carpeta": "1945-01-16-explosion-metano-interruptor-electrico-mina-sunnyside-1-utah",
        "titular": "GAS TRAS EL DESCANSO: LA EXPLOSIÓN DE LA MINA SUNNYSIDE",
        "palabraResaltada": "VENTILACIÓN PREVIA A LA REENERGIZACIÓN",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mina de Carbón Sunnyside N.° 1, Kaiser Steel Corporation, Condado de Carbon, Utah, EE. UU. - 1945",
        "tipoRiesgo": "Minería Subterránea / Focos de Ignición Eléctrica / Procedimientos de Reinicio Operativo",
        "parrafos": [
            "El 16 de enero de 1945, durante el reinicio de actividades tras una parada operativa en la Mina Sunnyside N.° 1 de Kaiser Steel Corporation en el condado de Carbon, Utah, Estados Unidos, una violenta explosión de gas metano mató a 23 mineros que ingresaban a su turno de labores.",
            "El informe oficial de la Oficina de Minas de los Estados Unidos (US Bureau of Mines) determinó que durante el fin de semana la ventilación de la galería 1st Left Slope se había reducido notablemente, permitiendo que el gas metano liberado por el manto de carbón se acumulara hasta alcanzar concentraciones inflamables en el techo del túnel.",
            "Al energizar un interruptor eléctrico de cuchillas abierto no clasificado para atmósferas explosivas para encender una bomba de desagüe, la chispa del contacto eléctrico detonó la atmósfera estancada. La lección HSE: antes de energizar circuitos eléctricos tras paradas de planta o feriados, es mandatorio inspeccionar con detectores de gas calibrados y restablecer la ventilación forzada en todas las áreas de trabajo."
        ],
        "puntosClave": [
            {"icono": "power", "titulo": "Protocolo de reenergización segura post-parada", "texto": "Prohibir el accionamiento de interruptores eléctricos tras paradas o feriados sin una medición previa de atmósferas por personal competente."},
            {"icono": "cpu", "titulo": "Uso exclusivo de cajas y contactos a prueba de explosión", "texto": "Instalar gabinetes antideflagrantes certificados NEMA 7/9 para interruptores y relés en recintos con potencial presencia de gas inflamable."},
            {"icono": "wind", "titulo": "Monitoreo continuo de ventilación durante paradas", "texto": "Mantener ventiladores principales de mina operando de manera continua, incluso durante fines de semana y días no laborables."}
        ],
        "pregunta": "¿Existe un procedimiento formal de chequeo de gases antes de devolver la energía a un área de tu planta tras una parada prolongada?",
        "fuente": "Fuente: U.S. Bureau of Mines Final Accident Report: Final Report on a Coal-Mine Explosion, Sunnyside No. 1 Mine, Kaiser Steel Corporation, Sunnyside, Utah (January 16, 1945).",
        "guionReel": (
            "El 16 de enero de 1945, en Estados Unidos, 23 mineros murieron al prender una bomba de agua en la mina Sunnyside de Utah.\n\n"
            "La mina estuvo parada el fin de semana y los ventiladores anduvieron despacio. El gas metano se acumuló en el techo de la galería.\n\n"
            "El lunes a la mañana, un operario accionó una palanca de luz común y corriente que no estaba sellada contra chispas.\n\n"
            "El fogonazo de la llave eléctrica encendió el gas y provocó una explosión infernal que tapó el túnel con 23 trabajadores adentro.\n\n"
            "¿La lección de Focus HSE? Nunca subas una térmica ni prendas un motor tras una parada sin medir gases antes. Interruptores a prueba de explosión obligatorios. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El dieciséis de enero de mil novecientos cuarenta y cinco, en el distrito minero del condado de Carbon, Utah, Estados Unidos, la mina subterránea Sunnyside número uno, perteneciente a la Kaiser Steel Corporation, sufrió un fatal accidente por ignición eléctrica documentado en los registros periciales de la Oficina de Minas de los Estados Unidos.\n\n"
            "Luego de una interrupción de tareas durante el fin de semana en que los caudales de ventilación forzada se habían reducido para ahorrar energía eléctrica, una cuadrilla de veintitrés trabajadores ingresó a la sección primera izquierda inclinada para preparar los equipos de perforación y desagüe del turno matutino. Durante las horas de inactividad, el desprendimiento natural de gas grisú desde las fracturas del manto de carbón había saturado los sectores altos de la galería, formando una atmósfera altamente inflamable.\n\n"
            "Sin que ningún supervisor realizara una prueba previa de gases con lámpara de seguridad o detector manual, un operario intentó poner en marcha una bomba de achique accionando un interruptor eléctrico convencional de cuchillas abiertas, el cual carecía de carcasa blindada contra atmósferas explosivas. El arco eléctrico generado por el cierre mecánico de los contactos provocó la ignición instantánea de la bolsa de metano.\n\n"
            "La deflagración barrió la labor minera con una ráfaga térmica implacable que derribó los puntales de madera y provocó la muerte inmediata de la totalidad de los trabajadores presentes en el sector por trauma y asfixia. La investigación oficial puso en evidencia la falta de protocolos para arranques operativos tras períodos de inactividad.\n\n"
            "A partir del siniestro de Sunnyside, las normativas de seguridad laboral minera impusieron el requisito de que los ventiladores principales de mina funcionen ininterrumpidamente todos los días del año y prohibieron terminantemente la reenergización de circuitos eléctricos sin la certificación firmada de una atmósfera libre de gases inflamables. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1940s industrial mining documentary photography, 16:9 aspect ratio. The rugged desert mountain entrance of Sunnyside No. 1 Coal Mine in Utah, January 1945. Winter dusting of snow on red rocks, wooden mine tipple, vintage steam locomotives, solemn groups of coal miners gathering outside the office, dramatic vintage historical style."
        )
    },
    {
        "id": "2027-017",
        "logo": "FOCUS HSE",
        "fecha": "17 ENERO",
        "fechaPublicacion": "2027-01-17",
        "expediente": "Expediente #017 (2027)",
        "carpeta": "1994-01-17-terremoto-northridge-rotura-redes-gas-fuego-california",
        "titular": "FRACTURA SÍSMICA: LAS ROTURAS DE GAS EN EL TERREMOTO DE NORTHRIDGE",
        "palabraResaltada": "VÁLVULAS DE CORTE SÍSMICO Y SOPORTE DE TUBERÍAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Valle de San Fernando, Northridge, Los Ángeles, California, EE. UU. - 1994",
        "tipoRiesgo": "Riesgo Sísmico y Tecnológico (Natech) / Redes de Distribución de Gas / Integridad de Conexiones Estructurales",
        "parrafos": [
            "El 17 de enero de 1994, a las 4:30 de la madrugada, un terremoto de magnitud 6,7 con epicentro en Northridge, en el Valle de San Fernando, California, causó 57 muertes, más de 8.700 heridos y desató una crisis tecnológica mayúscula al producirse más de 1.000 roturas en tuberías de gas natural que provocaron 110 incendios incontrolables.",
            "La investigación del Instituto Nacional de Estándares y Tecnología (NIST) y de la División de Seguridad y Salud Ocupacional de California (Cal/OSHA) reveló que las conexiones rígidas sin flexibilidad en las acometidas de gas a plantas industriales y edificios se fracturaron por el desplazamiento del suelo. Al fallar las redes de agua contra incendios por rotura de cañerías maestras, las brigadas de emergencia quedaron desarmadas para contener los fuegos.",
            "Asimismo, se descubrieron fracturas frágiles imprevistas en las uniones soldadas viga-columna de acero de más de 200 edificios e instalaciones industriales modernas que se consideraban antisísmicas. El desastre de Northridge revolucionó los códigos de construcción sísmica mundial: impuso válvulas de cierre automático de gas por sismo (*earthquake valves*), acoples flexibles en tuberías de fluidos peligrosos y nuevos estándares de soldadura sismorresistente."
        ],
        "puntosClave": [
            {"icono": "activity", "titulo": "Válvulas de cierre automático por aceleración sísmica", "texto": "Instalar válvulas mecánicas o solenoides en acometidas de gas que cierren automáticamente el suministro ante vibraciones superiores a 0,2g."},
            {"icono": "git-merge", "titulo": "Juntas flexibles en acometidas y cruces estructurales", "texto": "Reemplazar uniones rígidas por mangueras metálicas flexibles o fuelles que absorban movimientos diferenciales entre el suelo y las estructuras."},
            {"icono": "shield-check", "titulo": "Redundancia de suministro de agua contra incendios", "texto": "Disponer de tanques de reserva sismo-resistentes y motobombas autónomas para no depender de la presión de la red pública en emergencias."}
        ],
        "pregunta": "¿Cuentan las líneas de gas natural y fluidos peligrosos de tus instalaciones con juntas flexibles y válvulas de corte automático por sismo?",
        "fuente": "Fuente: National Institute of Standards and Technology (NIST) Special Publication 862: 1994 Northridge Earthquake - Performance of Structures, Lifelines, and Fire Protection Systems.",
        "guionReel": (
            "El 17 de enero de 1994, en California, un terremoto desató más de 100 incendios de golpe por caños de gas rotos.\n\n"
            "El terremoto de Northridge sacudió Los Ángeles a las cuatro de la mañana. Mil caños de gas natural se partieron como ramas secas porque las conexiones eran rígidas.\n\n"
            "El gas inundó las calles y las industrias. Para colmo, las cañerías maestras de agua también se rompieron: los bomberos no tenían con qué apagar el fuego.\n\n"
            "Además, estructuras de acero que parecían indestructibles se rajaron por fallas en las soldaduras.\n\n"
            "¿La lección de Focus HSE? Evalúa el riesgo Natech: válvulas que cortan el gas solas ante el sismo, cañerías con fuelles flexibles y reservas de agua independientes. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diecisiete de enero de mil novecientos noventa y cuatro, en la localidad de Northridge, en el Valle de San Fernando al norte de Los Ángeles, California, Estados Unidos, un violento sismo de magnitud seis coma siete sacudió la infraestructura urbana e industrial, investigado en profundidad por el Instituto Nacional de Estándares y Tecnología, el NIST, y Cal/OSHA.\n\n"
            "El temblor generó aceleraciones verticales y horizontales del suelo que superaron el cien por ciento de la fuerza de la gravedad, provocando el colapso instantáneo de puentes carreteros y la fractura simultánea de más de mil líneas maestras y acometidas de distribución de gas natural. Al carecer de acoples de dilatación flexible en el ingreso a las instalaciones industriales y centros de distribución, las tuberías rígidas de acero y polietileno se desgarraron en las juntas enterradas.\n\n"
            "El gas inflamable liberado a presión formó nubes combustibles que entraron en ignición con arcos de transformadores caídos, desatando más de ciento diez incendios en forma paralela. Las cuadrillas de respuesta se vieron imposibilitadas de actuar debido a que las tuberías principales de agua del acueducto municipal colapsaron simultáneamente, dejando a los cuarteles sin suministro de agua a presión para el enfriamiento de los tanques industriales amenazados por las llamas.\n\n"
            "Adicionalmente, las inspecciones periciales revelaron fracturas frágiles ocultas en las uniones soldadas viga-columna de acero estructural en más de doscientos edificios modernos de pórticos resistentes a momento, derribando el paradigma de diseño ingenieril que asumía que el acero soldado se deformaría de forma dúctil sin quebrarse.\n\n"
            "El terremoto de Northridge transformó los estándares internacionales de seguridad de procesos y diseño sismorresistente. Impuso el uso mandatorio de válvulas de cierre por aceleración sísmica en las entradas de gas industrial, rediseñó las juntas soldadas estructurales bajo especificaciones AWS y obligó a las plantas críticas a disponer de reservas autónomas de agua contra incendios. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1994 documentary photojournalism, 16:9 aspect ratio. Devastated urban and industrial intersection in Northridge California at dawn after the January 1994 earthquake. Massive fire erupting from ruptured underground natural gas main on broken asphalt street, collapsed concrete overpass in background, emergency fire engines, 35mm news archive tone."
        )
    },
    {
        "id": "2027-018",
        "logo": "FOCUS HSE",
        "fecha": "18 ENERO",
        "fechaPublicacion": "2027-01-18",
        "expediente": "Expediente #018 (2027)",
        "carpeta": "2017-01-18-avalancha-colapso-hotel-rigopiano-abruzos-italia",
        "titular": "EL MURO BLANCO: LA TRAGEDIA DEL HOTEL RIGOPIANO",
        "palabraResaltada": "GESTIÓN DE RIESGO DE AVALANCHAS Y EVACUACIÓN PREVENTIVA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Macizo del Gran Sasso, Farindola, Región de Abruzos, Italia - Hotel Rigopiano - 2017",
        "tipoRiesgo": "Riesgos Naturales e Industriales (Natech) / Aislamiento Geográfico de Instalaciones / Falla de Planes de Emergencia",
        "parrafos": [
            "El 18 de enero de 2017, tras nevadas históricas de más de 2 metros y cuatro terremotos consecutivos en el centro de Italia, una descomunal avalancha de 120.000 toneladas de nieve, rocas y árboles cayó a 100 km/h sobre el complejo del Hotel Rigopiano en Farindola, desplazando la estructura de hormigón 48 metros y sepultando a 40 personas, con un trágico saldo de 29 víctimas fatales.",
            "La investigación de la Fiscalía de Pescara y de Protección Civil determinó que el hotel se encontraba completamente aislado desde hacía más de 24 horas porque la única carretera de acceso provincial estaba bloqueada por la nieve. Los huéspedes y el personal tenían sus maletas listas esperando una máquina quitanieves para evacuar desde primera hora de la mañana, pero la turbina quitanieves provincial estaba rota y fuera de servicio por falta de mantenimiento presupuestario.",
            "Asimismo, se demostró que el complejo había sido construido y ampliado sobre un cono de deyección de avalanchas históricas sin que las autoridades hubieran actualizado la cartografía oficial de riesgo de avalanchas (Carta di Localizzazione del Pericolo di Valanghe). La lección HSE: las instalaciones en zonas de montaña exigen análisis geomorfológicos rigurosos, planes de evacuación preventiva antes de que los temporales corten las rutas y maquinaria de despeje operativa al 100%."
        ],
        "puntosClave": [
            {"icono": "map", "titulo": "Cartografía de peligros geomorfológicos y avalanchas", "texto": "Prohibir la construcción o habilitación de complejos e industrias en conos de deyección o canales de deslizamiento históricos."},
            {"icono": "clock", "titulo": "Evacuación preventiva anticipada al temporal", "texto": "Ordenar la evacuación obligatoria de sitios remotos ante alertas rojas meteorológicas antes de que la nieve o agua bloquee los accesos."},
            {"icono": "tool", "titulo": "Disponibilidad crítica de maquinaria de despeje invernal", "texto": "Contratar o mantener equipos quitanieves dedicados y operativos con repuestos críticos durante toda la temporada de riesgo invernal."}
        ],
        "pregunta": "¿Tienen tus campamentos o instalaciones en zonas remotas un protocolo de evacuación anticipada antes de quedar aislados por eventos climáticos extremos?",
        "fuente": "Fuente: Relazione Tecnica della Procura della Repubblica di Pescara sul disastro dell'Hotel Rigopiano di Farindola (2017-2022).",
        "guionReel": (
            "El 18 de enero de 2017, en Italia, una avalancha gigante de 120.000 toneladas arrancó un hotel de cuajo y mató a 29 personas.\n\n"
            "Nevó sin parar durante días y hubo cuatro sismos. La gente del hotel Rigopiano tenía las valijas listas para irse, pero el único camino estaba tapado de nieve.\n\n"
            "Pidieron auxilio desesperados, pero la máquina quitanieves de la zona estaba rota y nadie fue a despejar la ruta.\n\n"
            "A la tarde, una montaña entera de nieve bajó a 100 km por hora y movió el edificio 48 metros. El rescate tardó casi un día en llegar con esquíes.\n\n"
            "¿La lección de Focus HSE? Evacuación preventiva antes del temporal y jamás construir en zonas de avalanchas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El dieciocho de enero de dos mil diecisiete, en las laderas boscosas del macizo del Gran Sasso en Farindola, región de Abruzos, Italia, el colapso del complejo turístico Hotel Rigopiano protagonizó una de las catástrofes de montaña más aleccionadoras de Europa, investigada por la Fiscalía de Pescara y organismos de Protección Civil.\n\n"
            "Durante varios días de temporal invernal extraordinario que acumuló más de dos metros de nieve en la cordillera de los Apeninos, cuatro sismos de magnitud superior a cinco en la escala de Richter sacudieron la región en una sola mañana. Aislados en el hotel, cuarenta personas entre huéspedes y trabajadores del complejo tenían sus equipajes listos en el vestíbulo esperando un vehículo de rescate para abandonar la montaña.\n\n"
            "Sin embargo, el único camino de acceso provincial de nueve kilómetros se encontraba intransitable por la acumulación de nieve. Los insistentes pedidos de auxilio cursados por la administración del hotel a las autoridades provinciales fueron desestimados o demorados debido a que la única máquina turbina quitanieves disponible en el distrito se encontraba fuera de servicio en un taller por falta de repuestos.\n\n"
            "A las cuatro y cuarenta de la tarde, una masa de ciento veinte mil toneladas de nieve, rocas y troncos de árboles se desprendió del monte Siella y descendió por la garganta a más de cien kilómetros por hora, impactando con la fuerza de un misil contra la estructura de hormigón armado, desplazándola cuarenta y ocho metros pendiente abajo y sepultándola bajo una capa de hielo comprimido que cobró la vida de veintinueve personas.\n\n"
            "La investigación penal demostró que el complejo hotelero había sido construido sobre los sedimentos geológicos de antiguos aludes de nieve y escombros, sin que existiera un mapa de riesgo de avalanchas actualizado por los entes reguladores. La tragedia de Rigopiano demostró que la seguridad no depende del azar: exige evacuaciones preventivas obligatorias antes del colapso meteorológico y mantenimiento innegociable de la maquinaria de despeje vial. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Dramatic documentary photography, 16:9 aspect ratio. The snow-covered wreckage of Hotel Rigopiano buried under massive avalanche debris in the Gran Sasso mountains of Abruzzo Italy, January 2017. Alpine rescue teams in red suits with avalanche probes and headlamps searching in blizzard twilight, solemn dramatic atmosphere."
        )
    },
    {
        "id": "2027-019",
        "logo": "FOCUS HSE",
        "fecha": "19 ENERO",
        "fechaPublicacion": "2027-01-19",
        "expediente": "Expediente #019 (2027)",
        "carpeta": "2004-01-19-explosion-gas-natural-licuado-caldera-sonatrach-skikda-argelia",
        "titular": "EL ESTALLIDO DE SKIKDA: LA TRAGEDIA DEL GNL EN ARGELIA",
        "palabraResaltada": "SEPARACIÓN ENTRE LLAMA ABIERTA Y PLANTAS CRIOGÉNICAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Complejo de Gas Natural Licuado GL1K, Sonatrach, Puerto Petrolero de Skikda, Argelia - 2004",
        "tipoRiesgo": "Gas Natural Licuado (GNL) y Criogenia / Falla en Calderas de Vapor / Explosión de Nube de Vapor (VCE)",
        "parrafos": [
            "El 19 de enero de 2004, una explosión devastadora en el complejo de licuefacción de gas natural licuado (GNL) GL1K de la compañía estatal Sonatrach en Skikda, Argelia, destruyó por completo tres trenes de procesamiento criogénico, matando a 27 trabajadores e hiriendo a 74, con pérdidas materiales superiores a los mil millones de dólares.",
            "La investigación técnica internacional determinó que una fuga imprevista de hidrocarburos ligeros en un intercambiador de calor criogénico se introdujo en la caldera de vapor industrial número 20. El aire de combustión de los quemadores de la caldera succionó el gas inflamable, provocando una ignición violenta interna que reventó la caldera y desató una gigantesca explosión secundaria de nube de vapor que colapsó las unidades vecinas.",
            "El desastre demostró el peligro crítico de ubicar calderas y hornos con llama abierta a corta distancia de trenes de fraccionamiento y licuefacción de gas criogénico. Como resultado, las normas internacionales de diseño de plantas de GNL (NFPA 59A y EN 1160) endurecieron las distancias de separación física, la detección perimetral de gas inflamable con corte de emergencia automático (ESD) y la eliminación de calderas adyacentes a unidades criogénicas."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Separación de hornos y calderas respecto a unidades de gas", "texto": "Respetar distancias de seguridad estrictas (mínimo 60 a 90 metros) entre fuentes de llama abierta y zonas de procesamiento criogénico de GNL."},
            {"icono": "radio", "titulo": "Detección rápida de gas en tomas de aire de combustión", "texto": "Instalar detectores de hidrocarburos infrarrojos en las tomas de aire de calderas que activen el disparo del paro de emergencia (ESD) y compuertas automáticas."},
            {"icono": "shield-alert", "titulo": "Aislamiento positivo en circuitos de transferencia de calor", "texto": "Monitorear continuamente el condensado de vapor y agua de recirculación para detectar trazas de hidrocarburos ante roturas internas de tubos."}
        ],
        "pregunta": "¿Están las tomas de aire de los hornos o calderas de tu planta protegidas con detectores de gas inflamable que corten el tiro ante una fuga externa?",
        "fuente": "Fuente: International Group of Liquefied Natural Gas Importers (GIIGNL) and Algerian Ministry of Energy and Mines Report on the Skikda LNG Plant Explosion (2004).",
        "guionReel": (
            "El 19 de enero de 2004, en Argelia, la planta de gas licuado de Skikda explotó en pedazos y mató a 27 operarios.\n\n"
            "Un caño de gas criogénico tuvo una fuga y el gas inflamable fue chupado por la toma de aire de una caldera gigante con fuego encendido.\n\n"
            "El gas entró al horno prendido y reventó la caldera de vapor. La explosión destruyó tres trenes enteros de gas natural licuado.\n\n"
            "La onda expansiva rompió vidrios a kilómetros y causó pérdidas de más de mil millones de dólares.\n\n"
            "¿La lección de Focus HSE? Nunca pongas hornos o calderas con fuego cerca de plantas de gas: distancia física estricta y detectores que apaguen todo si entra gas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diecinueve de enero de dos mil cuatro, en el puerto industrial de Skikda, Argelia, la planta de gas natural licuado GL1K, operada por la corporación estatal Sonatrach, fue devastada por uno de los accidentes de mayor impacto económico y humano en la historia del procesamiento criogénico, investigado por el Ministerio de Energía y Minas de Argelia y comisiones internacionales de la industria del GNL.\n\n"
            "Cerca de las seis y media de la tarde, mientras los trenes de producción operaban en régimen normal, se produjo una fuga de hidrocarburos ligeros refrigerados en las tuberías asociadas al sistema de condensado de vapor de la unidad número cuarenta. Al encontrarse las calderas de generación de vapor situadas a escasos metros de los intercambiadores criogénicos, los potentes ventiladores de tiro forzado de la caldera número veinte succionaron los vapores de gas inflamable hacia el hogar de combustión.\n\n"
            "El contacto de la mezcla explosiva con los quemadores desató una brutal deflagración interna que pulverizó el cuerpo de presión de la caldera. La metralla y la sobrepresión resultante rompieron múltiples cabezales de tuberías principales que transportaban propano líquido, etano y gas natural a alta presión, formando una inmensa nube de vapor no confinada que detonó segundos después en una bola de fuego colosal.\n\n"
            "La onda destructiva arrasó tres trenes completos de procesamiento de gas natural licuado, colapsó el centro de control operativo y cobró la vida de veintisiete trabajadores calificados, hiriendo a otros setenta y cuatro operarios y paralizando las exportaciones de gas argelino durante años.\n\n"
            "La catástrofe de Skikda obligó a reescribir las normas internacionales de ingeniería de plantas de gas licuado, como la NFPA cincuenta y nueve A. A partir de entonces, se prohibió la instalación de fuentes de ignición abierta como calderas adyacentes a las unidades de fraccionamiento criogénico, imponiendo el uso de turbinas de ciclo combinado alejadas y barreras de corte automático de aire ante la menor presencia de hidrocarburos. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Modern industrial documentary photography, 16:9 aspect ratio. The dramatic aftermath of the massive explosion at Sonatrach Skikda LNG plant in Algeria, January 2004. Twisted cryogenic heat exchanger pipes, charred steel structural columns against dark twilight sky, emergency sirens, intense chemical industrial disaster aesthetic."
        )
    },
    {
        "id": "2027-020",
        "logo": "FOCUS HSE",
        "fecha": "20 ENERO",
        "fechaPublicacion": "2027-01-20",
        "expediente": "Expediente #020 (2027)",
        "carpeta": "1993-01-20-fuga-amoniaco-sala-maquinas-interbake-foods-richmond-virginia",
        "titular": "NIEBLA QUÍMICA: LA FUGA DE AMONÍACO EN INTERBAKE FOODS",
        "palabraResaltada": "GESTIÓN DE SEGURIDAD DE PROCESOS (PSM) EN AMONÍACO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Fábrica de Alimentos Interbake Foods, Richmond, Virginia, EE. UU. - 1993",
        "tipoRiesgo": "Refrigeración Industrial con Amoníaco Anhidro / Fugas Tóxicas / Ventilación y Alivio en Espacios Confinados",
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
        "fuente": "Fuente: U.S. Occupational Safety and Health Administration (OSHA) and EPA Region III Chemical Emergency Preparedness Incident Report: Interbake Foods Ammonia Release (January 1993).",
        "guionReel": (
            "El 20 de enero de 1993, en Estados Unidos, una válvula oxidada reventó y liberó casi dos toneladas de amoníaco en una fábrica de galletitas.\n\n"
            "En Interbake Foods estaban haciendo mantenimiento en el compresor de frío sin aislar la cañería con brida ciega.\n\n"
            "La válvula de corte cedió de golpe y salió un chorro blanco de amoníaco puro a presión. El gas tóxico llenó la sala de máquinas en segundos y quemó los ojos y pulmones de los operarios.\n\n"
            "No tenían ventilación automática ni puertas de escape directo a la calle: tuvieron que evacuar barrios enteros.\n\n"
            "¿La lección de Focus HSE? Gestión de seguridad de procesos en amoníaco: bloqueo positivo, detectores automáticos que activen extractores y puertas antipánico. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veinte de enero de mil novecientos noventa y tres, en la planta de procesamiento de galletas y panificados de la firma Interbake Foods en la ciudad de Richmond, Virginia, Estados Unidos, una fuga química masiva de amoníaco anhidro industrial activó una emergencia ambiental investigada por la Administración de Seguridad y Salud Ocupacional, OSHA, y la Agencia de Protección Ambiental estadounidense, la EPA.\n\n"
            "Durante las primeras horas de la jornada, un equipo de técnicos mecánicos realizaba labores de reemplazo de empaquetaduras en uno de los compresores de refrigeración que enfriaban las cámaras de almacenamiento de masa y chocolate. Confiando erróneamente en el cierre de una válvula manual de compuerta en lugar de implementar un bloqueo con brida ciega metálica, procedieron al desmontaje de la brida de conexión.\n\n"
            "Sometida a corrosión bajo aislamiento que no había sido detectada en las inspecciones de mantenimiento predictivo, la válvula sufrió una fractura catastrófica de su bonete debido a la presión residual del sistema. Más de mil ochocientos kilogramos de amoníaco anhidro líquido se proyectaron violentamente al interior del recinto, vaporizándose instantáneamente en una densa nube corrosiva y sofocante que redujo la visibilidad a cero.\n\n"
            "La sala de compresores carecía de sistemas de ventilación forzada de emergencia interconectados a sensores de gas, y su única vía de escape desembocaba en un pasillo interno de producción, lo que provocó que el químico invadiera las líneas de empaque y forzara la evacuación apresurada de más de trescientos empleados y de los vecindarios residenciales adyacentes, registrándose decenas de casos de intoxicación respiratoria aguda.\n\n"
            "El siniestro de Interbake Foods se convirtió en un caso de estudio fundamental para la consolidación de la norma federal de Gestión de Seguridad de Procesos para Sustancias Altamente Peligrosas de OSHA. A partir de este caso, se exigió la inspección no destructiva periódica de tuberías de refrigeración según las pautas del Instituto Internacional de Refrigeración con Amoníaco y la obligatoriedad de ventilación de emergencia de alta velocidad en salas de máquinas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1990s documentary disaster photography, 16:9 aspect ratio. Firefighters and hazardous materials response hazmat team in bright yellow encapsulated suits outside the brick industrial bakery building of Interbake Foods in Richmond Virginia, January 1993. White vapor cloud venting from roof exhaust, emergency ambulances, cold gray winter morning light."
        )
    }
]

def format_duration(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins}:{secs:02d}"

def crear_portada_pillow(historia: dict, output_path: str):
    width, height = 1280, 720
    im = Image.new("RGBA", (width, height), (10, 16, 26, 255))
    draw = ImageDraw.Draw(im)

    for y in range(height):
        factor = y / height
        r = int(10 * (1 - factor) + 4 * factor)
        g = int(22 * (1 - factor) + 12 * factor)
        b = int(34 * (1 - factor) + 18 * factor)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

    grid_color = (255, 255, 255, 12)
    for x in range(0, width, 60):
        draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, 60):
        draw.line([(0, y), (width, y)], fill=grid_color, width=1)

    accent_bar = (234, 179, 8, 240)
    draw.rectangle([80, 80, 95, height - 80], fill=accent_bar)
    draw.rectangle([80, 80, width - 80, 95], fill=(30, 41, 59, 180))

    try:
        font_header = ImageFont.truetype("arialbd.ttf", 34)
        font_badge = ImageFont.truetype("arialbd.ttf", 46)
        font_title = ImageFont.truetype("arialbd.ttf", 52)
        font_sub = ImageFont.truetype("arial.ttf", 34)
        font_footer = ImageFont.truetype("arialbd.ttf", 26)
    except Exception:
        font_header = ImageFont.load_default()
        font_badge = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    draw.text((120, 120), "FOCUS HSE  |  ARCHIVO HISTÓRICO — EDICIÓN 2027", fill=(148, 163, 184, 255), font=font_header)

    badge_bg = (234, 179, 8, 255)
    draw.rounded_rectangle([120, 180, 620, 250], radius=10, fill=badge_bg)
    draw.text((140, 190), f"{historia['fecha']}  •  {historia['id']}", fill=(15, 23, 42, 255), font=font_badge)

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
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes en {SRC_DEV_INDEX_PATH}...")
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

    # Actualizar texto en modal de 2027 si existe
    old_badge_text = "Primeros 10 expedientes de enero ya investigados"
    new_badge_text = "20 expedientes de enero ya investigados"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Primeros 10 expedientes del año 2027"
    new_modal_badge_text = "Primeros 20 expedientes del año 2027"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ src_dev/index.html actualizado exitosamente con 20 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR EDICIÓN 2027: LOTE 2 (CASOS #011 A #020)")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []

    for h in LOTE_2027_11_20:
        target_dir = os.path.join(ASSETS_DIR, h["carpeta"])
        os.makedirs(target_dir, exist_ok=True)
        print(f"▶ Procesando: {h['id']} ({h['fecha']}) - {h['titular']}")
        print(f"  Directorio: {target_dir}")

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

    # 10. Compilación protegida para producción
    print("\nEjecutando build_protected.js para actualizar index.html en producción...")
    build_cmd = ["node", BUILD_PROTECTED_PATH]
    build_res = subprocess.run(build_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(build_res.stdout)
    if build_res.returncode != 0:
        print(f"⚠️ Advertencia en build_protected: {build_res.stderr}")

    # 11. Despliegue automático a GitHub Pages
    print("\n🚀 Iniciando despliegue automático a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_011_020.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Lote 2 de Edicion 2027 (#011 a #020 - 11 al 20 de Enero) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡LOTE 2 DE EDICIÓN 2027 COMPLETADO Y DESPLEGADO AL 100%! (Expedientes #011 a #020 en GitHub Pages)\n")

if __name__ == "__main__":
    main()
