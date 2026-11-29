# -*- coding: utf-8 -*-
"""
Regenerador Maestro: Enero 21 al 31 (Casos #021 al #031)
Guiones expandidos al estándar documental de 2 minutos (~280-320 palabras).
Síntesis Kokoro ONNX, portadas Pillow, actualización de dossiers y src_dev/index.html.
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

CASOS_ENERO_21_31 = [
    {
        "id": "2027-021",
        "fecha": "21 ENERO",
        "fechaPublicacion": "2027-01-21",
        "expediente": "#021 (2027)",
        "carpeta": "1969-01-21-fusion-parcial-reactor-caverna-lucens-suiza",
        "titular": "FUSIÓN EN LA CAVERNA: EL ACCIDENTE NUCLEAR DE LUCENS",
        "palabraResaltada": "CAVERNA",
        "subtitulo": "Corrosión galvánica por condensación, bloqueo de refrigeración y fusión del núcleo en reactor subterráneo.",
        "etiquetaImagen": "ENERGÍA NUCLEAR · DEFENSA EN PROFUNDIDAD",
        "tipoRiesgo": "Corrosión Bajo Paro Operativo y Contención Secundaria",
        "parrafos": [
            "El 21 de enero de 1969, en una caverna subterránea en Lucens, Suiza, el reactor experimental de agua pesada refrigerado por dióxido de carbono sufrió una fusión parcial del núcleo durante un arranque tras un prolongado paro de mantenimiento.",
            "La condensación ambiental en la caverna provocó corrosión galvánica en los tubos guía de magnesio del combustible de uranio. Al elevar la potencia, las escamas de óxido bloquearon el flujo de gas refrigerante, provocando el sobrecalentamiento e ignición del magnesio a más de 650 °C, que reventó el tubo de presión.",
            "La caverna excavada en roca y sus compuertas de hormigón retuvieron la radiactividad evitando víctimas en el exterior, pero el reactor quedó destruido. La tragedia demostró el principio de defensa en profundidad y la necesidad de inspeccionar sistemas críticos tras paradas prolongadas."
        ],
        "puntosClave": [
            "Corrosión galvánica acelerada por humedad y condensación durante períodos de parada no operativa.",
            "Bloqueo inadvertido de canales de refrigeración primaria que provocó ignición exotérmica del magnesio.",
            "Ruptura frágil del tubo de presión de circonio por sobrecalentamiento y choque térmico del refrigerante.",
            "Eficacia demostrada del concepto de contención secundaria pasiva para aislar contaminantes de alta energía."
        ],
        "pregunta": "¿Inspecciona rigurosamente su planta los equipos críticos contra corrosión oculta antes de arrancar tras un paro prolongado?",
        "fuente": "Swiss Federal Nuclear Safety Inspectorate (ENSI) Historical Report on Lucens Incident (1969)",
        "guionLargo": "El 21 de enero de 1969, en una profunda caverna excavada en la roca en Lucens, Suiza, el reactor nuclear experimental de agua pesada refrigerado por gas dióxido de carbono sufrió una fusión parcial de su núcleo que paralizó para siempre el programa de desarrollo atómico helvético. Durante los meses previos, la central había permanecido completamente detenida para extensas tareas de mantenimiento y resolución de anomalías mecánicas. En ese largo periodo de inactividad técnica, la humedad natural del ambiente subterráneo y las filtraciones de vapor causaron una severa condensación en la bóveda, provocando un fenómeno silencioso de corrosión galvánica y picaduras bajo tensión en los tubos guía de magnesio que encapsulaban las barras de combustible de uranio enriquecido. Al iniciar las maniobras de puesta en marcha y elevar paulatinamente la potencia térmica del núcleo, las escamas de óxido de magnesio desprendidas comenzaron a arrastrarse y acumularse en los estrechos canales de enfriamiento, bloqueando drásticamente el flujo del gas refrigerante. Privado de disipación de calor, el elemento combustible número cincuenta y nueve experimentó un aumento térmico descontrolado hasta alcanzar la temperatura de ignición del magnesio, superando los seiscientos cincuenta grados en pocos segundos. El violento fuego de magnesio fundió la camisa metálica de circonio y el uranio, provocando la explosión del tubo de presión que destruyó el tanque de agua pesada y liberó una onda de choque radiactiva hacia el interior de la caverna. Afortunadamente, los ingenieros habían diseñado la instalación bajo el principio de defensa en profundidad: la caverna excavada en roca sólida y las pesadas compuertas herméticas de hormigón reforzado resistieron la sobrepresión y sellaron por completo la contaminación en el subsuelo, evitando cualquier escape al exterior y salvando a la población vecina. Sin embargo, el reactor quedó contaminado de forma irreparable y fue clausurado definitivamente. El accidente de Lucens dejó una lección vital e imperecedera para la gestión de riesgos industriales: los periodos prolongados de paro y mantenimiento no detienen el deterioro de los equipos; al contrario, la inactividad, la humedad y la falta de flujo continuo pueden incubar mecanismos de falla latentes que desencadenan catástrofes durante el arranque. Asimismo, consagró la necesidad innegociable de contar con barreras pasivas secundarias que protejan a las personas cuando las salvaguardas primarias colapsan.",
        "guionReel": "21 de enero de 1969: El accidente nuclear de Lucens en Suiza. Corrosión en una caverna subterránea y la fusión parcial del núcleo."
    },
    {
        "id": "2027-022",
        "fecha": "22 ENERO",
        "fechaPublicacion": "2027-01-22",
        "expediente": "#022 (2027)",
        "carpeta": "1982-01-22-pista-hielo-vuelo-world-airways-30-boston",
        "titular": "PISTA DE CRISTAL: LA EXCURSIÓN DEL VUELO WORLD AIRWAYS 30",
        "palabraResaltada": "CRISTAL",
        "subtitulo": "Aterrizaje en pista con hielo glaseado sin fricción, toque largo y caída al mar: lecciones de coeficientes de frenado.",
        "etiquetaImagen": "PISTAS CONTAMINADAS · METEOROLOGÍA",
        "tipoRiesgo": "Frenado en Pistas Contaminadas y Criterios de Cierre Aeroportuario",
        "parrafos": [
            "El 22 de enero de 1982, el vuelo 30 de World Airways, un McDonnell Douglas DC-10 con 212 ocupantes, se salió de la pista 15R tras aterrizar en el Aeropuerto Logan de Boston, precipitándose en las gélidas aguas de Boston Harbor.",
            "Lloviznas heladas habían cubierto la pista de una capa invisible de hielo glaseado. A pesar de que vuelos previos habían reportado una acción de frenado de 'pobre a nula', la administración aeroportuaria no clausuró la pista para tratamiento químico.",
            "El DC-10 tomó contacto casi 800 metros después del umbral de pista a velocidad excesiva; los frenos antibloqueo no encontraron adherencia. La cabina se partió y dos pasajeros fallecieron ahogados. El accidente revolucionó la medición y reporte de fricción de pista (código Mu)."
        ],
        "puntosClave": [
            "Aterrizaje en pista contaminada con hielo liso bajo reportes de frenado 'pobre a nulo' no atendidos.",
            "Toque de ruedas largo más allá de la zona de toma de contacto que redujo la distancia útil de frenado.",
            "Pérdida total del coeficiente de fricción neumático-pavimento por hidroplaneo e hidrodeslizamiento sobre hielo.",
            "Obligación internacional de cierre inmediato de pistas y reporte estandarizado de estado de superficie (SNOWTAM)."
        ],
        "pregunta": "¿Se suspenden de inmediato las operaciones viales y de maniobra cuando las condiciones climáticas anulan la fricción del suelo?",
        "fuente": "National Transportation Safety Board (NTSB) Aircraft Accident Report NTSB/AAR-85/06",
        "guionLargo": "La noche del 22 de enero de 1982, el vuelo 30 de World Airways, un McDonnell Douglas DC-10 con más de doscientas personas a bordo, se preparaba para aterrizar en la pista 15R del Aeropuerto Logan de Boston tras un vuelo regular procedente de California. Una persistente llovizna helada y aguanieve habían cubierto el pavimento de una capa invisible de hielo glaseado, transformando la pista en una auténtica superficie de patinaje con un coeficiente de fricción efectivo prácticamente nulo. Minutos antes, los pilotos de otros dos aviones comerciales que habían logrado aterrizar reportaron con preocupación a la torre de control que la acción de frenado era de pobre a nula. A pesar de estas advertencias directas y críticas, la administración aeroportuaria no clausuró la pista ni ordenó el tratamiento químico urgente con urea o descongelantes mecánicos para evitar retrasos masivos en los itinerarios programados. Al realizar la aproximación final en medio de la tormenta, el DC-10 tocó tierra con una velocidad excesiva y casi ochocientos metros más allá del umbral designado de toma de contacto. Cuando la tripulación aplicó de inmediato los inversores de empuje y pisó a fondo los pedales de los frenos antibloqueo, las ruedas patinaron sobre la lámina de hielo sin encontrar ninguna adherencia ni resistencia mecánica. El gigantesco trirreactor recorrió los tres mil metros de la pista sin lograr desacelerar, arrasó las luces de balizamiento del extremo final y se precipitó violentamente por el terraplén hacia las gélidas aguas de Boston Harbor. El violento impacto partió la cabina de mandos en dos mitades y dos pasajeros de las primeras filas salieron despedidos, desapareciendo en el agua helada antes de poder ser rescatados. La investigación oficial de la NTSB determinó que la falta de protocolos estrictos para el cierre preventivo de pistas contaminadas fue el factor determinante que provocó el siniestro. Esta tragedia forzó la adopción universal de mediciones obligatorias de coeficiente de fricción mediante vehículos instrumentados especiales, el reporte estandarizado y en tiempo real del estado del pavimento a las tripulaciones, y la regla innegociable de que ante reportes de frenado nulo, la pista debe cerrarse de inmediato sin importar ninguna presión comercial de itinerario. Por último, el accidente impulsó la creación de barreras de contención de hormigón celular y lechos de frenado especiales (EMAS) al final de las pistas de aterrizaje comerciales para desacelerar y atrapar con seguridad a las aeronaves que no logren detenerse a tiempo sobre superficies contaminadas.",
        "guionReel": "22 de enero de 1982: El vuelo World Airways 30 en Boston. Aterrizaje sobre hielo liso, pérdida total de frenos y caída al mar."
    },
    {
        "id": "2027-023",
        "fecha": "23 ENERO",
        "fechaPublicacion": "2027-01-23",
        "expediente": "#023 (2027)",
        "carpeta": "1969-01-23-incendio-refineria-shell-montreal-este-destilacion",
        "titular": "FUEGO EN LA DESTILACIÓN: EL SINIESTRO DE SHELL MONTREAL ESTE",
        "palabraResaltada": "DESTILACIÓN",
        "subtitulo": "Fractura de tubería de hidrocarburos calientes por choque térmico y vibración: necesidad de ignifugado estructural.",
        "etiquetaImagen": "REFINACIÓN · SEGURIDAD CONTRA INCENDIOS",
        "tipoRiesgo": "Fragilización por Frío, Fugas en Alta Temperatura e Ignifugado Pasivo",
        "parrafos": [
            "El 23 de enero de 1969, en la refinería Shell de Montreal Este, Canadá, una intensa ola de frío polar combinada con choques térmicos provocó la fractura súbita de una tubería de nafta caliente en la unidad de destilación atmosférica.",
            "Los hidrocarburos a más de 180 °C formaron una nube de vapor que encendió rápidamente en un horno cercano. El fuego envolvió las columnas de destilación, colapsando los soportes estructurales de acero que carecían de revestimiento ignífugo (fireproofing).",
            "El incendio ardió durante más de 36 horas, causando cuantiosas pérdidas materiales y paralizando la producción. El accidente impulsó los estándares de protección pasiva contra fuego en estructuras metálicas y el monitoreo de vibraciones en líneas de proceso."
        ],
        "puntosClave": [
            "Fractura frágil de acero al carbono sometido a temperaturas ambientales bajo cero y cargas de vibración cíclica.",
            "Fuga masiva de hidrocarburos sobrecalentados que encontraron ignición en hornos no aislados por distancia de seguridad.",
            "Pérdida de capacidad portante del acero estructural desprotegido al superar los 550 °C bajo fuego de chorro.",
            "Implantación mandatoria de recubrimientos de concreto ignífugo en soportes de tuberías y faldones de columnas de fraccionamiento."
        ],
        "pregunta": "¿Cuentan las estructuras de soporte de sus equipos de hidrocarburos con protección ignífuga pasiva para resistir el fuego?",
        "fuente": "National Fire Protection Association (NFPA) Case History Archives & Hydrocarbon Processing Safety Records",
        "guionLargo": "El 23 de enero de 1969, un descomunal incendio envolvió por completo la unidad de destilación atmosférica en la refinería de Shell en Montreal Este, Canadá, paralizando las operaciones del polo petroquímico y causando daños multimillonarios durante una ola de frío ártico con temperaturas extremas bajo cero. La unidad operaba a su máxima capacidad procesando crudo mediante una línea de recirculación de nafta liviana a alta temperatura. Dicha tubería de acero al carbono de cuatro pulgadas venía experimentando severas vibraciones mecánicas continuas provocadas por fluctuaciones hidráulicas de las bombas de carga y turbulencias en las válvulas de control. Bajo el frío polar exterior, el acero convencional sufrió el fenómeno metalúrgico de transición dúctil a frágil, perdiendo drásticamente su tenacidad al impacto frente a cargas cíclicas repetidas. Súbitamente, una de las conexiones bridadas no soportó la combinación de contracción térmica y fatiga mecánica, fracturándose de golpe y liberando un chorro presurizado de hidrocarburos calientes a más de ciento ochenta grados. El líquido se vaporizó instantáneamente en contacto con el aire gélido, formando una gigantesca nube inflamable a nivel de piso que se desplazó hacia los quemadores encendidos de un horno de proceso adyacente. La ignición desató una descomunal bola de fuego con temperaturas superiores a los mil grados que envolvió las torres de fraccionamiento. Como las columnas y vigas metálicas que sostenían los puentes de tuberías no contaban con revestimiento ignífugo pasivo, el acero estructural alcanzó rápidamente su temperatura crítica de quinientos grados, perdiendo su resistencia portante y colapsando en una falla en cadena que derribó múltiples líneas de proceso cargadas de combustible, alimentando las llamas durante más de treinta y seis horas consecutivas. El siniestro de Shell Montreal dejó lecciones fundamentales para la seguridad de procesos en climas severos: las líneas calientes expuestas al frío deben monitorearse rigurosamente contra choques térmicos y fatiga vibratoria, y toda estructura metálica que sostenga tuberías con inventarios inflamables debe estar protegida con concreto ignífugo para evitar un colapso estructural inmediato durante una emergencia por fuego. Del mismo modo, la catástrofe demostró la importancia crítica de instalar detectores fijos de mezclas inflamables con alarmas sonoras vinculadas a válvulas de corte automático a control remoto, evitando que una fuga en una tubería secundaria se convierta en una conflagración que consuma la refinería entera.",
        "guionReel": "23 de enero de 1969: Incendio en la refinería Shell de Montreal. Choque térmico, rotura de tubería y colapso estructural sin ignifugado."
    },
    {
        "id": "2027-024",
        "fecha": "24 ENERO",
        "fechaPublicacion": "2027-01-24",
        "expediente": "#024 (2027)",
        "carpeta": "1960-01-24-colapso-masivo-pilares-mina-coalbrook-sudafrica",
        "titular": "EL COLAPSO DE COALBROOK: EL MAYOR DESASTRE MINERO DE SUDÁFRICA",
        "palabraResaltada": "COALBROOK",
        "subtitulo": "Adelgazamiento imprudente de pilares de carbón, falla por sobrecarga en cascada y 435 mineros sepultados.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · GEOMECÁNICA",
        "tipoRiesgo": "Estabilidad Geomecánica y Colapso Catastrófico de Pilares",
        "parrafos": [
            "El 24 de enero de 1960, en la mina Coalbrook North en Sudáfrica, colapsaron más de 900 pilares de carbón en un área de tres kilómetros cuadrados a 180 metros de profundidad. Murieron sepultados 435 mineros en la peor tragedia minera del continente africano.",
            "Para aumentar la extracción a bajo costo, la gerencia ordenó rebajar las dimensiones de los pilares de sostenimiento dejados en explotaciones previas. Esta práctica redujo el factor de seguridad por debajo de los límites elásticos del manto rocoso.",
            "El colapso de un pilar sobrecargado desencadenó un fallo en cadena inmediato: el peso del techo se transfirió a los pilares adyacentes, aplastándolos en minutos. El desastre sentó las bases de la moderna geomecánica minera y los factores de seguridad innegociables."
        ],
        "puntosClave": [
            "Extracción no autorizada de carbón de pilares de sostenimiento existentes ('despilaramiento' imprudente).",
            "Mecanismo de falla progresiva en cascada por transferencia repentina de carga del estrato sobrecargado.",
            "Desplazamiento violento de millones de metros cúbicos de aire que destruyó tiros y jaulas de evacuación.",
            "Creación del Instituto de Investigación Geomecánica y formulación de la fórmula de Salamon-Munro para diseño de pilares."
        ],
        "pregunta": "¿Se respetan estrictamente los factores de seguridad estructurales calculados sin recortar márgenes por presiones de producción?",
        "fuente": "Republic of South Africa Commission of Inquiry into the Coalbrook Colliery Disaster (1960)",
        "guionLargo": "El 24 de enero de 1960, la mina de carbón Coalbrook North en la provincia de Orange Free State, Sudáfrica, se convirtió en el escenario del mayor desastre minero de la historia del continente africano, cuando cuatrocientos treinta y cinco trabajadores quedaron atrapados para siempre bajo tierra a casi doscientos metros de profundidad. Durante años, la dirección de la empresa minera había implementado una agresiva y peligrosa práctica de explotación conocida como despilaramiento: para maximizar el tonelaje de carbón extraído al menor costo y evitar el gasto en sostenimiento artificial, se ordenó a los mineros rebajar y recortar progresivamente las dimensiones de las gigantescas columnas de carbón natural que habían sido dejadas como pilares de soporte para sostener el peso de la montaña. Esta imprudente práctica redujo los factores de seguridad geomecánicos por debajo de los límites elásticos de la roca. A las siete de la tarde de aquel día, un pilar sobrecargado no resistió la inmensa presión del estrato superior de arenisca y reventó de forma explosiva. De inmediato se desató un devastador efecto dominó en cadena: el colosal peso del techo rocoso se transfirió instantáneamente a los pilares vecinos que ya estaban debilitados, haciéndolos fallar por aplastamiento uno tras otro en cuestión de segundos. Más de novecientos pilares de carbón estallaron simultáneamente a lo largo de un área superior a los tres kilómetros cuadrados de galerías subterráneas. El techo entero de la mina se desplomó de golpe, generando una violenta onda de aire comprimido que salió disparada por los tiros de ventilación con la fuerza destructiva de un huracán, arrancando rieles, destruyendo las jaulas de izaje y sepultando bajo millones de toneladas de roca a los cuatrocientos treinta y cinco mineros en sus frentes de arranque. Ninguno de los trabajadores logró sobrevivir. La catástrofe de Coalbrook impulsó una revolución mundial en la geomecánica minera moderna: se formularon nuevas ecuaciones matemáticas para el cálculo de dimensiones críticas de pilares, se crearon institutos de investigación de mecánica de rocas y se prohibió terminantemente el debilitamiento de soportes estructurales sin el empleo de sistemas de relleno hidráulico consolidado para garantizar la estabilidad del terreno. La tragedia de Coalbrook sigue siendo recordada en la minería mundial como la prueba irrefutable de que la geomecánica y la estabilidad del terreno son barreras de vida o muerte que jamás deben someterse a la rentabilidad económica.",
        "guionReel": "24 de enero de 1960: El desastre minero de Coalbrook en Sudáfrica. Colapso en cadena de 900 pilares y 435 mineros atrapados."
    },
    {
        "id": "2027-025",
        "fecha": "25 ENERO",
        "fechaPublicacion": "2027-01-25",
        "expediente": "#025 (2027)",
        "carpeta": "2019-01-25-tsunami-lodo-ruptura-presa-brumadinho-vale",
        "titular": "EL TSUNAMI DE LODO: LA RUPTURA DE LA PRESA DE BRUMADINHO",
        "palabraResaltada": "BRUMADINHO",
        "subtitulo": "Licuefacción estática en dique de relaves aguas arriba y ubicación criminal del comedor en la línea de fuego: 270 muertos.",
        "etiquetaImagen": "PRESAS DE RELAVES · LICUEFACCIÓN",
        "tipoRiesgo": "Estabilidad de Presas de Residuos Mineros y Emplazamiento de Instalaciones",
        "parrafos": [
            "El 25 de enero de 2019, colapsó instantáneamente la presa B1 de relaves mineros de Vale en Brumadinho, Brasil. Doce millones de metros cúbicos de lodo líquido arrasaron las instalaciones administrativas de la mina y comunidades aguas abajo, cobrando 270 vidas.",
            "Construida con el método de recrecimiento aguas arriba (levantando nuevos muros sobre los propios lodos previos), la presa sufrió licuefacción estática: los lodos saturados perdieron su cohesión y se comportaron súbitamente como un fluido sin aviso visual previo.",
            "Agravando el desastre, el comedor corporativo y las oficinas operativas estaban ubicados directamente al pie del dique en la trayectoria de flujo. Brumadinho impulsó la prohibición mundial del método de recrecimiento aguas arriba y el estándar global de relaves (GISTM)."
        ],
        "puntosClave": [
            "Falla por licuefacción estática en depósitos de relaves de hierro con drenaje interno deficiente.",
            "Vulnerabilidad intrínseca del método de construcción aguas arriba ante aumentos del nivel freático.",
            "Ubicación de campamentos, comedores y talleres dentro de la zona de inundación letal inmediata (auto-salvamento imposible).",
            "Adopción obligatoria del Estándar Global de Gestión de Relaves Mineros (GISTM) y desmantelamiento de presas críticas."
        ],
        "pregunta": "¿Existen oficinas, comedores o puestos de trabajo permanentes ubicados en la línea de fuego directa de presas o tanques mayores?",
        "fuente": "Agência Nacional de Mineração (ANM Brasil) Relatório de Investigação Brumadinho & Expert Panel Report (2019)",
        "guionLargo": "El 25 de enero de 2019, la presa de relaves mineros número uno de la empresa Vale en Brumadinho, Brasil, colapsó de manera instantánea y catastrófica sin emitir un solo segundo de advertencia sonora, sirenas de evacuación ni señales visuales previas, desatando un descomunal tsunami de doce millones de metros cúbicos de lodo tóxico que cobró la vida de doscientas setenta personas. La presa, de ochenta y seis metros de altura, había sido construida mediante el método de recrecimiento aguas arriba: un sistema constructivo históricamente económico pero extremadamente vulnerable, donde cada nuevo muro perimetral se levanta directamente apoyado sobre los propios lodos húmedos depositados en las etapas operativas anteriores. A lo largo de los años, deficiencias crónicas en los sistemas de drenaje interno y la falta de disipación de las presiones de poros provocaron que el depósito sufriera el fenómeno de licuefacción estática: sin necesidad de que ocurriera un sismo ni una lluvia torrencial, las tensiones internas hicieron que los lodos de mineral de hierro perdieran repentinamente toda su resistencia al corte, transformándose de un estado sólido a comportarse como un fluido pesado y denso en menos de diez segundos. Para agravar la negligencia corporativa, las oficinas administrativas, los talleres de mantenimiento y el comedor central de la mina habían sido construidos al pie del dique, directamente en la línea de fuego de la cuenca de descarga. Cuando la pared de contención se desintegró a las doce y veintiocho del mediodía, la gigantesca avalancha de lodo arrasó las instalaciones a gran velocidad mientras cientos de operarios almorzaban en el comedor, impidiendo cualquier posibilidad de reacción o auto-salvamento. Brumadinho conmocionó a la comunidad internacional y forzó a los gobiernos a prohibir definitivamente las presas de recrecimiento aguas arriba en todo el mundo. Asimismo, dio origen al Estándar Global de Gestión de Relaves Mineros y consagró una directriz inquebrantable de seguridad de procesos: jamás se debe ubicar puestos de trabajo ni infraestructura con personas en la trayectoria de flujo potencial de un depósito masivo de residuos industriales. Asimismo, el desastre aceleró el monitoreo satelital por radar interferométrico en tiempo real para detectar deformaciones milimétricas en presas críticas, garantizando que ante cualquier indicio de inestabilidad geomecánica se evacúe inmediatamente a las comunidades aguas abajo.",
        "guionReel": "25 de enero de 2019: La catástrofe de Brumadinho en Brasil. Licuefacción en presa de relaves mineros y 270 vidas perdidas bajo el lodo."
    },
    {
        "id": "2027-026",
        "fecha": "26 ENERO",
        "fechaPublicacion": "2027-01-26",
        "expediente": "#026 (2027)",
        "carpeta": "2001-01-26-terremoto-bhuj-gujarat-rotura-ductos-industriales",
        "titular": "FRACTURA EN GUJARAT: LECCIONES DEL TERREMOTO DE BHUJ",
        "palabraResaltada": "GUJARAT",
        "subtitulo": "Sismo de 7,7 y colapso de conexiones rígidas en tanques de almacenamiento y tuberías industriales: protección sismorresistente.",
        "etiquetaImagen": "DISEÑO SISMORRESISTENTE · TUBERÍAS",
        "tipoRiesgo": "Integridad Estructural Ante Terremotos y Flexibilidad en Conexiones",
        "parrafos": [
            "El 26 de enero de 2001, un devastador sismo de magnitud 7,7 sacudió el distrito de Kutch en Gujarat, India. Además del colapso de miles de edificios, el terremoto causó daños severos en terminales portuarias, plantas químicas y parques de tanques.",
            "Las ondas sísmicas generaron el fenómeno de 'sloshing' (oleaje violento de líquidos dentro de grandes tanques de almacenamiento), abombando paredes cilíndricas y arrancando techos flotantes. Las conexiones de tuberías rígidas a bombas y recipientes se fracturaron por corte.",
            "Se liberaron hidrocarburos y sustancias químicas, provocando incendios y contaminación costera. Las lecciones de Bhuj condujeron a la exigencia de juntas de expansión flexibles antisísmicas y sistemas de corte automático por sensores de aceleración en instalaciones de alto riesgo."
        ],
        "puntosClave": [
            "Fuerzas hidrodinámicas de oleaje interno (sloshing) que deforman plásticamente el casco de tanques de almacenamiento cilíndricos.",
            "Ruptura de boquillas y válvulas rígidas por desplazamientos diferenciales entre cimientos de tanques y racks de tuberías.",
            "Pérdida de energía eléctrica de respaldo por volcamiento de transformadores no anclados mecánicamente a sus pedestales.",
            "Normas de diseño sismo-resistente API 650 Anexo E para almacenamiento de líquidos y arriostramientos dinámicos obligatorios."
        ],
        "pregunta": "¿Tienen sus tuberías y tanques conexiones flexibles diseñadas para absorber movimientos diferenciales bruscos del terreno?",
        "fuente": "Earthquake Engineering Research Institute (EERI) Special Report on the Gujarat Earthquake of January 26, 2001",
        "guionLargo": "El 26 de enero de 2001, mientras millones de personas celebraban el Día de la República, un devastador sismo de magnitud 7,7 en la escala de Richter sacudió con violencia el distrito de Kutch en el estado de Gujarat, India, provocando más de veinte mil víctimas fatales y destruyendo importantes complejos petroquímicos, terminales marítimas y parques de almacenamiento de hidrocarburos. Durante el terremoto, las fallas más graves en las plantas industriales no se debieron únicamente al colapso de edificios civiles, sino a la incapacidad estructural de los sistemas de contención y tuberías para absorber las aceleraciones del terreno. En los parques de almacenamiento, los millones de litros de crudo y solventes almacenados en tanques cilíndricos de acero experimentaron el destructivo fenómeno hidrodinámico de sloshing: olas internas de gran masa que impactaron con violencia contra el borde superior de los tanques, deformando las paredes metálicas y arrancando los techos flotantes. Simultáneamente, las tuberías de proceso estaban unidas de forma totalmente rígida a las boquillas de los tanques y a las bases de las bombas. Cuando el suelo se desplazó de manera diferencial entre los cimientos, las fuerzas cortantes fracturaron al instante las válvulas de hierro fundido y las conexiones bridadas, liberando miles de toneladas de hidrocarburos volátiles que desataron incendios incontrolables en múltiples plantas. Para empeorar la respuesta de emergencia, los transformadores eléctricos y generadores diésel no estaban anclados mecánicamente a sus pedestales de hormigón, volcando durante el sismo y dejando a las brigadas sin suministro de energía ni agua presurizada para combatir las llamas. Las lecciones técnicas aprendidas tras el terremoto de Gujarat forzaron la actualización de las normas internacionales API 650 para el diseño sismorresistente de tanques de almacenamiento, estableciendo la obligación de calcular el francobordo contra oleaje interno, asegurar el anclaje mecánico de equipos críticos y colocar fuelles y juntas de expansión flexibles en todas las tuberías de proceso para evitar roturas catastróficas durante un sismo. Por último, el sismo de Gujarat evidenció la necesidad imperiosa de contar con protocolos de aislamiento y drenaje rápido de líneas de combustible ante movimientos telúricos, garantizando que las instalaciones industriales cuenten con sistemas de extinción independientes con fuentes de energía auxiliar totalmente redundantes y protegidas contra el sismo.",
        "guionReel": "26 de enero de 2001: El terremoto de Bhuj en la India. Oleaje interno destructivo en tanques de combustible y la necesidad de juntas flexibles."
    },
    {
        "id": "2027-027",
        "fecha": "27 ENERO",
        "fechaPublicacion": "2027-01-27",
        "expediente": "#027 (2027)",
        "carpeta": "1967-01-27-incendio-capsula-apolo-1-oxigeno-puro-nasa",
        "titular": "FUEGO EN LA RAMPA: EL SACRIFICIO DEL APOLO 1",
        "palabraResaltada": "APOLO",
        "subtitulo": "Atmósfera presurizada de oxígeno puro, materiales combustibles en cabina y escotilla de apertura lenta hacia adentro.",
        "etiquetaImagen": "AERONÁUTICA Y ESPACIO · OXÍGENO PURO",
        "tipoRiesgo": "Atmósferas Enriquecidas en Oxígeno y Evacuación de Emergencia",
        "parrafos": [
            "El 27 de enero de 1967, durante una prueba simulada en la plataforma 34 de Cabo Cañaveral, un incendio fulminante en el módulo de mando del Apolo 1 causó la muerte de los astronautas Gus Grissom, Ed White y Roger Chaffee.",
            "La cabina estaba presurizada con 100% oxígeno puro a 16,7 psi (sobrepresión). En esa atmósfera hiperóxica, materiales comunes como velcro, redes de nylon y aislantes se volvieron hipercombustibles. Un arco eléctrico en un cable mal aislado desató un fuego incontrolable en segundos.",
            "La presión interna de los gases calientes selló la escotilla, que abría hacia adentro y requería herramientas manuales durante 90 segundos para abrirse. El sacrificio del Apolo 1 obligó a erradicar el oxígeno puro en pruebas terrestres e instauró escotillas de escape rápido en 3 segundos."
        ],
        "puntosClave": [
            "Peligro extremo de inflamabilidad en atmósferas enriquecidas con oxígeno al 100% a sobrepresión positiva.",
            "Presencia masiva de materiales poliméricos combustibles no ignífugos en el interior de un recinto confinado presurizado.",
            "Diseño de escotilla que abría hacia adentro bloqueada mecánicamente por la sobrepresión interna del propio incendio.",
            "Rediseño radical del programa espacial: escotilla de escape exterior de apertura explosiva rápida en menos de cinco segundos."
        ],
        "pregunta": "¿Se controla y monitorea estrictamente la concentración de oxígeno en espacios confinados para evitar enriquecimientos que faciliten la ignición?",
        "fuente": "NASA Apollo 204 Review Board Report (Phillips Report) & NASA Historical Reference Collection (1967)",
        "guionLargo": "El 27 de enero de 1967, durante una prueba de cuenta regresiva simulada en la plataforma de lanzamiento 34 de Cabo Cañaveral, un violento incendio dentro del módulo de mando del Apolo 1 provocó la trágica muerte de los astronautas Gus Grissom, Ed White y Roger Chaffee, paralizando el programa espacial estadounidense y obligando a una reingeniería absoluta de la nave. Para simplificar el control de presión y aligerar el peso estructural del vehículo, la NASA había diseñado la cabina para operar con una atmósfera de cien por ciento oxígeno puro a una sobrepresión de dieciséis libras por pulgada cuadrada durante las pruebas en tierra. En un ambiente saturado de oxígeno a sobrepresión, la física de la combustión cambia radicalmente: materiales cotidianos que al aire normal son autoextinguibles, como el velcro adhesivo, redes de nylon, espumas y aislamientos plásticos, se convierten en sustancias hipercombustibles que arden con violencia casi explosiva. Mientras los astronautas completaban listas de verificación amarrados a sus asientos, un cable eléctrico mal protegido bajo el piso rozó contra una línea de refrigeración metálica, desatando un pequeño arco eléctrico. En fracciones de segundo, la chispa encendió los materiales poliméricos y el fuego se transformó en una llamarada destructiva que inundó la cabina de calor y gases tóxicos. La tripulación intentó desesperadamente abrir la escotilla de escape para evacuar, pero su diseño requería accionar un complejo mecanismo manual de cerrojos hacia el interior; la descomunal sobrepresión generada por el aire sobrecalentado selló la compuerta contra el marco con una fuerza de varias toneladas, haciendo humanamente imposible abrirla desde adentro. Los rescatistas tardaron más de cinco minutos en forzar la puerta desde el exterior, encontrando a los tres astronautas fallecidos por asfixia por inhalación de monóxido de carbono. El sacrificio del Apolo 1 obligó a la NASA a rediseñar por completo la seguridad de sus naves: se prohibió el uso de oxígeno puro a presión en pruebas terrestres, se erradicaron todos los materiales inflamables del interior y se inventó una escotilla de escape de apertura rápida hacia afuera capaz de abrirse en menos de cinco segundos. Esta dolorosa lección demostró que ante atmósferas enriquecidas con oxígeno, los márgenes de seguridad convencionales se anulan por completo, requiriendo un control estricto de cualquier fuente de energía estática o eléctrica.",
        "guionReel": "27 de enero de 1967: La tragedia del Apolo 1 en Cabo Cañaveral. Oxígeno puro a presión, una chispa eléctrica y una escotilla bloqueada."
    },
    {
        "id": "2027-028",
        "fecha": "28 ENERO",
        "fechaPublicacion": "2027-01-28",
        "expediente": "#028 (2027)",
        "carpeta": "1986-01-28-desintegracion-transbordador-challenger-o-rings",
        "titular": "CRISTALIZACIÓN EN FRÍO: LA TRAGEDIA DEL CHALLENGER",
        "palabraResaltada": "CHALLENGER",
        "subtitulo": "Pérdida de elasticidad de juntas O-rings por congelamiento y normalización de la desviación organizativa: 7 astronautas.",
        "etiquetaImagen": "CULTURA DE SEGURIDAD · NORMALIZACIÓN DEL RIESGO",
        "tipoRiesgo": "Límites Operativos de Materiales Elastómeros y Presión Organizacional",
        "parrafos": [
            "El 28 de enero de 1986, 73 segundos después de despegar de Florida, el transbordador espacial Challenger se desintegró en el aire en la misión STS-51-L, muriendo sus siete tripulantes, incluida la maestra Christa McAuliffe.",
            "Una helada sin precedentes enfrió la rampa de lanzamiento por debajo de cero grados. Las juntas tóricas (O-rings) de caucho fluoroelastomérico en el cohete propulsor sólido derecho se endurecieron, perdiendo su resiliencia elástica para sellar la junta del segmento ante la sobrepresión del encendido.",
            "Gases a 3.000 °C escaparon como un soplete, quemando el puntal de unión y perforando el tanque externo de hidrógeno líquido. La Comisión Rogers reveló que los ingenieros advirtieron del peligro la noche previa, pero la gerencia desestimó la alerta técnica bajo presión de calendario."
        ],
        "puntosClave": [
            "Pérdida de resiliencia y capacidad de sellado dinámico de juntas elastoméricas fuera del rango térmico de homologación.",
            "Fenómeno sociotécnico de 'normalización de la desviación': aceptar anomalías previas de erosión como si fueran operativas.",
            "Silenciamiento y desestimación de advertencias técnicas formuladas por los ingenieros de diseño frente a presiones gerenciales.",
            "Reestructuración profunda de la cultura de seguridad de la NASA y canales independientes para reportes anónimos de riesgo."
        ],
        "pregunta": "¿Se respeta el límite técnico de diseño de un material o se autoriza operar fuera de rango bajo presiones de entrega o cronograma?",
        "fuente": "Report of the Presidential Commission on the Space Shuttle Challenger Accident (Rogers Commission Report, 1986)",
        "guionLargo": "La gélida mañana del 28 de enero de 1986, el transbordador espacial Challenger se desintegró en una colosal bola de fuego apenas setenta y tres segundos después de despegar desde el Centro Espacial Kennedy en Florida, cobrando la vida de sus siete astronautas frente a millones de personas que seguían la misión en directo a través de la televisión. Una ola de frío polar sin precedentes había azotado la zona durante la madrugada, cubriendo la torre de lanzamiento de estalactitas de hielo y bajando la temperatura a casi cero grados centígrados, muy por debajo de los límites operativos en los que el sistema de propulsión había sido certificado. Las juntas tóricas de goma fluoroelastomérica, conocidas como O-rings, instaladas para sellar los segmentos de los gigantescos cohetes propulsores de combustible sólido, perdieron drásticamente su elasticidad y capacidad de recuperación elástica debido al congelamiento extremo del material. La noche previa al lanzamiento, los ingenieros de diseño de la empresa fabricante Morton Thiokol advirtieron con firmeza a los directivos de la NASA que los anillos de goma congelados no sellarían a tiempo la junta frente a la sobrepresión del encendido, recomendando unánimemente postergar el despegue. Sin embargo, bajo una severa presión política, comercial y mediática por mantener el estricto calendario de lanzamientos, los directores desestimaron las advertencias técnicas y presionaron a los ingenieros hasta forzarlos a revertir su dictamen. Al momento del despegue, los gases de combustión a más de tres mil grados escaparon por la junta que no logró cerrar, actuando como un soplete continuo que quemó el soporte estructural y perforó el tanque externo de hidrógeno líquido a gran altitud. La posterior investigación de la Comisión Rogers desentrañó las causas organizativas profundas y acuñó el concepto fundamental de la normalización de la desviación: cuando una empresa o agencia se acostumbra a operar tolerando anomalías y fallas técnicas previas porque hasta ese momento no han causado una catástrofe, el riesgo latente se acumula de manera silenciosa e inexorable hasta que el desastre se vuelve inevitable y cobra vidas humanas inocentes. Challenger transformó para siempre la cultura industrial aeroespacial, instaurando la doctrina de que los límites operativos de diseño y las recomendaciones de los ingenieros en el terreno son mandatorios y tienen prioridad absoluta sobre cualquier presión comercial o política de calendario.",
        "guionReel": "28 de enero de 1986: La tragedia del transbordador Challenger. Juntas de goma congeladas, advertencias ignoradas y la normalización del riesgo."
    },
    {
        "id": "2027-029",
        "fecha": "29 ENERO",
        "fechaPublicacion": "2027-01-29",
        "expediente": "#029 (2027)",
        "carpeta": "2003-01-29-explosion-polvo-polietileno-west-pharmaceutical",
        "titular": "POLVO EN EL FALSO TECHO: LA EXPLOSIÓN DE WEST PHARMACEUTICAL",
        "palabraResaltada": "TECHO",
        "subtitulo": "Acumulación inadvertida de polvo combustible sobre cielorraso suspendido y explosión secundaria masiva: 6 muertos.",
        "etiquetaImagen": "POLVO COMBUSTIBLE · ESPACIOS OCULTOS",
        "tipoRiesgo": "Explosiones Secundarias de Polvo y Buenas Prácticas de Housekeeping",
        "parrafos": [
            "El 29 de enero de 2003, en Kinston, Carolina del Norte, la planta de West Pharmaceutical Services sufrió una colosal explosión que destruyó el complejo productivo de componentes médicos. Fallecieron 6 trabajadores y 38 resultaron heridos.",
            "En el proceso se aplicaba polvo fino de polietileno antiadherente. Con los años, el polvo fugitivo fue transportado por corrientes de ventilación y se depositó sobre las losetas del falso techo suspendido, acumulando toneladas de combustible invisible sobre las áreas de trabajo.",
            "Una ignición localizada en una secadora generó una pequeña sobrepresión primaria que derribó las placas del cielorraso. El polvo suspendido en el aire formó una nube explosiva de gran volumen que detonó en una catastrófica explosión secundaria. El informe CSB impulsó la regulación nacional de polvo combustible."
        ],
        "puntosClave": [
            "Acumulación peligrosa de polvo orgánico combustible fino en espacios ciegos e inaccesibles sobre falsos techos.",
            "Mecanismo devastador de deflagración en dos etapas: explosión primaria débil que dispersa capas de polvo latente.",
            "Falsa sensación de seguridad: las áreas de piso y mesas estaban limpias mientras toneladas de combustible colgaban arriba.",
            "Adopción obligatoria de la norma NFPA 654 para prevención de explosiones de partículas sólidas combustibles."
        ],
        "pregunta": "¿Se inspeccionan y limpian periódicamente los falsos techos, vigas altas y ductos ocultos donde pueda acumularse polvo combustible?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB) Investigation Report No. 2003-07-I-NC",
        "guionLargo": "El 29 de enero de 2003, las instalaciones de la empresa farmacéutica West Pharmaceutical Services en Kinston, Carolina del Norte, fueron completamente arrasadas por una devastadora explosión de polvo combustible que cobró la vida de seis trabajadores y dejó gravemente heridas a treinta y ocho personas. La planta se dedicaba a la fabricación a gran escala de tapones de caucho sintético y émbolos para jeringas médicas y frascos de medicamentos. Para evitar que las láminas de goma caliente se pegaran entre sí durante las fases de enfriamiento y curado, se utilizaba un proceso de inmersión en una solución líquida con polvo fino de polietileno. Al evaporarse el agua sobre las bandas transportadoras, micropartículas de polvo de polietileno quedaban suspendidas en el aire ambiente de la nave industrial. A simple vista, las áreas de producción y los pisos de la fábrica lucían impecables y pulcros; sin embargo, a lo largo de los años, las corrientes de retorno del sistema de climatización fueron succionando ese polvo combustible fugitivo y depositándolo de manera silenciosa y oculta sobre las placas del falso techo suspendido de la nave. Toneladas de combustible orgánico microscópico se acumularon en la oscuridad sobre las cabezas de los operarios sin que nadie midiera el peligro. Esa tarde, un chispazo eléctrico en un secador desató una pequeña deflagración primaria en una máquina; la onda de presión sacudió la estructura metálica y provocó el colapso masivo de las placas del cielorraso, arrojando todo el polvo acumulado al interior de la nave. Al entrar instantáneamente en suspensión en el aire, se produjo una descomunal explosión secundaria que reventó los muros de hormigón, derribó el techo del complejo y desató un incendio generalizado que tardó días en extinguirse. El informe de investigación de la CSB demostró a la industria que la limpieza superficial no es garantía de seguridad: en plantas que manipulan sólidos finos, los falsos techos, vigas elevadas y ductos ocultos deben ser inspeccionados y aspirados con rigurosos protocolos para evitar explosiones en cadena. A partir de este desastre, la norma NFPA 654 consagró la obligación de instalar paneles de venteo de explosión certificados, sistemas de supresión de llama y programas de aspiración neumática de polvos en áreas elevadas para impedir que el polvo latente destruya una planta industrial.",
        "guionReel": "29 de enero de 2003: La explosión en West Pharmaceutical. Polvo combustible oculto en el falso techo y una demoledora explosión secundaria."
    },
    {
        "id": "2027-030",
        "fecha": "30 ENERO",
        "fechaPublicacion": "2027-01-30",
        "expediente": "#030 (2027)",
        "carpeta": "2000-01-30-vertido-cianuro-presa-relaves-baia-mare-rumania",
        "titular": "EL VENENO AZUL: EL VERTIDO DE CIANURO DE BAIA MARE",
        "palabraResaltada": "VENENO",
        "subtitulo": "Ruptura de dique por deshielo y lluvia, escape de 100.000 m³ de cianuro a la cuenca del Danubio: ecocidio transfronterizo.",
        "etiquetaImagen": "MEDIO AMBIENTE · RIESGO QUÍMICO MINERO",
        "tipoRiesgo": "Gestión de Efluentes Tóxicos y Resiliencia Hidráulica de Embalses",
        "parrafos": [
            "El 30 de enero de 2000, en la mina de oro Aurul en Baia Mare, Rumania, colapsó el dique de una balsa de relaves que almacenaba aguas cianuradas de lixiviación tras intensas lluvias y deshielos repentinos.",
            "Se liberaron más de 100.000 metros cúbicos de solución cargada con más de 100 toneladas de cianuro y metales pesados. La marea tóxica se vertió al río Somes, atravesó Hungría por el río Tisza y desembocó en el Danubio, afectando a cuatro naciones europeas.",
            "El desastre exterminó más de 1.200 toneladas de peces, suspendió el agua potable para millones de habitantes y fue considerado el peor desastre ambiental acuático europeo tras Chernóbil. Condujo a la directiva de la UE sobre residuos mineros y la eliminación del cianuro libre no neutralizado."
        ],
        "puntosClave": [
            "Subdimensionamiento del borde libre (freeboard) en balsas de relaves químicas ante fenómenos climáticos de deshielo y lluvia.",
            "Inexistencia de aliviaderos de emergencia protegidos y sistemas de neutralización activa in situ con peróxido de hidrógeno.",
            "Impacto transfronterizo masivo de contaminantes persistentes que evidenció la necesidad de acuerdos fluviales internacionales.",
            "Aprobación de la Directiva de la UE 2006/21/CE sobre la gestión de residuos de las industrias extractivas y seguros ambientales obligatorios."
        ],
        "pregunta": "¿Están sus piscinas de retención química calculadas con márgenes para soportar lluvias extraordinarias combinadas con deshielos?",
        "fuente": "United Nations Environment Programme (UNEP) & OCHA Assessment Mission Report on the Baia Mare Cyanide Spill (2000)",
        "guionLargo": "El 30 de enero de 2000, el colapso del dique de una balsa de relaves mineros de la empresa Aurul en Baia Mare, Rumania, provocó el vertido catastrófico de más de cien mil metros cúbicos de agua altamente envenenada con cianuro de sodio y metales pesados en las cuencas hidrográficas de Europa del Este, en lo que fue catalogado como el peor desastre ambiental acuático del continente desde el accidente nuclear de Chernóbil. En la explotación aurífera se utilizaba el método de lixiviación química con cianuro para extraer oro y plata de los residuos mineros, almacenándose las aguas residuales altamente tóxicas en un embalse perimetral de tierra. Una combinación de intensas nevadas invernales, lluvias torrenciales y un repentino deshielo primaveral sobrecargó de golpe la capacidad de la balsa. Al carecer de aliviaderos de crecida dimensionados para fenómenos hidrológicos extremos y no contar con un margen de seguridad de borde libre suficiente, el agua contaminada desbordó la coronación del dique y erosionó la presa de tierra en cuestión de minutos, abriendo una brecha masiva de veinticinco metros por donde escapó una marea tóxica con más de cien toneladas de cianuro puro disuelto. El veneno fluyó velozmente hacia el río Lapus, ingresó al río Somes, cruzó las fronteras hacia Hungría por el río Tisza y finalmente desembocó en el Danubio, impactando los ecosistemas de cuatro naciones a lo largo de más de mil kilómetros de cauce. Más de mil doscientas toneladas de peces murieron envenenados en pocas horas, se suspendió el suministro de agua potable para más de dos millones de habitantes y las especies protegidas fueron devastadas. La catástrofe forzó a la Unión Europea a aprobar la Directiva sobre la gestión de residuos de industrias extractivas, exigiendo la neutralización química obligatoria del cianuro antes de su depósito, aliviaderos de tormenta redundantes y garantías financieras para la remediación de cuencas internacionales. La tragedia demostró además que los efectos de un vertido químico de relaves no reconocen fronteras políticas ni territoriales, consolidando la exigencia internacional de planes de contingencia transfronterizos coordinados y de auditorías técnicas independientes sobre la estabilidad física y química de todas las presas de residuos tóxicos antes de cada temporada de lluvias y deshielos.",
        "guionReel": "30 de enero de 2000: El vertido de cianuro de Baia Mare. Ruptura de balsa de relaves mineros y envenenamiento de la cuenca del río Danubio."
    },
    {
        "id": "2027-031",
        "fecha": "31 ENERO",
        "fechaPublicacion": "2027-01-31",
        "expediente": "#031 (2027)",
        "carpeta": "2013-01-31-explosion-gas-sotano-torre-ejecutiva-pemex",
        "titular": "GAS EN EL SUBSUELO: LA EXPLOSIÓN DE LA TORRE PEMEX",
        "palabraResaltada": "SUBSUELO",
        "subtitulo": "Acumulación silenciosa de gas hidrocarburo en sótanos sin ventilación, ignición eléctrica y colapso de losas: 37 fallecidos.",
        "etiquetaImagen": "ATMÓSFERAS EXPLOSIVAS · EDIFICIOS CORPORATIVOS",
        "tipoRiesgo": "Fugas de Gas en Espacios Confinados Urbanos y Detección Temprana",
        "parrafos": [
            "El 31 de enero de 2013, en el sótano del edificio B2 del centro corporativo de Pemex en la Ciudad de México, se produjo una devastadora explosión que provocó el colapso de losas de cuatro pisos. Fallecieron 37 trabajadores y más de 120 resultaron heridos.",
            "Los peritajes de la PGR y expertos internacionales concluyeron que la causa fue una explosión difusa de gas metano e hidrocarburos acumulados en los pilotes del subsuelo durante días. El gas ingresó por fisuras y ductos de servicios no sellados herméticamente.",
            "Una chispa en un tablero o clavija eléctrica durante trabajos de mantenimiento encendió la mezcla confinada. El desastre demostró que el riesgo químico de gases combustibles puede presentarse en torres corporativas e impulsó la detección fija obligatoria en sótanos."
        ],
        "puntosClave": [
            "Migración silenciosa de gases combustibles del subsuelo a través de cimentaciones y ductos de cableado no sellados.",
            "Acumulación de mezclas inflamables en sótanos y cámaras de aire confinadas por falta de ventilación forzada continua.",
            "Presencia de fuentes de ignición eléctricas convencionales no clasificadas en zonas subterráneas propensas a gases.",
            "Instalación obligatoria de sistemas fijos de detección y alarma de gas metano en sótanos y áreas de servicio de edificios públicos."
        ],
        "pregunta": "¿Cuentan los sótanos y galerías de servicios de sus edificios corporativos con detectores continuos de mezclas explosivas de gas?",
        "fuente": "Procuraduría General de la República (PGR México) Peritaje Técnico Oficial & National Fire Protection Association (NFPA)",
        "guionLargo": "La tarde del 31 de enero de 2013, una violenta explosión sacudió la sede administrativa central de Petróleos Mexicanos en la Ciudad de México, haciendo colapsar cuatro plantas del edificio B2 del centro corporativo y cobrando la vida de treinta y siete trabajadores, además de dejar más de ciento veinte personas con heridas graves. El siniestro se originó en los sótanos subterráneos del inmueble, donde un grupo de contratistas realizaba labores de mantenimiento y tendido de canalizaciones eléctricas. Las investigaciones periciales oficiales de la PGR y agencias internacionales determinaron que durante varios días o semanas se produjo una acumulación silenciosa de gas metano e hidrocarburos volátiles en el entrepiso del sótano, provocada por una fuga del subsuelo que penetró a través de fisuras en los cimientos y pasos de ductos de cables no sellados herméticamente. Dado que el sótano carecía de ventilación forzada continua y no se habían instalado detectores fijos de atmósferas explosivas, la mezcla inflamable de gas y aire se fue concentrando en la oscuridad hasta alcanzar su rango explosivo de inflamabilidad sin que los trabajadores ni el personal de seguridad percibieran el peligro latente. Bastó que un operario de mantenimiento conectara una herramienta eléctrica o accionara un interruptor para que una pequeña chispa eléctrica detonara la atmósfera confinada como una bomba subterránea. La sobrepresión generada levantó las pesadas losas de hormigón armado de cuatro pisos desde abajo hacia arriba, fracturando las columnas de sustentación y provocando el colapso estructural inmediato que sepultó las oficinas superiores en segundos. La tragedia de la Torre Pemex dejó una lección imperecedera que trasciende a las refinerías y plataformas: el riesgo químico y de explosión por gases combustibles no es exclusivo de las plantas petroquímicas, sino que puede presentarse en sótanos de edificios corporativos si no se cuenta con sistemas de detección continua, ventilación permanente y sellado hermético de ductos subterráneos para garantizar que ninguna fuga invisible se convierta en una trampa mortal para los trabajadores. Del mismo modo, la tragedia reforzó la obligación ineludible de capacitar a todo el personal administrativo y a los equipos de mantenimiento en la identificación temprana de olores extraños a gas, estableciendo canales de evacuación inmediata sin esperar a confirmar la magnitud de una fuga subterránea para salvar vidas en cualquier tipo de edificio.",
        "guionReel": "31 de enero de 2013: La explosión en la Torre Ejecutiva Pemex. Fuga silenciosa de gas en el sótano, chispa de mantenimiento y 37 muertos."
    }
]

def format_duration(seconds: float) -> str:
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m}:{s:02d}"

def sintetizar_audio_kokoro(kokoro: Kokoro, texto: str, output_path: str):
    samples, sample_rate = kokoro.create(
        texto,
        voice=KOKORO_VOICE,
        speed=KOKORO_SPEED,
        lang=KOKORO_LANG
    )
    wav_temp = output_path.replace(".m4a", ".wav")
    sf.write(wav_temp, samples, sample_rate)
    cmd = [
        "ffmpeg", "-y", "-i", wav_temp,
        "-c:a", "aac", "-b:a", "128k",
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    if os.path.exists(wav_temp):
        os.remove(wav_temp)

def crear_portada_pillow(h: dict, output_path: str):
    width, height = 1080, 1080
    bg_color = (15, 23, 42)
    accent_color = (234, 179, 8)
    text_white = (248, 250, 252)
    text_muted = (148, 163, 184)
    line_color = (51, 65, 85)

    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    for y in range(0, height, 40):
        draw.line([(0, y), (width, y)], fill=(20, 30, 55), width=1)
    for x in range(0, width, 40):
        draw.line([(x, 0), (x, height)], fill=(20, 30, 55), width=1)

    draw.rectangle([(20, 20), (width - 20, height - 20)], outline=accent_color, width=3)
    draw.rectangle([(26, 26), (width - 26, height - 26)], outline=line_color, width=1)

    try:
        font_header = ImageFont.truetype(FONT_SANS_BOLD, 26)
        font_date = ImageFont.truetype(FONT_SANS_BOLD, 54)
        font_exp = ImageFont.truetype(FONT_MONO, 28)
        font_tag = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_title = ImageFont.truetype(FONT_SANS_BOLD, 46)
        font_sub = ImageFont.truetype(FONT_SANS_REG, 25)
        font_risk = ImageFont.truetype(FONT_SANS_BOLD, 22)
        font_footer = ImageFont.truetype(FONT_MONO, 20)
    except Exception:
        font_header = font_date = font_exp = font_tag = font_title = font_sub = font_risk = font_footer = ImageFont.load_default()

    draw.text((60, 50), "ARCHIVO HSE  •  LECCIONES HISTÓRICAS REALES", fill=text_muted, font=font_header)
    draw.line([(60, 90), (width - 60, 90)], fill=line_color, width=2)

    draw.text((60, 115), h["fecha"], fill=accent_color, font=font_date)
    draw.text((60, 185), f"Expediente Oficial {h['expediente']}", fill=text_muted, font=font_exp)

    tag_text = f"  {h['etiquetaImagen']}  "
    bbox = font_tag.getbbox(tag_text)
    tag_w = bbox[2] - bbox[0] + 16
    tag_h = bbox[3] - bbox[1] + 12
    draw.rectangle([(60, 240), (60 + tag_w, 240 + tag_h)], fill=(30, 41, 59), outline=accent_color, width=1)
    draw.text((68, 244), tag_text, fill=accent_color, font=font_tag)

    draw.line([(60, 310), (width - 60, 310)], fill=line_color, width=1)

    words = h["titular"].split()
    lines = []
    cur_line = []
    for w in words:
        cur_line.append(w)
        test_str = " ".join(cur_line)
        tb = font_title.getbbox(test_str)
        if (tb[2] - tb[0]) > (width - 120):
            cur_line.pop()
            lines.append(" ".join(cur_line))
            cur_line = [w]
    if cur_line:
        lines.append(" ".join(cur_line))

    y_text = 345
    for line in lines[:4]:
        draw.text((60, y_text), line, fill=text_white, font=font_title)
        y_text += 60

    y_text += 15
    draw.line([(60, y_text), (300, y_text)], fill=accent_color, width=3)
    y_text += 30

    sub_words = h["subtitulo"].split()
    sub_lines = []
    cur_sub = []
    for sw in sub_words:
        cur_sub.append(sw)
        tb = font_sub.getbbox(" ".join(cur_sub))
        if (tb[2] - tb[0]) > (width - 120):
            cur_sub.pop()
            sub_lines.append(" ".join(cur_sub))
            cur_sub = [sw]
    if cur_sub:
        sub_lines.append(" ".join(cur_sub))

    for sline in sub_lines[:4]:
        draw.text((60, y_text), sline, fill=text_muted, font=font_sub)
        y_text += 36

    box_y = 790
    draw.rectangle([(60, box_y), (width - 60, box_y + 160)], fill=(23, 33, 53), outline=line_color, width=2)
    draw.rectangle([(60, box_y), (70, box_y + 160)], fill=accent_color)
    draw.text((85, box_y + 20), "APRENDIZAJE OPERACIONAL CLAVE", fill=accent_color, font=font_risk)

    pk = h["puntosClave"][0] if h["puntosClave"] else ""
    pk_words = pk.split()
    pk_lines = []
    cur_pk = []
    for pw in pk_words:
        cur_pk.append(pw)
        tb = font_sub.getbbox(" ".join(cur_pk))
        if (tb[2] - tb[0]) > (width - 180):
            cur_pk.pop()
            pk_lines.append(" ".join(cur_pk))
            cur_pk = [pw]
    if cur_pk:
        pk_lines.append(" ".join(cur_pk))

    y_pk = box_y + 55
    for pkl in pk_lines[:3]:
        draw.text((85, y_pk), pkl, fill=text_white, font=font_sub)
        y_pk += 32

    draw.line([(60, height - 70), (width - 60, height - 70)], fill=line_color, width=1)
    draw.text((60, height - 50), "FOCUS HSE  •  DIFUSIÓN PREVENTIVA SIN FINES DE LUCRO", fill=text_muted, font=font_footer)
    draw.text((width - 320, height - 50), "EDICIÓN OFICIAL 2027", fill=accent_color, font=font_footer)

    img.save(output_path, "PNG", optimize=True)

def procesar_caso(c: dict, kokoro: Kokoro) -> dict:
    carpeta_rel = os.path.join("assets", "efemerides", c["carpeta"])
    carpeta_abs = os.path.join(BASE_DIR, carpeta_rel)
    os.makedirs(carpeta_abs, exist_ok=True)

    audio_m4a = os.path.join(carpeta_abs, "historia.m4a")
    print(f"  -> Sintetizando audio Kokoro (2 min)...")
    sintetizar_audio_kokoro(kokoro, c["guionLargo"], audio_m4a)

    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", audio_m4a]
    res = subprocess.run(cmd, capture_output=True, text=True)
    dur_data = json.loads(res.stdout)
    dur_sec = float(dur_data["format"]["duration"])
    dur_str = format_duration(dur_sec)
    print(f"  ✓ Audio generado: {dur_sec:.1f}s ({dur_str})")

    portada_png = os.path.join(carpeta_abs, "portada.png")
    crear_portada_pillow(c, portada_png)

    with open(os.path.join(carpeta_abs, "guion-reel.txt"), "w", encoding="utf-8") as f:
        f.write(c["guionReel"])

    with open(os.path.join(carpeta_abs, "prompt-portada.txt"), "w", encoding="utf-8") as f:
        f.write(f"Fotografía documental técnica e industrial sobre: {c['titular']}. {c['subtitulo']}. Estilo histórico realista.")

    md_content = f"""# Dossier Técnico: Expediente {c['expediente']} ({c['fechaPublicacion']})

# {c['titular']}

**Instalación:** {c['etiquetaImagen']}
**Disciplina:** {c['tipoRiesgo']}
**Concepto Clave:** {c['palabraResaltada']}

## 1. Análisis Causal y Contexto del Accidente
{c['parrafos'][0]}

{c['parrafos'][1]}

{c['parrafos'][2]}

## 2. Lecciones Críticas para la Operación
"""
    for pk in c["puntosClave"]:
        md_content += f"- **{pk}**\n"

    md_content += f"""
## 3. Pregunta de Reflexión Operativa
> *{c['pregunta']}*

---
**Fuente Oficial de Investigación:** {c['fuente']}
"""
    with open(os.path.join(carpeta_abs, "contenido-completo.md"), "w", encoding="utf-8") as f:
        f.write(md_content)

    with open(os.path.join(carpeta_abs, "README.md"), "w", encoding="utf-8") as f:
        f.write(md_content)

    c_processed = dict(c)
    c_processed["duracionAudio"] = dur_str
    c_processed["duracionSegundos"] = dur_sec
    return c_processed

def actualizar_src_dev(historias_procesadas: list):
    print(f"Actualizando historias de Enero 21-31 en {SRC_DEV_INDEX_PATH}...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    start_tag = "const historias_2027 = ["
    start_idx = html.find(start_tag)
    end_idx = html.find("];", start_idx)

    # Reemplazamos los objetos de 2027-021 al 2027-031
    for h in historias_procesadas:
        id_str = f'"id": "{h["id"]}"'
        pos = html.find(id_str, start_idx, end_idx)
        if pos != -1:
            # Encontrar inicio del objeto {
            obj_start = html.rfind("{", start_idx, pos)
            # Encontrar fin del objeto }
            obj_end = html.find("},", pos)
            if obj_end == -1 or obj_end > end_idx:
                obj_end = html.find("}", pos)
            else:
                obj_end += 1 # incluir }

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
                "puntosClave": [
                    {"icono": "shield-alert", "titulo": pk.split(":")[0] if ":" in pk else "Lección Operativa", "texto": pk}
                    for pk in h["puntosClave"]
                ],
                "pregunta": h["pregunta"],
                "fuente": h["fuente"]
            }
            json_obj_str = json.dumps(obj_dict, ensure_ascii=False, indent=8)
            html = html[:obj_start] + json_obj_str + html[obj_end:]
            # Reajustar end_idx
            end_idx = html.find("];", start_idx)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente.")

def main():
    print("=======================================================")
    print("🚀 REGENERADOR MAESTRO 2 MINUTOS: ENERO 21 AL 31")
    print("=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro inicializado correctamente.")

    procesados = []
    for i, c in enumerate(CASOS_ENERO_21_31, 1):
        print(f"\n[{i}/{len(CASOS_ENERO_21_31)}] ▶ Regenerando: {c['id']} ({c['fecha']}) - {c['titular']}")
        words = len(c["guionLargo"].split())
        print(f"  Guion largo: {words} palabras (objetivo ~2 minutos)")
        res = procesar_caso(c, kokoro)
        procesados.append(res)

    actualizar_src_dev(procesados)

    print("\nEjecutando build_protected.js para compilar producción...")
    res = subprocess.run(["node", BUILD_PROTECTED_PATH], capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("Error en build_protected:", res.stderr)
        sys.exit(1)

    print("\n🚀 Desplegando cambios a GitHub Pages...")
    subprocess.run(["git", "add", "index.html", "assets/efemerides/", "tools/"], check=True)
    subprocess.run(["git", "commit", "-m", "fix: Regenerar Enero 21 al 31 al estandar documental de 2 minutos"], check=True)
    subprocess.run(["git", "push", "origin", "main"], check=True)

    print("\n🎉 ¡ENERO COMPLETO AL 100% EN ESTÁNDAR DE 2 MINUTOS!")

if __name__ == "__main__":
    main()
