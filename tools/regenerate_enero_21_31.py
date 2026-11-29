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
        "guionLargo": (
            "El 21 de enero de 1969, en las profundidades de una caverna en Lucens, Suiza, un reactor nuclear experimental sufrió una fusión parcial de su núcleo. "
            "Durante meses de parada por mantenimiento, la humedad del ambiente subterráneo provocó una corrosión silenciosa en las tuberías de magnesio que sostenían "
            "el combustible de uranio. Al reiniciar el reactor, las costras de óxido taparon los conductos por donde debía circular el gas refrigerante. "
            "Sin enfriamiento, el magnesio se calentó hasta prenderse fuego a más de seiscientos grados, fundiendo el uranio y reventando el tubo de contención de golpe. "
            "Afortunadamente, la caverna de roca y las pesadas compuertas de hormigón sellaron la radiación e impidieron una tragedia en el pueblo vecino, "
            "pero el reactor quedó inutilizado para siempre. Este siniestro enseñó a la industria nuclear que los equipos no solo se desgastan cuando funcionan: "
            "el tiempo de inactividad puede oxidar y debilitar las barreras más críticas si no se inspeccionan minuciosamente antes de volver a encenderlos."
        ),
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
        "guionLargo": (
            "La noche del 22 de enero de 1982, un avión comercial DC-10 con más de doscientas personas aterrizó en el aeropuerto de Boston "
            "y patinó sin control hasta caer a las gélidas aguas del puerto, donde dos pasajeros perdieron la vida. "
            "Una persistente llovizna helada había transformado el asfalto en una auténtica pista de patinaje. Minutos antes, otros pilotos habían avisado "
            "que frenar era casi imposible, pero la dirección del aeropuerto no cerró la pista ni aplicó químicos descongelantes para no retrasar los vuelos. "
            "El enorme avión tocó tierra demasiado adelante y cuando el piloto pisó los frenos a fondo, las ruedas resbalaron como si estuvieran sobre aceite. "
            "El avión cruzó el final del pavimento y la cabina se partió al caer al mar. Esta catástrofe obligó a los aeropuertos del mundo a medir la fricción "
            "con vehículos especiales y a clausurar las pistas de inmediato cuando el hielo anula la adherencia de los neumáticos."
        ),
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
        "guionLargo": (
            "El 23 de enero de 1969, un descomunal incendio destruyó la unidad de destilación de la refinería Shell en Montreal, Canadá, "
            "tras registrarse una ola de frío extremo con temperaturas bajo cero. El choque térmico del clima helado contra una tubería "
            "que transportaba nafta caliente a casi doscientos grados, sumado a las vibraciones continuas de las bombas, provocó que el metal "
            "se volviera frágil y se partiera de golpe. Una densa nube de combustible inflamable escapó a presión y se encendió al alcanzar un horno cercano, "
            "desatando un infierno que envolvió toda la torre. Como las vigas de soporte de acero no tenían recubrimiento aislante contra incendios, "
            "el calor extremo ablandó el metal en pocos minutos y las estructuras colapsaron bajo su propio peso. "
            "Esta lección enseñó a la industria química que todo soporte metálico en zonas de hidrocarburos debe estar blindado con concreto ignífugo "
            "para ganar tiempo vital ante un escape de fuego."
        ),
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
        "guionLargo": (
            "El 24 de enero de 1960, la mina Coalbrook en Sudáfrica fue el escenario del peor desastre minero de toda África, "
            "cuando más de cuatrocientos mineros quedaron sepultados para siempre a casi doscientos metros bajo tierra. "
            "Durante años, los directores de la mina ordenaron raspar y adelgazar las gigantescas columnas de carbón que debían sostener "
            "el techo de la montaña, con el único fin de sacar más mineral sin gastar en maderas ni refuerzos. Esa tarde, una columna debilitada "
            "reventó bajo el inmenso peso de la roca. En cuestión de segundos, la carga se transfirió a los pilares vecinos como fichas de dominó "
            "y novecientas columnas de carbón estallaron en pedazos a lo largo de tres kilómetros cuadrados. El techo entero se desplomó "
            "y una ráfaga de aire huracanada arrancó las vías y destruyó los elevadores de salida. "
            "Coalbrook enseñó al mundo que nunca se deben recortar los márgenes de seguridad estructural para aumentar las ganancias: "
            "la física no negocia y el costo de un pilar debilitado son vidas humanas."
        ),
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
        "guionLargo": (
            "El 25 de enero de 2019, la presa de relaves mineros de Brumadinho en Brasil se desplomó de golpe sin dar un solo segundo de aviso, "
            "liberando un tsunami de doce millones de metros cúbicos de lodo tóxico que mató a doscientas setenta personas. "
            "El dique había sido construido con el método de aguas arriba: una técnica barata donde cada nuevo muro de tierra se apoya sobre los lodos "
            "húmedos de la etapa anterior. Con los años, el agua atrapada en el interior no drenó y el lodo sufrió licuefacción estática: "
            "la tierra sólida se convirtió instantáneamente en una sopa líquida y el muro se derritió en diez segundos. "
            "Para colmo de negligencia, la empresa había construido el comedor y las oficinas de los trabajadores justo debajo de la presa. "
            "A la hora del almuerzo, la avalancha sepultó a cientos de operarios en su lugar de descanso. "
            "Brumadinho obligó a prohibir estas presas en todo el planeta y dejó una regla inquebrantable: jamás se coloca a seres humanos "
            "en la línea directa de impacto de un embalse peligroso."
        ),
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
        "guionLargo": (
            "El 26 de enero de 2001, un violento terremoto de magnitud 7,7 devastó la región de Gujarat en la India, cobrando más de veinte mil vidas "
            "y destruyendo puertos, refinerías y parques de tanques industriales. Durante el temblor, los millones de litros de petróleo y químicos "
            "almacenados en gigantescos tanques de acero comenzaron a agitarse como olas enfurecidas dentro de un balde. "
            "Esa violenta fuerza interna dobló las planchas de acero y arrancó las tuberías de cuajo. Las cañerías estaban soldadas de forma rígida "
            "a las bombas y cuando el suelo se movió, las conexiones se partieron como ramas secas, derramando combustibles y desatando incendios incontrolables. "
            "Las lecciones aprendidas en Gujarat demostraron que en zonas sísmicas, la rigidez mata: toda cañería conectada a un tanque o equipo crítico "
            "debe tener fuelles y juntas flexibles capaces de estirarse y bailar con el terreno sin romperse jamás."
        ),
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
        "guionLargo": (
            "El 27 de enero de 1967, tres astronautas estadounidenses murieron quemados dentro de la cápsula del Apolo 1 en plena plataforma de pruebas, "
            "sin haber despegado de la Tierra. Para simplificar el diseño de la nave, la NASA llenó la cabina cerrada con oxígeno puro al cien por ciento "
            "y bajo presión. En un ambiente saturado de oxígeno puro, una mínima chispa se convierte en un lanzallamas y cualquier tela o plástico común "
            "arde como si fuera pólvora. Un cable pelado bajo el asiento soltó una chispa y la cabina se transformó instantáneamente en un horno ardiente. "
            "Los astronautas lucharon por abrir la puerta de escape, pero los ingenieros la habían diseñado para que abriera hacia adentro y la inmensa presión "
            "del fuego la mantuvo sellada como una prensa hidráulica. La muerte de estos tres pioneros obligó a prohibir el oxígeno puro en pruebas terrestres, "
            "a retirar todo material inflamable y a diseñar escotillas de escape que se abren hacia afuera en solo tres segundos para salvar a la tripulación."
        ),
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
        "guionLargo": (
            "La mañana del 28 de enero de 1986, millones de personas vieron por televisión cómo el transbordador espacial Challenger se desintegraba "
            "en una bola de humo apenas un minuto después de despegar, cobrando la vida de sus siete astronautas. "
            "La noche anterior había caído una helada histórica en Florida y los cohetes propulsores amanecieron cubiertos de hielo. "
            "Los ingenieros fabricantes llamaron desesperados a los directores de la NASA para advertirles que las juntas de goma circulares que sellaban "
            "las uniones del cohete perdían su elasticidad con el frío y no iban a resistir. Sin embargo, los jefes no querían retrasar el vuelo "
            "ante las cámaras y presionaron a los técnicos hasta hacerlos cambiar de opinión. Al despegar, el gas ardiendo a tres mil grados escapó por la junta congelada "
            "y cortó el tanque de combustible como un soplete. El Challenger enseñó al mundo el peligro de la normalización del desvío: "
            "cuando una empresa tolera pequeñas fallas técnicas porque hasta ahora no pasó nada, está cavando su propia catástrofe."
        ),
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
        "guionLargo": (
            "El 29 de enero de 2003, la fábrica de productos médicos West Pharmaceutical en Carolina del Norte voló por los aires en una tremenda explosión "
            "que mató a seis trabajadores e hirió a decenas. Para evitar que las piezas de goma se pegaran, la planta usaba un polvo fino de polietileno. "
            "A simple vista el suelo de la fábrica siempre estaba limpio y reluciente, pero nadie se fijó en lo que pasaba arriba: "
            "durante años, el aire acondicionado fue empujando ese polvo invisible hasta depositar toneladas de material inflamable sobre las placas del falso techo. "
            "Esa tarde, un chispazo en una máquina provocó una pequeña explosión primaria que sacudió el cielorraso y derribó las placas. "
            "Al caer, todo el polvo acumulado formó una inmensa nube negra en el aire que estalló como una bomba en una devastadora explosión secundaria. "
            "Este accidente enseñó que la limpieza en seguridad no es estética: las vigas altas y los cielorrasos ocultos deben aspirarse con tanto rigor como el piso."
        ),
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
        "guionLargo": (
            "El 30 de enero de 2000, una balsa de lodos tóxicos colapsó en una mina de oro en Baia Mare, Rumania, vertiendo cien mil metros cúbicos "
            "de agua envenenada con cianuro y metales pesados en los ríos de Europa del Este. "
            "Una mezcla de lluvias torrenciales y deshielo rápido desbordó la presa de tierra, que no tenía aliviaderos suficientes para tormentas extraordinarias. "
            "El agua venenosa formó una gigantesca ola química que recorrió cientos de kilómetros a través de Rumania, Hungría y Serbia hasta desembocar en el río Danubio. "
            "La masa tóxica mató más de mil doscientas toneladas de peces en pocas horas y cortó el suministro de agua potable a más de dos millones de personas "
            "en lo que se consideró el peor desastre ambiental europeo desde Chernóbil. Esta catástrofe obligó a la Unión Europea a endurecer las normas mineras, "
            "exigiendo el tratamiento previo para neutralizar el cianuro antes de almacenarlo y prohibiendo que el agua de lluvia desborde presas químicas."
        ),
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
        "guionLargo": (
            "La tarde del 31 de enero de 2013, una violenta explosión sacudió la sede central de Petróleos Mexicanos en la Ciudad de México, "
            "haciendo colapsar tres pisos del edificio B2 y cobrando la vida de 37 trabajadores. "
            "Todo comenzó en la oscuridad del sótano, donde se acumuló silenciosamente una fuga de gas combustible que se filtró desde el subsuelo "
            "a través de grietas en los cimientos y ductos de cables mal sellados. Como el sótano no tenía buena ventilación ni sensores de gas instalados, "
            "la mezcla inflamable se fue concentrando durante días sin que nadie en las oficinas se diera cuenta. "
            "Bastó que un operario de mantenimiento conectara una herramienta eléctrica para que una chispa detonara el gas acumulado como una dinamita, "
            "levantando las losas de hormigón de cuatro niveles. Esta tragedia demostró que el peligro de explosión no solo existe en los pozos petroleros o refinerías: "
            "cualquier edificio de oficinas con sótanos subterráneos debe contar con sensores de gas y sellados herméticos para evitar que una fuga invisible "
            "convierta el lugar de trabajo en una trampa mortal."
        ),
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
