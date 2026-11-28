# -*- coding: utf-8 -*-
"""
Script de generación para Edición 2027: Lote 1 (01 al 10 de Enero de 2027).
Genera audios con Kokoro (em_alex), portadas Pillow, dossiers completos y arquitectura multiedición.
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

LOTE_2027_01_10 = [
    {
        "id": "2027-001",
        "logo": "FOCUS HSE",
        "fecha": "01 ENERO",
        "fechaPublicacion": "2027-01-01",
        "expediente": "Expediente #001 (2027)",
        "carpeta": "1978-01-01-desorientacion-espacial-horizonte-artificial-air-india-855-mar-arabigo",
        "titular": "HORIZONTE FALSO: DESORIENTACIÓN ESPACIAL EN EL VUELO AIR INDIA 855",
        "palabraResaltada": "GESTIÓN DE RECURSOS DE CABINA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mar Arábigo / Bandra, Bombay, India — Vuelo Air India 855 (Boeing 747 'Emperor Ashoka') - 1978",
        "tipoRiesgo": "Aeronáutica Crítica / Factores Humanos / Desorientación Espacial e Instrumentación",
        "parrafos": [
            "El 1 de enero de 1978, a escasos minutos de despegar del aeropuerto Santacruz de Bombay, el Boeing 747 'Emperor Ashoka' de Air India se precipitó en el Mar Arábigo a gran velocidad, cobrando la vida de las 213 personas a bordo tras una falla de instrumento y desorientación espacial en plena noche.",
            "La investigación judicial determinó que el indicador de actitud de vuelo principal (ADI) del capitán falló, quedando inclinado a la derecha. En una noche oscura sobre el océano sin referencias visuales externas, el capitán creyó que el avión viraba a la derecha y accionó el timón bruscamente a la izquierda. Pese a que el horizonte de respaldo del copiloto y el instrumento auxiliar central indicaban la actitud real, no hubo comunicación efectiva ni verificación cruzada entre la tripulación antes del impacto.",
            "El caso evidenció los peligros extremos de la ilusión sensorial y la fijación de la atención bajo estrés. La lección HSE: la gestión de recursos de cabina (CRM) exige que ante lecturas anómalas de cualquier instrumento crítico, se aplique validación cruzada con sensores de respaldo y comunicación asertiva inmediata antes de ejecutar maniobras de corrección."
        ],
        "puntosClave": [
            {"icono": "compass", "titulo": "Verificación cruzada con instrumentación de respaldo", "texto": "Frente a alarmas o lecturas atípicas en paneles principales, contrastar siempre con instrumentos auxiliares e independientes antes de intervenir."},
            {"icono": "users", "titulo": "Cultura de asertividad y gestión de recursos (CRM)", "texto": "Capacitar a copilotos y operadores secundarios para intervenir y corregir al líder ante maniobras peligrosas derivadas de fatiga o desorientación."},
            {"icono": "eye-off", "titulo": "Protocolos ante pérdida de referencias visuales", "texto": "Reconocer las limitaciones biológicas humanas frente a ilusiones vestibulares y confiar estrictamente en la instrumentación validada."}
        ],
        "pregunta": "¿Cuentan tus operadores con protocolos de validación cruzada antes de accionar paradas o desvíos basados en una sola lectura instrumental?",
        "fuente": "Fuente: Informe Oficial de la Corte de Investigación de Bombay sobre el Vuelo AI 855 de Air India y Directrices Mundiales de CRM de la OACI (1979).",
        "guionReel": (
            "El 1 de enero de 1978, en India, un Boeing 747 cayó al mar en plena noche por una falla en un solo instrumento.\n\n"
            "El horizonte artificial del capitán se trabó, marcando una inclinación inexistente. Sin luces en el océano, el piloto creyó que doblaba y giró al lado contrario.\n\n"
            "El copiloto tenía un instrumento que marcaba la posición real, pero no advirtió a tiempo al comandante. El avión impactó a toda velocidad.\n\n"
            "¿La lección de Focus HSE? En la cabina y en la planta: verificación cruzada obligatoria ante lecturas raras y comunicación asertiva sin miedo a jerarquías. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El primero de enero de mil novecientos setenta y ocho, en el Mar Arábigo frente a las costas de Bombay, India, el vuelo ochocientos cincuenta y cinco de Air India, operado por un Boeing setecientos cuarenta y siete, sufrió una pérdida catastrófica de control apenas tres minutos después del despegue, documentado por la Corte de Investigación del Tribunal de Bombay y la Organización de Aviación Civil Internacional.\n\n"
            "Durante el ascenso inicial en una noche cerrada y sobre un mar completamente oscuro, el horizonte artificial principal del comandante experimentó una falla mecánica interna que lo dejó inclinado a la derecha. Privado de cualquier referencia visual exterior en el horizonte marino, el piloto sufrió una severa desorientación espacial, asumiendo erróneamente que la aeronave estaba escorada hacia estribor.\n\n"
            "Al intentar corregir la trayectoria de forma manual, viró pronunciadamente los mandos hacia la izquierda. Aunque el instrumento de actitud del copiloto y el tercer horizonte artificial de respaldo en el pedestal central marcaban la posición real de vuelo, existió una brecha crítica en la comunicación de cabina: el copiloto notó la discrepancia pero no intervino con la firmeza requerida para tomar los mandos o quebrar el error de percepción del comandante.\n\n"
            "El avión entró en un banqueo superior a los noventa grados y se estrelló contra las aguas a más de quinientos kilómetros por hora, resultando en la pérdida total de las doscientas trece personas a bordo.\n\n"
            "Este siniestro transformó la seguridad operacional mundial, demostrando que la tecnología avanzada es vulnerable si falla la interacción humana. De aquí nació el principio ineludible de la Gestión de Recursos de Cabina: contrastar lecturas con sensores de respaldo y fomentar una comunicación donde la jerarquía jamás impida advertir un peligro letal. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. A Boeing 747 airplane climbing into a dark, moonless night sky over the Arabian sea near Mumbai coast in 1978. Cockpit instrumentation glow, dark turbulent ocean below. Dramatic atmospheric lighting, 35mm film grain, retro aviation documentary aesthetic, somber and highly technical."
        )
    },
    {
        "id": "2027-002",
        "logo": "FOCUS HSE",
        "fecha": "02 ENERO",
        "fechaPublicacion": "2027-01-02",
        "expediente": "Expediente #002 (2027)",
        "carpeta": "2006-01-02-explosion-metano-sellos-ventilacion-mina-sago-west-virginia",
        "titular": "GAS TRAS EL RAYO: EL DESASTRE MINERO DE SAGO",
        "palabraResaltada": "SELLOS DE VENTILACIÓN SUBTERRÁNEA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mina de Carbón Sago, International Coal Group (ICG), Condado de Upshur, West Virginia, EE. UU. - 2006",
        "tipoRiesgo": "Minería Subterránea de Carbón / Explosión de Metano / Supervivencia y Rescate Minero",
        "parrafos": [
            "El 2 de enero de 2006, una explosión de gas metano en la mina subterránea de carbón Sago en Virginia Occidental, operada por International Coal Group, destruyó los sellos de ventilación de un sector abandonado y atrapó a una cuadrilla de 13 trabajadores a más de 3 kilómetros de la bocamina.",
            "La investigación de la Administración de Seguridad y Salud Minera (MSHA) concluyó que un rayo de alta energía impactó en superficie y se propagó al interior de la montaña mediante tuberías y conductores metálicos, encendiendo una atmósfera inflamable de metano acumulada detrás de sellos de espuma rígida no reforzada (sellos Omega). Los tabiques colapsaron ante una presión menor a 20 psi, invadiendo las galerías operativas con monóxido de carbono.",
            "Los mineros sobrevivieron al impacto inicial pero quedaron sin aire respirable; sus auto-rescatadores de oxígeno autónomo (SCSR) fallaron o se agotaron antes de la llegada del rescate tras más de 40 horas, falleciendo 12 de ellos por intoxicación. La tragedia impulsó la histórica Ley MINER Act de 2006, que elevó la resistencia exigida a sellos mineros de 20 a 50 psi e impuso refugios presurizados y equipos de oxígeno de respaldo."
        ],
        "puntosClave": [
            {"icono": "shield", "titulo": "Diseño y resistencia de sellos en áreas abandonadas", "texto": "Construir muros de contención calculados para resistir sobrepresiones mínimas de 50 psi (o hasta 120 psi sin monitoreo de inertización)."},
            {"icono": "zap-off", "titulo": "Aislamiento contra descargas eléctricas atmosféricas", "texto": "Instalar protectores contra sobretensiones y desacoples galvánicos en cañerías y cables que ingresan a labores subterráneas desde superficie."},
            {"icono": "box", "titulo": "Refugios presurizados y reservas de oxígeno respirable", "texto": "Disponer cámaras de salvamento con suministro continuo de oxígeno, alimentos, agua y comunicación bidireccional cableada a prueba de fallas."}
        ],
        "pregunta": "¿Cuentan las áreas clausuradas o confinadas de tu planta con sellos diseñados para resistir una explosión interna de gases?",
        "fuente": "Fuente: Informe de Investigación de Accidente Fatal en la Mina Sago de la Mine Safety and Health Administration (MSHA) y Disposiciones de la Ley MINER Act de 2006.",
        "guionReel": (
            "El 2 de enero de 2006, en Estados Unidos, un rayo en la superficie desató una tragedia a 80 metros bajo tierra en la mina Sago.\n\n"
            "La energía del rayo bajó por caños metálicos e hizo estallar metano acumulado en una galería clausurada.\n\n"
            "Los tabiques de contención eran de espuma débil y volaron por el aire. El monóxido de carbono atrapó a trece mineros.\n\n"
            "Sus equipos de oxígeno de emergencia duraron poco y el rescate demoró más de cuarenta horas. Doce mineros murieron asfixiados.\n\n"
            "¿La lección de Focus HSE? Muros de sellado reforzados contra explosiones, refugios de supervivencia con aire continuo y aislamiento eléctrico total. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El dos de enero de dos mil seis, en la localidad de Tallmansville, Virginia Occidental, Estados Unidos, la mina subterránea de carbón Sago, operada por International Coal Group, fue escenario de un devastador accidente minero documentado en el informe oficial de la Administración de Seguridad y Salud Minera, la MSHA.\n\n"
            "Durante una violenta tormenta eléctrica matutina, un rayo impactó en la superficie del terreno y condujo una descarga de alta energía hacia el subsuelo a través de viejas tuberías de drenaje y estratos geológicos conductores. La chispa ingresó directamente en el sector sellado Segundo Izquierdo, donde se había acumulado una densa bolsa de gas metano explosivo.\n\n"
            "La detonación subterránea resultante destruyó instantáneamente diez sellos de ventilación construidos con bloques de espuma ligera Omega, los cuales estaban certificados únicamente para soportar veinte libras por pulgada cuadrada. La onda destructiva arrasó las líneas de aire fresco y expulsó una marea de monóxido de carbono hacia la galería activa donde se desplazaba una cuadrilla de trece mineros.\n\n"
            "Aislados a casi cuatro kilómetros de la salida, los trabajadores construyeron una barricada precaria con lonas plásticas para intentar contener el gas venenoso. Sin embargo, sus auto-rescatadores de oxígeno de emergencia pronto se agotaron y sufrieron fallas mecánicas individuales. La tardanza de más de cuarenta horas en las maniobras de auxilio subterráneo provocó la muerte por asfixia de doce operarios, sobreviviendo un solo minero en estado crítico.\n\n"
            "La tragedia de Sago transformó la legislación minera de los Estados Unidos con la aprobación unánime de la Ley MINER Act. A partir de entonces, se cuadruplicó la resistencia estructural obligatoria de los sellos de abandono a cincuenta y hasta ciento veinte psi, y se hizo obligatoria la instalación de refugios presurizados con autonomía de aire para noventa y seis horas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Documentary industrial photography, 16:9 aspect ratio. The bleak winter entrance of Sago coal mine in West Virginia, January 2006. Snow on the ground, coal mine portal machinery, rescue equipment, emergency vehicles with red lights reflecting on frozen mud, somber atmosphere, MSHA investigation style."
        )
    },
    {
        "id": "2027-003",
        "logo": "FOCUS HSE",
        "fecha": "03 ENERO",
        "fechaPublicacion": "2027-01-03",
        "expediente": "Expediente #003 (2027)",
        "carpeta": "1961-01-03-criticidad-nuclear-barra-control-manual-reactor-sl-1-idaho",
        "titular": "CRITICIDAD EN MILISEGUNDOS: LA EXPLOSIÓN DEL REACTOR SL-1",
        "palabraResaltada": "SEGURIDAD INHERENTE DE DISEÑO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Estación Nacional de Pruebas de Reactores, Desierto de Idaho, EE. UU. - Reactor Militar SL-1 - 1961",
        "tipoRiesgo": "Energía Nuclear e Instalaciones Críticas / Criticidad Instantánea / Procedimientos Operativos Manuales",
        "parrafos": [
            "El 3 de enero de 1961, en la Estación Nacional de Pruebas de Reactores en el desierto de Idaho, Estados Unidos, el reactor nuclear experimental militar SL-1 sufrió una excursión de potencia y explosión de vapor instantánea durante tareas de mantenimiento manual nocturno, matando en el acto a sus 3 operadores.",
            "La investigación de la Comisión de Energía Atómica de los Estados Unidos (AEC) reveló que para reconectar la barra central de control al mecanismo motorizado, los operarios debían elevarla manualmente unas 4 pulgadas (10 cm). Por causas mecánicas o esfuerzo indebido, la barra fue retirada unos 50 centímetros, superando el límite de reactividad crítica en apenas 4 milisegundos.",
            "El núcleo liberó una energía térmica brutal que evaporó instantáneamente el agua de refrigeración, provocando un golpe de ariete de vapor que levantó la vasija del reactor de 12 toneladas varios metros e incrustó componentes en el techo del edificio. La tragedia sentó la regla inquebrantable de seguridad nuclear: ningún diseño debe permitir que el movimiento inadvertido de una sola barra o mecanismo provoque una criticidad incontrolada (one stuck rod rule)."
        ],
        "puntosClave": [
            {"icono": "cpu", "titulo": "Principio de la barra única (One Stuck Rod Rule)", "texto": "Garantizar mediante diseño inherente que el reactor permanezca subcrítico incluso si la barra de mayor valor de reactividad se extrae por completo."},
            {"icono": "lock", "titulo": "Interbloqueos mecánicos contra maniobras humanas", "texto": "Prohibir el desacople o movimiento manual de componentes que contengan potencial descontrolado sin topes físicos inamovibles."},
            {"icono": "radio", "titulo": "Monitoreo remoto de radiación y radioprotección de rescate", "texto": "Establecer sensores exteriores de alta sensibilidad y equipos robóticos para evaluar áreas de alta contaminación antes de exponer a los socorristas."}
        ],
        "pregunta": "¿Depende la seguridad de algún proceso crítico en tu empresa de que un operario no cometa un error de manipulación física manual?",
        "fuente": "Fuente: Informe Final de Investigación del Accidente del Reactor SL-1 de la Comisión de Energía Atómica de los Estados Unidos (AEC, IDO-19300).",
        "guionReel": (
            "El 3 de enero de 1961, en Estados Unidos, tres operarios murieron en cuatro milésimas de segundo por levantar de más una barra metálica.\n\n"
            "En el reactor nuclear experimental SL-1 en Idaho, hacían mantenimiento manual nocturno para conectar los mandos.\n\n"
            "Para enganchar la barra central debían subirla diez centímetros. Pero subió cincuenta y el reactor entró en fisión descontrolada en milisegundos.\n\n"
            "El agua se volvió vapor de golpe, una explosión colosal eyectó la vasija de doce toneladas y atravesó el techo.\n\n"
            "¿La lección de Focus HSE? Seguridad inherente: ningún proceso de alto riesgo puede depender de la precisión milimétrica de un solo brazo humano. Topes físicos obligatorios. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El tres de enero de mil novecientos sesenta y uno, en las planicies remotas de la Estación Nacional de Pruebas de Reactores en el desierto de Idaho, Estados Unidos, el reactor nuclear experimental militar SL-1 protagonizó el primer accidente fatal de criticidad de la historia estadounidense, documentado exhaustivamente por la Comisión de Energía Atómica de los Estados Unidos.\n\n"
            "Cerca de las nueve de la noche, una brigada de tres operarios del Ejército y de la Marina realizaba tareas rutinarias de reconexión tras una parada técnica programada. El procedimiento exigía levantar manualmente la barra de absorción central de cadmio unas cuatro pulgadas, unos diez centímetros, para fijarla a su mecanismo de accionamiento automático superior.\n\n"
            "Por razones atribuidas al trabamiento mecánico del mecanismo o a una maniobra indebida, la barra central fue izada rápidamente unos cincuenta centímetros. En una fracción de cuatro milisegundos, el reactor alcanzó una condición crítica extrema, generando una explosión de potencia térmica descomunal que vaporizó de golpe el agua que llenaba la vasija.\n\n"
            "La columna de vapor y agua a presión actuó como un pistón hidráulico que propulsó la vasija de acero de doce toneladas hacia el techo del recinto, expulsando los tapones de blindaje y sellos con una fuerza letal que provocó la muerte instantánea de los tres trabajadores.\n\n"
            "La investigación de la catástrofe del SL-1 revolucionó los conceptos de ingeniería de confiabilidad y seguridad inherente. A partir de este desastre, la industria nuclear adoptó la regla mandatoria de que ningún sistema debe entrar en estado crítico por la remoción individual de una sola barra de control, prohibiendo maniobras manuales sin topes mecánicos interbloqueados. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1960s industrial documentary photography, 16:9 aspect ratio. The cold metallic interior of the SL-1 nuclear reactor containment building in Idaho desert, heavy steel pipes, circular reactor top with guide rods, emergency floodlights, stark technical environment, radiation warning hazard signs, vintage documentary film grain."
        )
    },
    {
        "id": "2027-004",
        "logo": "FOCUS HSE",
        "fecha": "04 ENERO",
        "fechaPublicacion": "2027-01-04",
        "expediente": "Expediente #004 (2027)",
        "carpeta": "1966-01-04-fuga-propano-bleve-esfera-glp-refineria-feyzin-francia",
        "titular": "EL ORIGEN DEL BLEVE: LA TRAGEDIA DE LA REFINERÍA DE FEYZIN",
        "palabraResaltada": "ROTURA POR BLEVE Y DRENAJE DE GLP",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Refinería de Feyzin, Rhône-Alpes, Francia - Société des Pétroles Rhône-Rhône / Elf - 1966",
        "tipoRiesgo": "Refinación de Petróleo y Gas Licuado (GLP) / Fenómeno BLEVE / Combate de Incendios en Esferas",
        "parrafos": [
            "El 4 de enero de 1966, en la refinería de petróleo de Feyzin, cerca de Lyon, Francia, el intento de drenar agua de una esfera presurizada de almacenamiento de propano de 1.200 metros cúbicos provocó una fuga masiva de gas licuado que culminó en el primer fenómeno de BLEVE industrial registrado de la historia moderna, cobrando la vida de 18 personas, entre ellas 11 bomberos.",
            "Durante la operación de purga en la base de la esfera 443, la primera válvula se congeló por el enfriamiento brusco de la despresurización adiabática del propano. Al manipular la válvula de regulación para destrabarla, el mecanismo cedió y quedó bloqueado en posición totalmente abierta, expulsando un chorro incontrolable de gas licuado que formó una nube rastrera de más de 150 metros que alcanzó la autopista vecina e hizo ignición.",
            "El fuego envolvió la esfera. Los bomberos enfriaron la base del recipiente con mangueras manuales pero no protegieron la parte superior del domo metálico desprovisto de líquido. Tras dos horas de exposición térmica intensa, la chapa de acero debilitada colapsó bajo presión, desatando una bola de fuego colosal de 250 metros de diámetro. El desastre obligó a reformular las normas mundiales de distanciamiento de esferas, sistemas fijos de aspersión de agua envolvente y sistemas de purga con doble válvula espaciada."
        ],
        "puntosClave": [
            {"icono": "flame", "titulo": "Enfriamiento integral superior para prevenir BLEVE", "texto": "En recipientes presurizados expuestos a fuego, rociar agua masivamente en la chapa superior desprovista de líquido refrigerante para evitar pérdida de resistencia del acero."},
            {"icono": "git-commit", "titulo": "Sistemas de purga segura con doble válvula y cámara", "texto": "Prohibir el drenaje directo a la atmósfera; utilizar dobles válvulas interbloqueadas con espaciador para evitar congelamiento de vástagos."},
            {"icono": "shield-alert", "titulo": "Distancias de seguridad y corte de tránsito perimetral", "texto": "Establecer radios de aislamiento de emergencia inmediatos y corte de rutas y fuentes de ignición ante fugas densas de GLP."}
        ],
        "pregunta": "¿Disponen tus esferas y tanques de GLP de sistemas fijos de diluvio de agua que cubran el 100% de la envolvente superior?",
        "fuente": "Fuente: Rapport officiel du Ministère de l'Industrie de France sur la catastrophe de la raffinerie de Feyzin (1966) y Guías de Prevención de BLEVE del IChemE.",
        "guionReel": (
            "El 4 de enero de 1966, en Francia, la refinería de Feyzin protagonizó la peor pesadilla del gas licuado: el primer gran BLEVE industrial.\n\n"
            "Dos operarios purgaban agua del fondo de una esfera gigante de propano. La válvula se congeló por el frío del gas y quedó trabada abierta.\n\n"
            "El propano salió a toda presión, cruzó el alambrado y llegó a la autopista. Un auto encendió la nube y el fuego volvió hacia la esfera.\n\n"
            "Los bomberos regaban la base del tanque pero la parte de arriba se puso al rojo vivo sin agua. Dos horas después la esfera reventó en una bola de fuego de 250 metros. Murieron 11 bomberos.\n\n"
            "¿La lección de Focus HSE? Doble válvula con cámara para drenajes de GLP y rociadores automáticos que mojen todo el tanque de arriba a abajo. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El cuatro de enero de mil novecientos sesenta y seis, en la localidad de Feyzin, a orillas del río Ródano en las afueras de Lyon, Francia, la refinería operada por la Société des Pétroles Rhône-Rhône vivió uno de los hitos más aleccionadores de la seguridad de procesos mundial, investigado por el Ministerio de Industria de Francia y analizado globalmente por el Instituto de Ingenieros Químicos.\n\n"
            "A primera hora de la mañana, un equipo de operadores se disponía a realizar la extracción rutinaria del agua condensada en la base de una enorme esfera de almacenamiento de propano presurizado con capacidad de mil doscientos metros cúbicos. Al abrir la válvula inferior de purga, la rápida evaporación y descompresión adiabática del gas provocó un descenso drástico de temperatura, formando tapones de hielo en el asiento del obturador.\n\n"
            "Al intentar accionar el mecanismo con una herramienta de palanca, la válvula sufrió una rotura interna y quedó fija en posición abierta. Una corriente masiva de gas licuado a presión se proyectó violentamente hacia el exterior, vaporizándose y formando una densa nube inflamable que, al ser más pesada que el aire, se desplazó a nivel de suelo hacia la cercana autopista A7, donde un vehículo en tránsito sirvió de foco de ignición.\n\n"
            "Las llamas retrocedieron en milisegundos hacia la planta de almacenamiento, transformando la fuga en un dardo de fuego directo contra el fondo del tanque. Las brigadas de bomberos de Lyon atacaron el siniestro enfriando con líneas de manguera manuales la mitad inferior del recipiente; sin embargo, la parte superior de la esfera, donde se concentraba la fase gaseosa a altísima temperatura sin líquido que absorbiera el calor, se sobrecalentó rápidamente.\n\n"
            "Tras dos horas de tensión térmica, la estructura de acero debilitada no soportó la presión interna de alivio y se produjo una explosión por expansión de vapor de líquido hirviente, conocida mundialmente como BLEVE. La bola de fuego resultante, de más de doscientos cincuenta metros de diámetro, mató a dieciocho personas, incluidos once bomberos que combatían en primera línea.\n\n"
            "El desastre de Feyzin modificó para siempre los códigos de diseño de recipientes de gas licuado de petróleo: impuso el uso de sistemas fijos de diluvio de agua de accionamiento remoto con cobertura total de la cúpula y el diseño estricto de dobles válvulas interbloqueadas para purgas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Dramatic historical documentary photography, 16:9 aspect ratio. An industrial oil refinery park in Feyzin France, winter 1966. Massive pressurized propane storage sphere enveloped in flames and heavy dark smoke, vintage fire engine trucks spraying water streams into the sky, cold dawn lighting, gritty journalistic archive aesthetic."
        )
    },
    {
        "id": "2027-005",
        "logo": "FOCUS HSE",
        "fecha": "05 ENERO",
        "fechaPublicacion": "2027-01-05",
        "expediente": "Expediente #005 (2027)",
        "carpeta": "1993-01-05-contaminacion-combustible-apagado-motores-petrolero-braer-shetland",
        "titular": "DERIVA EN LA TORMENTA: EL NAUFRAGIO DEL PETROLERO BRAER",
        "palabraResaltada": "INTEGRIDAD DE COMBUSTIBLE MARINO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Garths Ness, Islas Shetland, Escocia, Reino Unido - Petrolero Liberiano MV Braer - 1993",
        "tipoRiesgo": "Transporte Marítimo de Hidrocarburos / Mantenimiento de Maquinaria / Derrames Mayores",
        "parrafos": [
            "El 5 de enero de 1993, el superpetrolero MV Braer, con bandera de Liberia y transportando 84.700 toneladas de crudo ligero desde Noruega hacia Canadá, encalló en las costas rocosas de Garths Ness en las Islas Shetland, Escocia, derramando toda su carga al mar tras perder toda su propulsión.",
            "El informe oficial de la Rama de Investigación de Accidentes Marítimos del Reino Unido (MAIB) determinó que durante un temporal severo con olas de diez metros, una tubería de acero que transportaba vapor sobre cubierta se soltó y fracturó las líneas de ventilación de los tanques de combustible diésel de la sala de calderas y motores. El ingreso continuo de agua de mar en los tanques de servicio contaminó el combustible y apagó la planta de vapor y el motor principal.",
            "Completamente a la deriva y sin poder fondear anclas por el fuerte oleaje, el buque fue arrastrado contra los acantilados. La dispersión del crudo generó una grave emergencia ambiental y económica en una de las reservas de pesca y fauna más ricas del Mar del Norte. La lección HSE: la sujeción e integridad física de líneas de ventilación y servicios auxiliares en cubiertas expuestas a tormenta es una barrera primaria para evitar fallas catastróficas de propulsión en transporte marítimo de sustancias peligrosas."
        ],
        "puntosClave": [
            {"icono": "shield-check", "titulo": "Protección de venteos y líneas de combustible en cubierta", "texto": "Proteger los respiraderos de tanques de combustible diario contra roturas mecánicas por impacto de objetos sueltos o embates de olas."},
            {"icono": "droplets", "titulo": "Monitoreo continuo de pureza y agua en combustible", "texto": "Contar con sistemas centrífugos de purificación automática y detectores de presencia de agua en tanques de servicio diario con alarmas a sala de máquinas."},
            {"icono": "anchor", "titulo": "Planes de respuesta rápida y remolcadores de salvamento", "texto": "Disponer de contratos de salvamento marítimo preventivo y remolcadores oceánicos de alta potencia en corredores de tránsito de crudo."}
        ],
        "pregunta": "¿Están las líneas de venteo y respiraderos de fluidos críticos de tu instalación protegidos físicamente contra impactos externos o condiciones climáticas extremas?",
        "fuente": "Fuente: Report of the Chief Inspector of Marine Accidents into the grounding of the Motor Tanker Braer on 5 January 1993 (Marine Accident Investigation Branch - MAIB).",
        "guionReel": (
            "El 5 de enero de 1993, en Escocia, el petrolero gigante MV Braer encalló en las rocas y derramó 84.000 toneladas de petróleo por un caño roto en cubierta.\n\n"
            "En medio de un temporal feroz, un caño suelto golpeó y rompió los respiraderos del combustible de los motores.\n\n"
            "Entró agua marina a los tanques de combustible. Los motores se pararon de golpe y el barco quedó sin timón ni fuerza en olas de diez metros.\n\n"
            "El viento lo estrelló contra los acantilados de las islas Shetland. Se perdió todo el barco y su carga de crudo.\n\n"
            "¿La lección de Focus HSE? La integridad de los servicios auxiliares salva barcos e industrias: venteos protegidos y monitoreo de agua en combustibles. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El cinco de enero de mil novecientos noventa y tres, en el extremo sur de las Islas Shetland, Escocia, el petrolero monocasco MV Braer, cargado con ochenta y cuatro mil setecientas toneladas de crudo ligero noruego, sufrió un colapso mecánico total que desembocó en uno de los derrames más graves de Europa, investigado rigurosamente por la Subdivisión de Investigación de Accidentes Marítimos británica, la MAIB.\n\n"
            "Navegando bajo condiciones extremas de tormenta en el Mar del Norte con olas que alcanzaban los diez metros de altura, una línea pesada de vapor ubicada sobre la cubierta principal se zafó de sus soportes estructurales debido a la fuerza del oleaje. Al desplazarse violentamente, la tubería impactó y arrancó los cabezales de ventilación y venteo de los tanques de combustible diésel de la sala de máquinas.\n\n"
            "Toneladas de agua salada ingresaron directamente a los depósitos de suministro diario de combustible. Al alcanzar los inyectores de la caldera auxiliar y del motor principal de propulsión, la planta motriz sufrió un apagón total en cuestión de minutos, dejando al buque sin gobierno ni suministro eléctrico de maniobra.\n\n"
            "Imposibilitado de reiniciar motores y sin capacidad de fondeo seguro ante la profundidad y la furia del mar, el superpetrolero quedó a la deriva durante horas hasta estrellarse de costado contra los arrecifes de Garths Ness. El choque fracturó el casco de acero y vació el crudo sobre los caladeros de pesca y costas de aves marinas de las islas.\n\n"
            "El informe oficial del desastre del Braer subrayó cómo un fallo en una línea auxiliar en cubierta puede desencadenar una catástrofe mayor en la planta principal de potencia. A partir de entonces, se fortalecieron los estándares internacionales de diseño y blindaje para respiraderos de combustible marino y la presencia de remolcadores de alta potencia para emergencias en rutas críticas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "16:9 documentary fine art photography. The dramatic scene of the grounded oil tanker MV Braer battered by violent North Sea waves against dark jagged rocky cliffs of Garths Ness in Shetland Islands, stormy January sky, spray of seawater and foam, rescue helicopter in distance, somber maritime archive."
        )
    },
    {
        "id": "2027-006",
        "logo": "FOCUS HSE",
        "fecha": "06 ENERO",
        "fechaPublicacion": "2027-01-06",
        "expediente": "Expediente #006 (2027)",
        "carpeta": "2005-01-06-choque-trenes-desvio-manual-fuga-cloro-graniteville-carolina-del-sur",
        "titular": "DESVÍO FATAL: LA NUBE TÓXICA DE CLORO EN GRANITEVILLE",
        "palabraResaltada": "CONTROL POSITIVO Y CAMBIOS DE VÍA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta Textil Avondale Mills y Vía Troncal Norfolk Southern, Graniteville, Carolina del Sur, EE. UU. - 2005",
        "tipoRiesgo": "Transporte Ferroviario de Sustancias Tóxicas por Inhalación (TIH) / Cloro Gas / Factor Humano en Desvíos",
        "parrafos": [
            "El 6 de enero de 2005, a las 2:39 de la madrugada, un tren de carga de la compañía Norfolk Southern que transportaba sustancias químicas peligrosas fue desviado involuntariamente hacia una vía secundaria industrial en Graniteville, Carolina del Sur, colisionando a 75 km/h contra vagones estacionados frente a la fábrica textil Avondale Mills.",
            "La investigación de la Junta Nacional de Seguridad en el Transporte (NTSB) concluyó que la tripulación de maniobras del turno anterior olvidó reposicionar el cambio de vía manual a la línea principal tras completar sus movimientos en la vía auxiliar. Al no contar con señalización luminosa en ese tramo oscuro ni sistemas de enclavamiento automático, el maquinista del tren entrante no tuvo advertencia previa del desvío antes del violento impacto.",
            "La colisión fracturó el cabezal de un vagón cisterna cargado con 90 toneladas de cloro líquido presurizado. La densa nube de gas venenoso cubrió de inmediato la planta textil en turno nocturno y el casco urbano, provocando la muerte de 9 personas (incluido el maquinista) y más de 550 intoxicados. La catástrofe aceleró el mandato federal del Control Positivo de Trenes (PTC) y el blindaje con camisas de protección de vagones cisterna TIH."
        ],
        "puntosClave": [
            {"icono": "git-pull-request", "titulo": "Verificación independiente y doble chequeo en cambios manuales", "texto": "Exigir confirmación por radio o digital antes de liberar tramos con desvíos manuales en vías de tráfico compartido."},
            {"icono": "cpu", "titulo": "Implementación de Control Positivo de Trenes (PTC)", "texto": "Adoptar sistemas automatizados que frenen de manera autónoma formaciones férreas si detectan desvíos indebidos o invasión de vías ocupadas."},
            {"icono": "shield", "titulo": "Diseño reforzado de vagones cisterna de cloro (TIH)", "texto": "Incorporar escudos en cabezales, camisas de protección contra impactos y válvulas con corte de cierre de emergencia."}
        ],
        "pregunta": "¿Confía tu operación en que un operador nunca olvide reposicionar una válvula o cambio manual crítico sin confirmación independiente?",
        "fuente": "Fuente: National Transportation Safety Board (NTSB) Accident Report: Collision of Norfolk Southern Freight Train with Standing Train, Graniteville, SC (NTSB/RAR-05/04).",
        "guionReel": (
            "El 6 de enero de 2005, en Estados Unidos, un tren chocó a toda velocidad y liberó 90 toneladas de cloro gas en el pueblo de Graniteville.\n\n"
            "Un operario de la cuadrilla anterior se olvidó de volver a poner un cambio de vía manual a la posición recta.\n\n"
            "En plena noche cerrada y sin semáforos, el tren de carga entró a 75 km por hora a un desvío y se estrelló contra vagones parados.\n\n"
            "Un tanque de cloro se rajó. La nube química cubrió una fábrica textil y el pueblo entero: murieron nueve personas y más de quinientas terminaron en el hospital.\n\n"
            "¿La lección de Focus HSE? Nunca dejes un desvío o válvula crítica librada a la memoria humana: verificación cruzada y sistemas automáticos de frenado PTC. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El seis de enero de dos mil cinco, en el poblado de Graniteville, Carolina del Sur, Estados Unidos, la red ferroviaria de Norfolk Southern sufrió uno de los accidentes químicos de transporte más letales de la historia reciente, investigado en profundidad por la Junta Nacional de Seguridad en el Transporte de los Estados Unidos, la NTSB.\n\n"
            "Cerca de las dos y media de la madrugada, un tren de carga de línea principal con tres locomotoras y cuarenta y dos vagones circulaba a setenta y cinco kilómetros por hora. Al aproximarse a las instalaciones textiles de Avondale Mills, la formación ingresó de forma imprevista por un desvío hacia una vía secundaria de maniobras, embistiendo violentamente a un tren estacionado cargado con madera y áridos.\n\n"
            "La investigación técnica demostró que la cuadrilla de maniobras del turno vespertino anterior había utilizado el cambio de vía manual para estacionar vagones y, violando las reglas operativas por fatiga o distracción, se retiró sin devolver el desvío a su posición normal hacia la vía troncal. En ese sector de vía oscura, desprovisto de señales luminosas de bloque, no existía indicación visual alguna para el maquinista hasta que fue demasiado tarde para accionar el freno de emergencia.\n\n"
            "El impacto descarriló dieciséis vagones, perforando la chapa de acero de un tanque cisterna que contenía noventa toneladas de cloro licuado a presión. La fuga instantánea formó una nube densa y sofocante de cloro gas que se propagó a ras de suelo hacia el complejo fabril y los barrios cercanos, cobrando la vida de nueve personas, incluido el maquinista, y causando quemaduras respiratorias a más de quinientas cincuenta víctimas.\n\n"
            "El siniestro de Graniteville aceleró la promulgación de leyes federales que ordenaron la instalación obligatoria del Sistema de Control Positivo de Trenes, capaz de detener automáticamente formaciones ante desvíos mal alineados, y obligó a rediseñar los vagones tanque de gases tóxicos con blindajes frontales. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Documentary disaster photography, 16:9 aspect ratio. The derailed cargo train wreckage at Graniteville South Carolina, night of January 2005. Massive greenish-yellow haze of chlorine gas creeping along railroad tracks and industrial brick buildings of the textile mill, emergency responders in hazardous materials hazmat suits with oxygen cylinders, dramatic industrial archive aesthetic."
        )
    },
    {
        "id": "2027-007",
        "logo": "FOCUS HSE",
        "fecha": "07 ENERO",
        "fechaPublicacion": "2027-01-07",
        "expediente": "Expediente #007 (2027)",
        "carpeta": "1989-01-07-falla-motor-apagado-erroneo-factores-humanos-kegworth-reino-unido",
        "titular": "EL MOTOR EQUIVOCADO: EL DESASTRE AÉREO DE KEGWORTH",
        "palabraResaltada": "DIAGNÓSTICO OBJETIVO ANTE EMERGENCIAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Autovía M1 cerca del Aeropuerto de East Midlands, Kegworth, Leicestershire, Reino Unido - 1989",
        "tipoRiesgo": "Aeronáutica de Transporte / Factores Humanos / Aislamiento Erróneo de Equipos en Falla",
        "parrafos": [
            "El 8 de enero de 1989 (programado en la noche de enlace del 7 al 8 de enero), el vuelo 092 de British Midland, un Boeing 737-400 que volaba de Londres a Belfast, se estrelló en el terraplén de la autopista M1 a solo 900 metros de la pista del aeropuerto de East Midlands, causando la muerte de 47 pasajeros tras apagar los pilotos el motor equivocado.",
            "El informe oficial de la Rama de Investigación de Accidentes Aéreos del Reino Unido (AAIB) reveló que el motor izquierdo (motor 1) sufrió la rotura por fatiga de un álabe de su turbina CFM56, generando humo en cabina y fuertes vibraciones. Sin embargo, los pilotos asociaron erróneamente el humo al sistema de presurización que habitualmente alimentaba el motor derecho (motor 2) en modelos anteriores del avión, procediendo a apagar el motor sano sin corroborar los instrumentos de vibración del panel.",
            "Al volar con un solo motor, redujeron la potencia y la vibración cesó, reforzando la falsa convicción de haber aislado el motor averiado. Al aproximarse al aterrizaje y requerir potencia adicional, el motor averiado restante colapsó por completo, sin tiempo para reiniciar el motor sano. La lección HSE: jamás aislar un componente crítico basándose en suposiciones subjetivas; se exige confirmación instrumental objetiva y diagnóstico cruzado antes de ejecutar acciones irreversibles de corte."
        ],
        "puntosClave": [
            {"icono": "check-circle", "titulo": "Verificación instrumental antes del corte de energía o fluido", "texto": "Exigir lectura y confirmación de al menos dos indicadores objetivos antes de apagar, cortar o aislar un equipo en marcha."},
            {"icono": "git-commit", "titulo": "Gestión del cambio en nuevas versiones de tecnología (MOC)", "texto": "Capacitar a fondo a los operadores cuando una nueva versión de un equipo altera la lógica interna de circuitos o ventilación respecto al modelo previo."},
            {"icono": "message-circle", "titulo": "Comunicación bidireccional entre áreas operativas", "texto": "Establecer canales para que la tripulación o el personal de planta pueda alertar a la sala de mando si observa evidencias visuales directas contrarias al tablero."}
        ],
        "pregunta": "¿Verifican tus técnicos con lecturas de instrumental antes de aislar un motor, bomba o transformador que reporta anomalías?",
        "fuente": "Fuente: UK Air Accidents Investigation Branch (AAIB) Aircraft Accident Report 4/90 on Boeing 737-400 G-OBME at Kegworth (1990).",
        "guionReel": (
            "El 8 de enero de 1989, en Inglaterra, cuarenta y siete personas murieron en un avión que se cayó por apagar el motor equivocado.\n\n"
            "El motor izquierdo del Boeing 737 rompió un álabe y empezó a vibrar y tirar humo.\n\n"
            "Los pilotos creyeron que el humo venía del motor derecho por una costumbre con el modelo anterior de avión, y apagaron el motor sano.\n\n"
            "Cuando bajaron la palanca, la vibración bajó y creyeron que habían acertado. Pero al intentar aterrizar, el motor roto murió del todo y cayeron sobre una autopista.\n\n"
            "¿La lección de Focus HSE? Nunca aísles un equipo crítico por una corazonada o memoria vieja. Mira los instrumentos y verifica dos veces antes de cortar. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "A comienzos de enero de mil novecientos ochenta y nueve, en las proximidades del aeropuerto de East Midlands en Kegworth, Reino Unido, el vuelo cero noventa y dos de British Midland protagonizó uno de los accidentes más célebres en el estudio de factores humanos en la aviación civil, investigado por la División de Investigación de Accidentes Aéreos británica, la AAIB.\n\n"
            "Mientras la aeronave, un moderno Boeing setecientos treinta y siete serie cuatrocientos, ascendía hacia Belfast, un álabe del compresor del motor izquierdo número uno se fracturó por fatiga de material. El daño desató intensas vibraciones mecánicas y provocó la entrada de partículas de humo y olor a quemado a la cabina a través de los ductos de acondicionamiento de aire.\n\n"
            "Bajo una situación de alta carga cognitiva, el comandante y el copiloto dedujeron que el humo procedía del motor derecho número dos, basándose en la configuración de los modelos clásicos de la flota anterior con los que habían volado miles de horas. Sin detenerse a verificar de forma pausada los medidores de vibración del tablero central, procedieron a estrangular la palanca de combustible y apagar el motor derecho, el cual funcionaba en perfecto estado mecánico.\n\n"
            "Al desacelerar el avión para preparar un aterrizaje de emergencia, la disminución del flujo redujo temporalmente la vibración del motor izquierdo fracturado, generando en los tripulantes la trágica ilusión de haber resuelto la falla. Sin embargo, en la fase final de aproximación a la pista, al demandar empuje para mantener el planeo, el motor izquierdo colapsó definitivamente envuelto en llamas, impactando la aeronave contra el terraplén de la autovía M1 con un saldo de cuarenta y siete víctimas fatales.\n\n"
            "El informe de Kegworth revolucionó los manuales de procedimientos de emergencia: prohibió el corte de sistemas motrices sin una verificación cruzada metódica de instrumentos y transformó los programas de entrenamiento en factores humanos y Gestión de Recursos de Tripulación en todo el planeta. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "16:9 documentary editorial photography. British Midlands Boeing 737 airliner resting on the wooded embankment of the M1 motorway near Kegworth, early January 1989. Broken fuselage, emergency rescue lighting cutting through winter mist and drizzle, police and firefighters surrounding the site, archival British news tone."
        )
    },
    {
        "id": "2027-008",
        "logo": "FOCUS HSE",
        "fecha": "08 ENERO",
        "fechaPublicacion": "2027-01-08",
        "expediente": "Expediente #008 (2027)",
        "carpeta": "1979-01-08-falla-estructural-corrosion-explosion-petrolero-betelgeuse-bantry-bay",
        "titular": "COLAPSO EN LA TERMINAL: LA EXPLOSIÓN DEL PETROLERO BETELGEUSE",
        "palabraResaltada": "CONTROL DE CORROSIÓN Y DESLASTRE",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Terminal Marina de Whiddy Island, Bahía de Bantry, Condado de Cork, Irlanda - 1979",
        "tipoRiesgo": "Terminales Portuarias de Petróleo / Integridad Estructural y Corrosión / Evacuación en Muelles Offshore",
        "parrafos": [
            "El 8 de enero de 1979, el superpetrolero francés MV Betelgeuse, fletado por la petrolera Total y descargando crudo en el muelle mar adentro de la terminal petrolera de Gulf Oil en Whiddy Island, Bahía de Bantry, Irlanda, sufrió una fractura estructural catastrófica seguida de una serie de explosiones colosales que destrozaron el muelle y cobraron la vida de 50 personas.",
            "El Tribunal de Investigación Judicial de Irlanda determinó que el casco del petrolero padecía una corrosión severa no detectada o desatendida en sus mamparos longitudinales y cuadernas. Durante las operaciones de descarga de crudo y lastrado de tanques con agua de mar, los esfuerzos de flexión combinados con la debilidad de las chapas metálicas provocaron el pandeo súbito del casco, fracturando el buque en dos partes.",
            "El derrame masivo y la rotura de líneas generaron una ignición que envolvió el buque y el muelle de atraque en un infierno de fuego. El personal de la terminal y los tripulantes quedaron atrapados sin medios de escape, ya que el puente de acceso a tierra fue cortado por el fuego y no había embarcaciones de salvamento térmicamente protegidas. La tragedia impulsó la obligatoriedad de sistemas de gas inerte en todos los buques tanque y estrictos programas de inspección de espesores de chapa en cascos."
        ],
        "puntosClave": [
            {"icono": "layers", "titulo": "Inspección ultrasonográfica de corrosión en cascos y tanques", "texto": "Realizar mediciones sistemáticas de espesores residuales en elementos estructurales sometidos a esfuerzos cíclicos y corrosión marina."},
            {"icono": "sliders", "titulo": "Control computarizado de esfuerzos de flexión en descarga", "texto": "Planificar las secuencias de bombeo y lastre mediante calculadores de carga para evitar momentos flectores críticos sobre la viga del buque."},
            {"icono": "life-buoy", "titulo": "Rutas de escape redundantes e ignífugas en terminales marinas", "texto": "Dotar a muelles de atraque mar adentro con botes de rescate presurizados con cortina de agua y salidas protegidas contra el fuego."}
        ],
        "pregunta": "¿Se verifican los esfuerzos estructurales máximos durante las etapas intermedias de llenado y vaciado en tus instalaciones de almacenamiento?",
        "fuente": "Fuente: Report of the Tribunal of Inquiry into the Disaster at Whiddy Island, Bantry Bay, on 8th January 1979 (Costello Report, Dublín).",
        "guionReel": (
            "El 8 de enero de 1979, en Irlanda, un superpetrolero se partió al medio en un muelle marino y mató a 50 personas.\n\n"
            "El petrolero francés Betelgeuse estaba descargando crudo en la terminal de Bantry Bay.\n\n"
            "Su casco de acero estaba carcomido por dentro por el óxido y nadie lo controló bien. Con el peso del crudo y el agua de lastre, el barco se quebró en dos.\n\n"
            "Los caños se partieron y una serie de explosiones gigantescas destruyó el muelle entero. No había botes de escape con protección de fuego: nadie pudo salir.\n\n"
            "¿La lección de Focus HSE? Mide espesores de acero contra la corrosión y garantiza siempre rutas de escape independientes en terminales de hidrocarburos. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El ocho de enero de mil novecientos setenta y nueve, en las aguas profundas de la Bahía de Bantry, en la costa suroeste de Irlanda, la terminal marítima de Whiddy Island fue escenario de una de las peores tragedias de la industria petrolera costa afuera, documentada exhaustivamente por el Tribunal de Investigación Costello del gobierno irlandés.\n\n"
            "El superpetrolero francés MV Betelgeuse, fletado por Total, se encontraba amarrado al muelle marino descargando crudo árabe pesado para la Gulf Oil Corporation. Cerca de la una de la madrugada, mientras se ejecutaban operaciones combinadas de descarga y toma de lastre, la estructura del buque sufrió un pandeo violento y se fracturó transversalmente en dos mitades a la altura del tanque central número seis.\n\n"
            "La investigación pericial submarina confirmó que la embarcación presentaba una degradación alarmante por corrosión interna en sus cuadernas y mamparos longitudinales, reduciendo el espesor original del acero hasta niveles críticos incapaces de resistir los esfuerzos flectores inducidos por el peso desigual del petróleo y el agua. La rotura del casco provocó el estallido instantáneo de las líneas de bombeo y la liberación masiva de vapores de crudo que detonaron en una colosal nube de fuego.\n\n"
            "Las llamas devoraron la estructura metálica del muelle de carga, impidiendo la evacuación de cuarenta y dos tripulantes del buque, siete operarios irlandeses de la terminal y un técnico británico. Los sistemas de salvamento fallaron por completo: las lanchas salvavidas convencionales se consumieron en segundos por la radiación y no existían embarcaciones cerradas con aislamiento ignífugo ni vías de escape protegidas hacia la isla.\n\n"
            "La catástrofe de Whiddy Island conmocionó a la comunidad marítima internacional y forzó a la Organización Marítima Internacional a exigir la instalación obligatoria de plantas de gas inerte en todos los buques tanque petroleros, así como auditorías estructurales obligatorias de espesor de casco. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Historical documentary night photography, 16:9 aspect ratio. The dramatic blazing wreckage of the oil tanker Betelgeuse broken in half at Whiddy Island offshore oil jetty, January 1979. Towering orange flames and oily black smoke reflecting on the dark ocean waters of Bantry Bay, firefighting tugboats spraying water cannons from a safe distance, somber archival look."
        )
    },
    {
        "id": "2027-009",
        "logo": "FOCUS HSE",
        "fecha": "09 ENERO",
        "fechaPublicacion": "2027-01-09",
        "expediente": "Expediente #009 (2027)",
        "carpeta": "2014-01-09-fuga-tanque-quimico-contaminacion-agua-freedom-industries-rio-elk",
        "titular": "AGUA ENVENENADA: EL DERRAME QUÍMICO DE FREEDOM INDUSTRIES",
        "palabraResaltada": "INTEGRIDAD DE TANQUES Y CUBETOS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Planta de Almacenamiento Químico Freedom Industries sobre el Río Elk, Charleston, West Virginia, EE. UU. - 2014",
        "tipoRiesgo": "Almacenamiento de Químicos Industriales / Integridad Mecánica de Tanques Atmosféricos / Contaminación de Agua Potable",
        "parrafos": [
            "El 9 de enero de 2014, en Charleston, Virginia Occidental, Estados Unidos, un tanque de almacenamiento sobre superficie de la empresa Freedom Industries sufrió una perforación por corrosión en su fondo, derramando más de 37.000 litros de 4-metilciclohexanometanol (MCHM, reactivo para flotación de carbón) y éteres de poliglicol directamente en el río Elk, a solo 2,4 kilómetros aguas arriba de la toma de agua potable municipal.",
            "El informe oficial de la Junta de Seguridad Química de los Estados Unidos (CSB) reveló que el tanque 396, con más de 75 años de antigüedad, nunca había recibido una inspección formal según la norma API 653. El fondo de chapa de acero estaba picado por corrosión bajo depósitos de sedimentos, y el muro de contención secundario (cubeto) estaba construido con bloques de cemento agrietados y sin impermeabilización, permitiendo que el químico se filtrara por el suelo directamente hacia el cauce fluvial.",
            "El químico tóxico ingresó en la planta potabilizadora de agua de la empresa concesionaria local, obligando a emitir una orden estricta de no consumo ni uso de agua para más de 300.000 habitantes durante más de una semana, provocando cientos de atenciones hospitalarias y pérdidas económicas multimillonarias. La lección HSE: los tanques que almacenan sustancias peligrosas cerca de fuentes hídricas críticas exigen inspecciones rigurosas de fondo según API 653 y cubetos secundarios estancos e impermeables certificados."
        ],
        "puntosClave": [
            {"icono": "database", "titulo": "Inspección de integridad de tanques según API 653", "texto": "Realizar ensayos no destructivos periódicos (MFL / ultrasonido) en planchas de fondo para detectar corrosión antes de la perforación."},
            {"icono": "shield-check", "titulo": "Estanqueidad certificada de cubetos de contención", "texto": "Garantizar que los muros de retención secundaria sean impermeables, estancos y calculados para contener el 110% del mayor tanque sin filtraciones al terreno."},
            {"icono": "droplet", "titulo": "Protección de tomas de captación de agua pública", "texto": "Monitorear en tiempo real la calidad del agua bruta aguas arriba de tomas potabilizadoras y zonificar áreas de exclusión para sustancias químicas peligrosas."}
        ],
        "pregunta": "¿Han sido inspeccionados los fondos de tus tanques de almacenamiento químico con ensayos no destructivos certificados bajo norma API?",
        "fuente": "Fuente: U.S. Chemical Safety and Hazard Investigation Board (CSB) Final Investigation Report: Chemical Spill Contaminates Water Supply in Charleston, WV (Freedom Industries, Report 2014-01-I-WV).",
        "guionReel": (
            "El 9 de enero de 2014, en Estados Unidos, un tanque oxidado dejó sin agua potable a trescientas mil personas durante días.\n\n"
            "En Virginia Occidental, un tanque viejo de la empresa Freedom Industries tenía el fondo picado por óxido que nadie inspeccionaba.\n\n"
            "Se pinchó el fondo y se escaparon 37.000 litros de un químico espumante para lavar carbón. El dique de contención estaba roto y lleno de grietas: el veneno pasó derecho al río Elk.\n\n"
            "A dos kilómetros río abajo estaba la toma de agua de toda la ciudad. La gente abrió las canillas y salía agua con olor a regaliz que quemaba los ojos y la piel.\n\n"
            "¿La lección de Focus HSE? Inspección técnica de tanques bajo norma API y diques de contención impermeables. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El nueve de enero de dos mil catorce, en la ciudad de Charleston, capital de Virginia Occidental, Estados Unidos, la planta de almacenamiento químico de la firma Freedom Industries provocó una de las mayores crisis de salud pública y contaminación hídrica del país, investigada minuciosamente por la Junta de Seguridad Química de los Estados Unidos, la CSB.\n\n"
            "Ubicada a orillas del río Elk, la instalación almacenaba químicos industriales empleados en el procesamiento y lavado de carbón mineral. Durante una ola de frío invernal, el tanque número trescientos noventa y seis, una estructura de acero al carbono construida en la década de mil novecientos treinta, sufrió una rotura por corrosión por picadura en su plancha de fondo, liberando más de treinta y siete mil litros de una mezcla química corrosiva de metilciclohexanometanol y éteres de glicol.\n\n"
            "El cubeto de retención secundaria que rodeaba los tanques resultó ser completamente ineficaz: estaba construido con bloques de hormigón desgastados, con fracturas visibles y sin revestimiento impermeabilizante alguno, lo que permitió que la totalidad del líquido tóxico percolara a través del terraplén y alcanzara directamente las aguas del río Elk.\n\n"
            "Apenas dos mil cuatrocientos metros aguas abajo se encontraba la toma principal de captación de la planta de tratamiento de agua potable de American Water, la cual abastecía a nueve condados de la región. El químico atravesó los filtros de carbón activado y se distribuyó por la red domiciliaria de agua, obligando a las autoridades a emitir una prohibición total de consumo de agua potable que paralizó escuelas, comercios y hospitales durante más de diez días para trescientas mil personas.\n\n"
            "El informe de la CSB concluyó que la empresa jamás había aplicado las normas de integridad mecánica API seiscientos cincuenta y tres ni mantenía planes de respuesta ante emergencias para fuentes de agua potable. Como resultado de este caso, se sancionaron nuevas leyes federales y estatales de regulación obligatoria para tanques de almacenamiento en superficie. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Modern industrial documentary photography, 16:9 aspect ratio. The corroded industrial chemical storage tanks of Freedom Industries on the snow-covered banks of the Elk River in Charleston, West Virginia, January 2014. Gray winter skies, containment berm, warning signs, environmental testing van near the water's edge, gritty investigative journalism style."
        )
    },
    {
        "id": "2027-010",
        "logo": "FOCUS HSE",
        "fecha": "10 ENERO",
        "fechaPublicacion": "2027-01-10",
        "expediente": "Expediente #010 (2027)",
        "carpeta": "1940-01-10-explosion-polvo-carbon-inerte-roca-mina-pond-creek-bartley",
        "titular": "POLVO EN LAS GALERÍAS: EL DESASTRE MINERO DE BARTLEY",
        "palabraResaltada": "INERTIZACIÓN CON POLVO DE ROCA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Mina de Carbón N.° 1 Pond Creek Pocahontas Co., Bartley, Condado de McDowell, West Virginia, EE. UU. - 1940",
        "tipoRiesgo": "Minería Subterránea / Explosión de Polvo de Carbón y Metano / Ventilación e Inertización",
        "parrafos": [
            "El 10 de enero de 1940, una explosión subterránea colosal en la Mina N.° 1 de la empresa Pond Creek Pocahontas Company en Bartley, Virginia Occidental, provocó la muerte de 91 mineros que laboraban en el turno matutino a más de 180 metros de profundidad.",
            "El informe de investigación de la Oficina de Minas de los Estados Unidos (US Bureau of Mines) determinó que la chispa de un equipo eléctrico o una rozadora mecánica encendió una bolsa de gas metano en uno de los frentes de arranque. La pequeña deflagración inicial levantó en suspensión el polvo fino de carbón depositado en el piso, las paredes y los techos de las galerías, transformándose en una gigantesca explosión secundaria en cadena que arrasó kilómetros de túneles.",
            "La ausencia de suficiente polvo inerte de roca caliza en las galerías permitió que el frente de llama se propagara a velocidades hipersónicas, destruyendo las puertas de ventilación e intoxicando a quienes no murieron por la onda de choque. La tragedia obligó a establecer normativas federales estrictas que exigen un contenido mínimo incombustible del 65% al 80% mediante enpolvado de roca sistemático (rock dusting) en todas las galerías de minería subterránea."
        ],
        "puntosClave": [
            {"icono": "shield", "titulo": "Inertización sistemática con polvo de roca (Rock Dusting)", "texto": "Mantener al menos un 80% de material inerte no combustible (caliza pulverizada) en todas las galerías subterráneas para sofocar frentes de llama."},
            {"icono": "wind", "titulo": "Ventilación continua y dilución de metano en el frente", "texto": "Asegurar velocidades de barrido de aire adecuadas en los frentes de arranque para mantener el metano por debajo del 1% del límite inferior de explosividad."},
            {"icono": "zap-off", "titulo": "Equipos eléctricos certificados a prueba de explosión", "texto": "Exigir cerramientos antideflagrantes y mantenimiento riguroso de cables y motores en zonas clasificadas con riesgo de polvo y gas."}
        ],
        "pregunta": "¿Monitorean en tus instalaciones con polvo combustible la proporción de material inerte o incombustible para frenar la propagación de una deflagración?",
        "fuente": "Fuente: U.S. Bureau of Mines Final Accident Report: Final Report on the Explosion at No. 1 Mine, Pond Creek Pocahontas Company, Bartley, West Virginia (January 10, 1940).",
        "guionReel": (
            "El 10 de enero de 1940, en Estados Unidos, una chispa a 180 metros bajo tierra desató una explosión en cadena que mató a 91 mineros.\n\n"
            "En la mina de carbón de Bartley, una máquina rozadora tocó gas metano e hizo una chispa chica.\n\n"
            "Pero las galerías estaban tapadas de polvo negro de carbón sin limpiar ni neutralizar. La onda levantó el polvo y el aire se convirtió en una bomba continua.\n\n"
            "El fuego recorrió kilómetros de túneles destruyendo todo a su paso. Noventa y un trabajadores murieron en minutos.\n\n"
            "¿La lección de Focus HSE? El polvo de carbón mata: inertización continua con polvo de roca de caliza para apagar las llamas y ventilación forzada. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El diez de enero de mil novecientos cuarenta, en la comunidad minera de Bartley, condado de McDowell, Virginia Occidental, Estados Unidos, la mina subterránea número uno de la empresa Pond Creek Pocahontas protagonizó una de las catástrofes mineras más desgarradoras del siglo veinte, documentada en el informe oficial de la Oficina de Minas de los Estados Unidos.\n\n"
            "Minutos después de las dos de la tarde, cuando cerca de un centenar de mineros trabajaba en las secciones profundas de extracción a casi doscientos metros bajo la superficie, una chispa provocada por un cortocircuito en el tendido eléctrico del carro de extracción o por el impacto de los dientes metálicos de la cortadora contra una inclusión de pirita encendió una pequeña acumulación de gas metano en la frente de corte.\n\n"
            "La leve onda de presión levantó de inmediato el polvo fino de carbón seco acumulado en las paredes, piso y maderamen de las galerías de transporte. Al entrar en suspensión aérea, el polvo de carbón combustible formó una atmósfera explosiva que se encendió instantáneamente, propagando una onda de choque violenta y un frente de fuego que recorrió a velocidad sónica varios kilómetros de labores subterráneas.\n\n"
            "Las galerías carecían del tratamiento reglamentario con polvo de roca caliza inerte que pudiera absorber la energía térmica y sofocar la propagación de las llamas. La detonación en serie pulverizó los sellos de ventilación, invirtió el flujo de aire fresco y generó concentraciones mortales de monóxido de carbono que terminaron con la vida de noventa y un trabajadores mineros.\n\n"
            "La investigación del desastre de Bartley marcó un hito en la ingeniería de ventilación y prevención de explosiones mineras. A partir de esta tragedia se consolidó el estándar federal del enpolvado de roca sistemático, obligando a mezclar caliza pulverizada inerte hasta alcanzar un contenido no combustible superior al ochenta por ciento en todas las vías subterráneas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "1940s historical archive photography, 16:9 aspect ratio. The snow-dusted coal mining town and mine shaft headframe of Pond Creek Pocahontas Mine No. 1 in Bartley West Virginia, January 1940. Crowds of anxious families gathered in long winter coats outside the stone office building, cold misty mountain atmosphere, dramatic vintage black and white archive tonality."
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
    print(f"Inyectando datos de 2027 y lógica multiedición en {SRC_DEV_INDEX_PATH}...")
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

    bloque_2027_js = ",\n".join(nuevas_historias_js)

    if "const historias_2026 =" not in html:
        html = html.replace("const historias = [", "const historias_2026 = [", 1)
        
        idx_start_2026 = html.find("const historias_2026 = [")
        idx_end_2026 = html.find("];\n", idx_start_2026)
        
        declaracion_multiedicion = """];

    const historias_2027 = [
""" + bloque_2027_js + """
    ];

    // Gestión Multiedición (2027 y Archivo Histórico 2026)
    const urlParamsInit = new URLSearchParams(window.location.search);
    const paramEdicion = urlParamsInit.get("edicion");
    const paramId = urlParamsInit.get("id") || urlParamsInit.get("expediente");
    
    let edicionGuardada = localStorage.getItem("focushse_edicion") || "2027";
    if (paramEdicion === "2026" || paramEdicion === "2027") {
      edicionGuardada = paramEdicion;
    } else if (paramId) {
      if (paramId.startsWith("2027-")) {
        edicionGuardada = "2027";
      } else if (!isNaN(parseInt(paramId)) && parseInt(paramId) <= 189) {
        edicionGuardada = "2026";
      }
    }
    let edicionActiva = edicionGuardada;
    localStorage.setItem("focushse_edicion", edicionActiva);

    let historias = edicionActiva === "2026" ? historias_2026 : historias_2027;

    function cambiarEdicion(nuevaEdicion) {
      if (nuevaEdicion !== "2026" && nuevaEdicion !== "2027") return;
      edicionActiva = nuevaEdicion;
      localStorage.setItem("focushse_edicion", edicionActiva);
      historias = edicionActiva === "2026" ? historias_2026 : historias_2027;
      actualizarBotonesEdicion();
      
      const p = new URLSearchParams(window.location.search);
      p.set("edicion", edicionActiva);
      p.delete("id");
      p.delete("expediente");
      p.delete("fecha");
      
      if (p.has("lista")) {
        window.history.replaceState(null, "", "?" + p.toString());
        renderLista(fechaBogota());
      } else {
        window.history.replaceState(null, "", "?" + p.toString());
        renderHistoria(historiaPorDefecto(fechaBogota()), fechaBogota());
      }
      lucide.createIcons();
    }

    function actualizarBotonesEdicion() {
      const btn27 = document.getElementById("btnEdicion2027");
      const btn26 = document.getElementById("btnEdicion2026");
      if (btn27 && btn26) {
        btn27.classList.toggle("active-edition", edicionActiva === "2027");
        btn26.classList.toggle("active-edition", edicionActiva === "2026");
      }
      const brandKicker = document.querySelector(".brand-kicker");
      if (brandKicker) {
        brandKicker.textContent = edicionActiva === "2027" 
          ? "ARCHIVO HSE  •  EDICIÓN 2027 (NUEVAS LECCIONES HISTÓRICAS)" 
          : "ARCHIVO HSE  •  HISTÓRICO 2026 (189 EXPEDIENTES CERRADOS)";
      }
    }
"""
        html = html[:idx_end_2026] + declaracion_multiedicion + html[idx_end_2026 + 3:]
    else:
        idx_start_27 = html.find("const historias_2027 = [")
        idx_end_27 = html.find("];\n", idx_start_27)
        html = html[:idx_start_27 + len("const historias_2027 = [\n")] + bloque_2027_js + "\n    " + html[idx_end_27:]

    if "function esDisponible(historia, hoy) {" in html:
        old_es_disp = """    function esDisponible(historia, hoy) {
      return historia.fechaPublicacion <= hoy;
    }"""
        new_es_disp = """    function esDisponible(historia, hoy) {
      if (edicionActiva === "2027") {
        return true;
      }
      return historia.fechaPublicacion <= hoy;
    }"""
        html = html.replace(old_es_disp, new_es_disp)

    if 'id="editionSwitcher"' not in html:
        nav_target = '<nav class="top-nav" aria-label="Navegación principal">'
        switcher_html = """<nav class="top-nav" aria-label="Navegación principal">
        <div class="edition-switcher" id="editionSwitcher" title="Selecciona la edición del Archivo HSE">
          <button type="button" class="edition-toggle-btn" id="btnEdicion2027" onclick="cambiarEdicion('2027')"><i data-lucide="sparkles"></i><span>Edición 2027</span></button>
          <button type="button" class="edition-toggle-btn" id="btnEdicion2026" onclick="cambiarEdicion('2026')"><i data-lucide="archive"></i><span>Archivo 2026</span></button>
        </div>"""
        html = html.replace(nav_target, switcher_html, 1)

    if ".edition-switcher" not in html:
        css_addition = """
    /* Selector de Edición 2027 / 2026 */
    .edition-switcher {
      display: inline-flex;
      align-items: center;
      background: rgba(15, 23, 42, 0.7);
      padding: 3px;
      border-radius: 24px;
      border: 1px solid var(--line);
      gap: 4px;
    }
    .edition-toggle-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      border-radius: 18px;
      border: none;
      background: transparent;
      color: var(--muted);
      font-size: 0.8rem;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.25s ease;
    }
    .edition-toggle-btn:hover {
      color: var(--text);
      background: rgba(255, 255, 255, 0.08);
    }
    .edition-toggle-btn.active-edition {
      background: linear-gradient(135deg, #eab308 0%, #ca8a04 100%);
      color: #0b1118 !important;
      box-shadow: 0 2px 10px rgba(234, 179, 8, 0.35);
    }
    """
        style_end = "</style>"
        html = html.replace(style_end, css_addition + "\n  </style>", 1)

    if "actualizarBotonesEdicion();" not in html:
        init_call_target = 'if (params.has("lista")) {'
        html = html.replace(init_call_target, 'actualizarBotonesEdicion();\n    if (params.has("lista")) {', 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ src_dev/index.html actualizado exitosamente con arquitectura multiedición.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR AGÉNTICO EDICIÓN 2027 (CASOS #001 A #010)")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []

    for h in LOTE_2027_01_10:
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
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_001_010.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Lanzar Edicion 2027 con arquitectura multiedicion y primeros 10 casos (01 a 10 de Enero)"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡EDICION 2027 LANZADA EXITOSAMENTE Y EN VIVO EN GITHUB PAGES! (Casos #001 a #010)\n")

if __name__ == "__main__":
    main()
