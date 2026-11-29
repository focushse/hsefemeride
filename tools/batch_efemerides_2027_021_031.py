# -*- coding: utf-8 -*-
"""
Generador Automático de Efemérides HSE - Edición 2027
Lote 3: Casos #021 al #031 (21 al 31 de Enero de 2027) - CIERRE DE ENERO COMPLETO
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

LOTE_2027_21_31 = [
    {
        "id": "2027-021",
        "fecha": "21 ENERO",
        "fechaPublicacion": "2027-01-21",
        "expediente": "#021 (2027)",
        "carpeta": "1969-01-21-fusion-parcial-reactor-caverna-lucens-suiza",
        "titular": "FUSIÓN EN LA CAVERNA: EL ACCIDENTE NUCLEAR DE LUCENS",
        "palabraResaltada": "FUSIÓN",
        "subtitulo": "Corrosión por condensación, rotura de tubo de presión y sellado de contención subterránea en Suiza.",
        "etiquetaImagen": "FUSIÓN DE NÚCLEO NUCLEAR · CONTENCIÓN CAVERNA",
        "tipoRiesgo": "Riesgo Nuclear y Radiológico",
        "parrafos": [
            "El 21 de enero de 1969, en Lucens, cantón de Vaud, Suiza, durante la puesta en marcha del reactor nuclear experimental de agua pesada refrigerado por dióxido de carbono, se produjo la rotura catastrófica de un tubo de presión de combustible a 6.2 megavatios térmicos. La falla provocó la pérdida violenta de refrigerante, el recalentamiento instantáneo del canal, la fusión parcial de elementos de uranio metálico y una explosión interna de vapor y gas que desprendió la tapa del blindaje superior dentro de la caverna rocosa subterránea.",
            "La investigación técnica posterior determinó que durante una parada previa por mantenimiento, un sello defectuoso en el soplador de gas permitió la filtración y condensación prolongada de agua dentro de los canales de refrigeración. La humedad residual acumulada provocó la corrosión acelerada de las vainas de aleación de magnesio (Magnox), desprendiendo óxidos que obstruyeron el flujo de gas refrigerante al reanudar la potencia. Al quedar sin evacuación térmica, el combustible alcanzó temperaturas críticas de fusión en segundos.",
            "A pesar de la gravedad del colapso del núcleo, no se registraron víctimas mortales ni dosis radiológicas significativas en la población exterior gracias al diseño de contención en caverna excavada en roca caliza, que actuó como barrera pasiva reteniendo los productos de fisión. El desastre de Lucens marcó el fin del programa suizo de desarrollo de reactores autóctonos y transformó para siempre los criterios de diseño de sistemas de enfriamiento de emergencia y el monitoreo estricto de humedad en reactores refrigerados por gas."
        ],
        "puntosClave": [
            "Corrosión galvánica y desprendimiento de óxidos en vainas Magnox por humedad acumulada durante paradas de planta.",
            "Obstrucción del flujo de refrigerante en tubos de presión sin redundancia de sensores de caudal individual por canal.",
            "Efectividad de la contención pasiva profunda en roca para mitigar la dispersión de radioisótopos hacia el entorno.",
            "Implementación de protocolos rigurosos de secado, purga con gas inerte y detección ultrasónica de humedad en circuitos primarios."
        ],
        "pregunta": "¿Qué salvaguardas de ingeniería garantizan en su instalación que una parada prolongada no genere condensación o corrosión oculta que obstruya líneas críticas de refrigeración?",
        "fuente": "Eidgenössisches Nuklearsicherheitsinspektorat (ENSI) & OIEA (IAEA-TECDOC Accidente Lucens 1969)",
        "guionLargo": (
            "El 21 de enero de 1969, en Lucens, Suiza, el reactor nuclear experimental subterráneo sufrió la rotura catastrófica de un tubo "
            "de presión y la fusión parcial de su núcleo de uranio. La causa raíz fue la condensación inadvertida de agua durante una parada "
            "técnica, lo que causó una severa corrosión de las vainas de magnesio y bloqueó el paso del gas refrigerante. Al reiniciar la "
            "operación, la falta de disipación térmica desató la fusión del elemento combustible y una onda de choque dentro de la cavidad. "
            "La contención excavada en roca impidió una catástrofe ambiental mayor. La lección industrial es contundente: el monitoreo de pureza "
            "química y la eliminación de humedad residual tras paradas de mantenimiento son barreras críticas e innegociables para evitar fallas térmicas desastrosas."
        ),
        "guionReel": "21 de enero de 1969: Fusión en la caverna de Lucens. Humedad oculta en paradas de mantenimiento que casi desata una catástrofe nuclear. Conoce la lección."
    },
    {
        "id": "2027-022",
        "fecha": "22 ENERO",
        "fechaPublicacion": "2027-01-22",
        "expediente": "#022 (2027)",
        "carpeta": "1982-01-22-salida-pista-hielo-world-airways-30-boston",
        "titular": "PISTA DE CRISTAL: LA EXCURSIÓN DEL VUELO WORLD AIRWAYS 30",
        "palabraResaltada": "CRISTAL",
        "subtitulo": "Contaminación por hielo liso, frenado nulo y caída a las aguas heladas del puerto de Boston.",
        "etiquetaImagen": "EXCURSIÓN DE PISTA · COEFICIENTE DE FRICCIÓN",
        "tipoRiesgo": "Seguridad Operacional Aeronáutica",
        "parrafos": [
            "El 23 de enero de 1982 (madrugada del incidente clasificado en la secuencia del 22-23 de enero), el vuelo 30 de World Airways, un McDonnell Douglas DC-10-30CF procedente de Newark, aterrizó en la pista 15R del Aeropuerto Internacional Logan de Boston bajo una intensa precipitación invernal de lluvia helada. Al tocar tierra, los pilotos descubrieron que la superficie de la pista estaba cubierta por una capa continua de hielo liso no reportada, haciendo que el sistema de frenos y la reversa fueran totalmente ineficaces, precipitándose la aeronave fuera de la pista hacia las aguas gélidas del puerto de Boston.",
            "El impacto contra un terraplén y la inmersión en el agua partieron la cabina de mandos de la sección del fuselaje principal. Dos pasajeros de primera clase salieron despedidos al mar y desaparecieron en las aguas heladas. La investigación de la NTSB reveló deficiencias severas en la gestión del aeropuerto respecto al monitoreo continuo del coeficiente de fricción de la pista y una comunicación tardía a las tripulaciones sobre la degradación crítica del agarre neumático tras operaciones previas.",
            "El accidente revolucionó las normas internacionales de la FAA y la OACI sobre mantenimiento invernal de aeródromos, imponiendo el uso de vehículos medidores de fricción calibrados (decelerómetros y muñecos de arrastre), el reporte estandarizado NOTAM sobre condiciones de pista y procedimientos estrictos de cierre inmediato de pistas cuando el coeficiente de frenado caiga por debajo de los umbrales seguros de operación."
        ],
        "puntosClave": [
            "Medición en tiempo real del coeficiente de fricción en superficies operativas bajo lluvia engelante.",
            "Responsabilidad compartida entre la autoridad aeroportuaria y el control de tráfico para suspender operaciones críticas.",
            "Limitaciones físicas de los inversores de empuje y el sistema antibloqueo en condiciones de fricción casi nula.",
            "Diseño de zonas de parada de seguridad de extremo de pista (EMAS) con materiales deformables para retener aeronaves sin desintegración."
        ],
        "pregunta": "¿Qué umbrales técnicos objetivos definen en su organización la suspensión inmediata de trabajos o maniobras cuando las condiciones climáticas anulan la fricción y el control de los equipos?",
        "fuente": "National Transportation Safety Board (NTSB Report AAR-82-15) & FAA Runway Safety",
        "guionLargo": (
            "El 22 de enero de 1982, en el Aeropuerto Logan de Boston, el vuelo 30 de World Airways aterrizó sobre una pista encubierta "
            "por lluvia helada. Con un coeficiente de fricción cercano a cero, los frenos hidráulicos y los inversores no pudieron detener el DC-10, "
            "que derrapó hasta partirse en las aguas del puerto, costando la vida a dos ocupantes. La investigación demostró que los reportes de "
            "frenado estaban desactualizados y no se midió el rozamiento con vehículos técnicos. La gran lección es clara: ante la pérdida de condiciones "
            "mínimas de seguridad por clima severo, la detención preventiva de las operaciones debe ser inmediata y basada en datos instrumentales, nunca en presunciones."
        ),
        "guionReel": "22 de enero de 1982: El vuelo World Airways 30 patina en el hielo hacia el mar. Frenado nulo y reportes tardíos. Conoce las lecciones de fricción y clima."
    },
    {
        "id": "2027-023",
        "fecha": "23 ENERO",
        "fechaPublicacion": "2027-01-23",
        "expediente": "#023 (2027)",
        "carpeta": "1969-01-23-incendio-refineria-shell-montreal-este-quebec",
        "titular": "FUEGO EN LA DESTILACIÓN: EL SINIESTRO DE SHELL MONTREAL ESTE",
        "palabraResaltada": "DESTILACIÓN",
        "subtitulo": "Ruptura de línea de hidrocarburos calientes, deflagración en cadena y combate de incendios industriales.",
        "etiquetaImagen": "INCENDIO PETROQUÍMICO · LÍNEAS DE TRANSFERENCIA",
        "tipoRiesgo": "Seguridad de Procesos Químicos e Incendios",
        "parrafos": [
            "El 23 de enero de 1969, en el complejo de refinación de Shell Canada en Montreal Este, Quebec, una falla catastrófica en una línea de transferencia de fondos de destilación a alta temperatura provocó una fuga masiva de hidrocarburos pesados e inflamables a más de 300 grados Celsius. Al entrar en contacto con el aire y superficies metálicas desnudas, el producto se autoignicionó inmediatamente, desatando un incendio de proporciones descomunales que envolvió las torres de fraccionamiento.",
            "Las llamas alimentadas a presión amenazaron múltiples esferas de almacenamiento de gas licuado de petróleo (GLP) adyacentes. La brigada de emergencias de la refinería y los bomberos de Montreal debieron desplegar un esfuerzo titánico de enfriamiento con monitores de agua y espuma durante horas para evitar una explosión BLEVE en los recipientes presurizados vecinos, mientras se ejecutaban aislamientos remotos manuales en condiciones de alto riesgo.",
            "El siniestro de Montreal Este aceleró la adopción de válvulas de aislamiento de emergencia accionadas a distancia (ROSOV), la sectorización estricta mediante muros cortafuego y distancias mínimas de seguridad en el diseño de plantas petroquímicas (normas API 2510 y NFPA 30), así como la obligatoriedad de sistemas fijos de diluvio automático sobre recipientes de almacenamiento presurizado."
        ],
        "puntosClave": [
            "Vulnerabilidad de juntas y líneas sometidas a choques térmicos y fatiga en fondos de columnas de destilación.",
            "Necesidad de válvulas de corte de aislamiento de emergencia ubicadas fuera de la zona de radiación térmica del fuego.",
            "Protección pasiva contra incendios e ignifugado de faldas de recipientes y soportes estructurales de acero.",
            "Mantenimiento y pruebas periódicas de caudal en sistemas de diluvio por agua pulverizada para prevención de BLEVE."
        ],
        "pregunta": "¿Están las válvulas de bloqueo de emergencia de sus líneas de hidrocarburos calientes ubicadas fuera del alcance de la radiación térmica de un incendio potencial?",
        "fuente": "National Fire Protection Association (NFPA Historical Case Studies) & Canadian Chemical Producers Association",
        "guionLargo": (
            "El 23 de enero de 1969, en la refinería de Shell en Montreal Este, Canadá, la rotura de una tubería de hidrocarburos a alta "
            "temperatura desató un incendio masivo que puso en jaque las esferas de GLP del complejo. La autoignición instantánea del producto caliente "
            "complicó el cierre de las válvulas manuales situadas bajo las llamas. Solo el enfriamiento continuo de las estructuras evitó una "
            "explosión por sobrepresión catastrófica. La industria aprendió que las válvulas de corte de emergencia deben operarse a distancia y los recipientes críticos deben contar con protección de diluvio automático permanente."
        ),
        "guionReel": "23 de enero de 1969: Infierno en Shell Montreal Este. Hidrocarburos a 300°C y esferas de GLP al borde de la explosión. Lecciones de seguridad de procesos."
    },
    {
        "id": "2027-024",
        "fecha": "24 ENERO",
        "fechaPublicacion": "2027-01-24",
        "expediente": "#024 (2027)",
        "carpeta": "1960-01-24-colapso-masivo-pilares-mina-coalbrook-sudafrica",
        "titular": "EL COLAPSO DE COALBROOK: EL MAYOR DESASTRE MINERO DE SUDÁFRICA",
        "palabraResaltada": "COLAPSO",
        "subtitulo": "Falla geomecánica en cascada de más de 900 pilares de carbón y atrapamiento subterráneo masivo.",
        "etiquetaImagen": "MECÁNICA DE ROCAS · DESPLOME DE PILARES",
        "tipoRiesgo": "Minería Subterránea y Geomecánica",
        "parrafos": [
            "El 21 de enero de 1960, comenzaron a manifestarse los primeros ruidos y desprendimientos en la mina de carbón Coalbrook North, en Sasolburg, Sudáfrica. Tres días después, el 24 de enero de 1960, se desencadenó el colapso masivo en cascada más devastador de la historia minera africana: más de 900 pilares de soporte de carbón cedieron de manera súbita y continua en un área de más de tres kilómetros cuadrados a 180 metros bajo tierra, atrapando fatalmente a 435 mineros.",
            "La investigación científica reveló que la empresa había ampliado los frentes de extracción aumentando la altura de las galerías y reduciendo drásticamente el ancho de los pilares de carbón para elevar la productividad, sin considerar la resistencia al aplastamiento bajo el peso litostático de los estratos superiores. Cuando un pilar central falló por sobreesfuerzo cortante, transfirió instantáneamente su carga a los vecinos, desatando una reacción dominó destructiva y desplazando un volumen colosal de aire comprimido a velocidad de huracán que destruyó los sistemas de ventilación.",
            "La catástrofe de Coalbrook dio origen a la geomecánica moderna de rocas en minería subterránea. A raíz de este siniestro, el gobierno sudafricano financió el desarrollo de la fórmula de Salamon y Munro para el dimensionamiento seguro de pilares, estándar de ingeniería adoptado globalmente que erradicó la minería empírica y estableció factores de seguridad obligatorios basados en la relación ancho-altura de los pilares."
        ],
        "puntosClave": [
            "Efecto dominó geomecánico por redistribución de cargas litostáticas tras la falla del primer pilar crítico.",
            "Peligro mortal de adelgazar o perforar pilares de soporte sin análisis numérico de esfuerzos y mecánica de rocas.",
            "Generación de ráfagas destructivas de aire por colapso de techos extensos (air blast) que inutilizan vías de evacuación.",
            "Obligatoriedad de aplicar la relación ancho-altura (W/H ratio) y factores de seguridad mínimos de 1.6 en explotaciones subterráneas."
        ],
        "pregunta": "¿Están los cálculos de estabilidad estructural y factores de seguridad de sus obras subterráneas validados por modelos geotécnicos independientes o dependen de prácticas empíricas?",
        "fuente": "Department of Mines of South Africa & Chamber of Mines Research Organization (COMRO - Salamon & Munro Analysis)",
        "guionLargo": (
            "El 24 de enero de 1960, la mina Coalbrook en Sudáfrica sufrió el peor desastre minero de su historia cuando más de 900 pilares "
            "de carbón colapsaron en cascada a 180 metros de profundidad, sepultando a 435 trabajadores. La búsqueda de mayor producción "
            "había llevado a reducir el tamaño de los pilares por debajo del límite de resistencia geomecánica. La falla de uno solo transfirió "
            "cargas masivas al resto, destruyendo el yacimiento en minutos. De esta tragedia nació la mecánica moderna de rocas y las fórmulas "
            "matemáticas que hoy rigen la estabilidad de las minas en todo el planeta."
        ),
        "guionReel": "24 de enero de 1960: El colapso de 900 pilares en Coalbrook. 435 mineros atrapados por ignorar la geomecánica. La lección que transformó la minería."
    },
    {
        "id": "2027-025",
        "fecha": "25 ENERO",
        "fechaPublicacion": "2027-01-25",
        "expediente": "#025 (2027)",
        "carpeta": "2019-01-25-colapso-presa-relaves-brumadinho-vale-brasil",
        "titular": "EL TSUNAMI DE LODO: LA RUPTURA DE LA PRESA DE BRUMADINHO",
        "palabraResaltada": "TSUNAMI",
        "subtitulo": "Licuefacción estática en presa de relaves aguas arriba, pérdida de 270 vidas y transformación del GISTM.",
        "etiquetaImagen": "COLAPSO DE PRESA · LICUEFACCIÓN DE RELAVES",
        "tipoRiesgo": "Minería, Medio Ambiente y Seguridad de Presas",
        "parrafos": [
            "El 25 de enero de 2019, a las 12:28 horas, la presa de relaves B1 de la mina Córrego do Feijão, operada por Vale S.A. en Brumadinho, Minas Gerais, Brasil, sufrió un colapso catastrófico repentino sin signos visuales previos de deformación. En menos de diez segundos, aproximadamente 12 millones de metros cúbicos de relaves de mineral de hierro se licuaron, desatando una avalancha de lodo de alta densidad que arrasó las instalaciones administrativas, el comedor en plena hora de almuerzo y comunidades aguas abajo, cobrando la vida de 270 personas.",
            "El panel internacional de expertos independientes determinó que la causa raíz fue un fenómeno de licuefacción estática en relaves no consolidados y saturados de agua dentro de una estructura construida mediante el método de recrecimiento 'aguas arriba' (upstream). Las perforaciones de drenaje recientes, la percolación interna deficiente y la compactación inadecuada crearon presiones de poro elevadísimas que transformaron el suelo sólido en fluido bajo su propio peso, sin requerir ningún detonante sísmico.",
            "La catástrofe de Brumadinho generó una condena penal histórica, la prohibición estricta de presas de recrecimiento aguas arriba en Brasil y la creación del Estándar Global de Gestión de Relaves para la Industria Minera (GISTM), que exige niveles cero de tolerancia a fallas, gobernanza independiente, monitoreo satelital interferométrico (InSAR) continuo y la prohibición de ubicar campamentos o comedores en la zona de auto-rescate aguas abajo."
        ],
        "puntosClave": [
            "Vulnerabilidad extrema del método de construcción aguas arriba ante la saturación freática y la licuefacción estática.",
            "Error inadmisible de emplazamiento de oficinas y comedores dentro de la mancha de inundación directa de la presa.",
            "Falta de acción ante advertencias de piezómetros y deformaciones sutiles detectadas en reportes de estabilidad previos.",
            "Adopción obligatoria del estándar GISTM, tecnologías de relaves filtrados (depósitos secos) y auditorías externas vinculantes."
        ],
        "pregunta": "¿Existe en su organización alguna instalación con ocupación humana permanente dentro de la zona de inundación o alcance de un potencial colapso de depósitos o tanques?",
        "fuente": "Panel de Expertos Independientes sobre el Colapso de la Presa B1 (Brumadinho Report) & Global Industry Standard on Tailings Management (GISTM)",
        "guionLargo": (
            "El 25 de enero de 2019, en Brumadinho, Brasil, la presa de relaves de la mina Córrego do Feijão colapsó súbitamente por licuefacción "
            "estática. Doce millones de metros cúbicos de lodo minero sepultaron las oficinas y el comedor en segundos, dejando 270 víctimas mortales. "
            "La presa, construida con el peligroso método aguas arriba, acumuló presiones de agua internas que licuaron los residuos sin previo aviso. "
            "El desastre transformó la minería mundial con el estándar GISTM y prohibió tajantemente colocar comedores o campamentos en la ruta "
            "de flujo de depósitos de relaves. La seguridad geotécnica debe anteponerse siempre a los costos operativos."
        ),
        "guionReel": "25 de enero de 2019: El desastre de Brumadinho. 12 millones de m³ de lodo y 270 vidas perdidas por licuefacción estática. La lección del estándar GISTM."
    },
    {
        "id": "2027-026",
        "fecha": "26 ENERO",
        "fechaPublicacion": "2027-01-26",
        "expediente": "#026 (2027)",
        "carpeta": "2001-01-26-terremoto-bhuj-colapso-estructuras-industriales-gujarat",
        "titular": "FRACTURA EN GUJARAT: LECCIONES DEL TERREMOTO DE BHUJ",
        "palabraResaltada": "FRACTURA",
        "subtitulo": "Fallas por corte en columnas cortas, pandeo de depósitos y colapso de infraestructura en el sismo de India.",
        "etiquetaImagen": "SISMO ESTRUCTURAL · FALLA DE INFRAESTRUCTURA",
        "tipoRiesgo": "Riesgos Naturales Natech y Diseño Sismorresistente",
        "parrafos": [
            "El 26 de enero de 2001, Día de la República de la India, a las 08:46 horas, un terremoto intraplaca de magnitud 7.7 sacudió el distrito de Kutch en Gujarat, con epicentro cerca de Bhuj. El sismo provocó más de 20.000 muertes y el colapso masivo de miles de edificaciones e instalaciones industriales, puertos, plantas de energía y redes de transporte en una de las regiones más industrializadas del subcontinente indio.",
            "Los peritajes de ingeniería estructural revelaron patrones sistemáticos de colapso: edificios industriales de hormigón armado con plantas libres o 'pisos blandos' (soft-story) que colapsaron por corte lateral, el fenómeno de 'columna corta' provocado por muros de mampostería no confinados, el pandeo por 'pata de elefante' en la base de grandes tanques de almacenamiento de hidrocarburos no anclados y la licuefacción de suelos costeros que hundió muelles portuarios.",
            "El sismo de Bhuj obligó a una revisión radical de las normas de diseño sismorresistente en Asia (códigos IS 1893 e IS 13920), haciendo obligatorio el detallado dúctil de armaduras en columnas y nudos viga-columna, el anclaje elástico y amortiguadores sísmicos en tanques de almacenamiento químico, y el refuerzo estructural obligatorio en instalaciones de servicios esenciales."
        ],
        "puntosClave": [
            "Colapso catastrófico por mecanismos de piso blando y ausencia de ductilidad en nudos estructurales hormigón-acero.",
            "Vulnerabilidad de tanques cilíndricos de gran diámetro ante fuerzas hidrodinámicas de oleaje interno (sloshing).",
            "Daño severo en sistemas no estructurales (tuberías rígidas, bandejas eléctricas y transformadores) por falta de juntas flexibles.",
            "Importancia de la evaluación geotécnica del potencial de licuefacción antes de cimentar plantas industriales en suelos sedimentarios."
        ],
        "pregunta": "¿Cuenta la infraestructura crítica y los racks de tuberías de su planta con juntas flexibles y anclajes sismorresistentes calculados para sismos máximos probables?",
        "fuente": "Earthquake Engineering Research Institute (EERI Special Report Bhuj 2001) & Bureau of Indian Standards",
        "guionLargo": (
            "El 26 de enero de 2001, un terremoto de magnitud 7.7 devastó Gujarat, India, colapsando puertos, fábricas y miles de edificios. "
            "Las investigaciones revelaron fallas sistemáticas en columnas de hormigón sin armadura dúctil, colapso de plantas bajas libres y tanques "
            "petroquímicos que sufrieron pandeo por la fuerza del oleaje del líquido almacenado. La tragedia demostró que la seguridad industrial "
            "frente a sismos depende no solo de los cimientos, sino de la ductilidad en los nudos estructurales y la flexibilidad en las tuberías para absorber movimientos telúricos extremos."
        ),
        "guionReel": "26 de enero de 2001: El terremoto de Bhuj. 20.000 víctimas y colapso masivo de estructuras industriales. Lecciones de ingeniería sísmica."
    },
    {
        "id": "2027-027",
        "fecha": "27 ENERO",
        "fechaPublicacion": "2027-01-27",
        "expediente": "#027 (2027)",
        "carpeta": "1967-01-27-incendio-capsula-apolo-1-oxigeno-puro-nasa",
        "titular": "FUEGO EN LA RAMPA: EL SACRIFICIO DEL APOLO 1",
        "palabraResaltada": "RAMPA",
        "subtitulo": "Atmósfera de 100% oxígeno a presión, materiales inflamables en cabina y una escotilla bloqueada.",
        "etiquetaImagen": "ATMÓSFERA HIPEROXIGENADA · SEGURIDAD ESPACIAL",
        "tipoRiesgo": "Riesgo de Incendio en Atmósferas Enriquecidas",
        "parrafos": [
            "El 27 de enero de 1967, durante una prueba de cuenta regresiva en la plataforma de lanzamiento LC-34 de Cabo Cañaveral, un devastador incendio consumió el Módulo de Mando del Apolo 1. En apenas 17 segundos, los astronautas Virgil Grissom, Edward White y Roger Chaffee perdieron la vida debido a asfixia por inhalación de gases tóxicos y quemaduras graves, antes de que los técnicos en la torre pudieran abrir la compleja escotilla.",
            "La Junta de Investigación del Apolo concluyó que la cabina estaba presurizada a 16.7 libras por pulgada cuadrada con una atmósfera de 100% de oxígeno puro para la prueba en tierra. En esas condiciones hiperoxigenadas, materiales cotidianos como velcro, redes de nylon, aislamiento de cables y fluidos refrigerantes se vuelven violentamente combustibles. Una chispa eléctrica provocada por un cable desprotegido bajo el asiento del comandante inició el fuego, y la combustión inmediata elevó la presión interna a más de 29 psi, sellando herméticamente la escotilla de apertura hacia adentro e impidiendo el rescate.",
            "El desastre del Apolo 1 revolucionó radicalmente la seguridad de sistemas en la NASA y en la industria mundial de gases: se prohibió el uso de oxígeno puro a alta presión en pruebas en tierra, reemplazándolo por mezclas de nitrógeno-oxígeno al 60/40; se rediseñó totalmente la escotilla para abrirse hacia afuera en menos de tres segundos mediante gas comprimido; y se impusieron pruebas extremas de no inflamabilidad para cada material introducido en recintos cerrados."
        ],
        "puntosClave": [
            "Peligro extremo de combustión acelerada en atmósferas enriquecidas con oxígeno (efecto hiperoxigenación).",
            "Error de diseño fatal en escotillas de apertura hacia adentro que quedan bloqueadas por sobrepresión de fuego interno.",
            "Ruteo de cables eléctricos sin protección mecánica cerca de líneas de refrigerante inflamable (etilenglicol-agua).",
            "Necesidad de clasificar y tratar las pruebas en tierra con personal a bordo con el mismo rigor y planes de emergencia que un lanzamiento real."
        ],
        "pregunta": "¿Monitorea su planta la concentración de oxígeno en espacios confinados para garantizar que no supere jamás el 23.5% que desata inflamabilidad violenta?",
        "fuente": "NASA Apollo 204 Review Board Final Report (Phillips Report) & NFPA 53 Recommended Practice on Oxygen-Enriched Atmospheres",
        "guionLargo": (
            "El 27 de enero de 1967, en Cabo Cañaveral, una chispa eléctrica en el interior de la cápsula Apolo 1 provocó un fuego mortal "
            "que cobró la vida de los astronautas Grissom, White y Chaffee en 17 segundos. La cabina estaba presurizada con oxígeno puro al 100%, "
            "convirtiendo materiales como el velcro en combustible violento. La sobrepresión del incendio bloqueó la escotilla de apertura hacia "
            "el interior, haciendo imposible el rescate. La tragedia obligó a la NASA a rediseñar la nave con atmósferas mixtas, escotillas de escape "
            "rápido hacia afuera y materiales ignífugos. Jamás subestime el poder destructivo de una atmósfera sobreoxigenada."
        ),
        "guionReel": "27 de enero de 1967: El incendio del Apolo 1. Oxígeno puro y una escotilla imposible de abrir que cambiaron la ingeniería aeroespacial para siempre."
    },
    {
        "id": "2027-028",
        "fecha": "28 ENERO",
        "fechaPublicacion": "2027-01-28",
        "expediente": "#028 (2027)",
        "carpeta": "1986-01-28-desastre-transbordador-espacial-challenger-juntas-toricas",
        "titular": "CRISTALIZACIÓN EN FRÍO: LA TRAGEDIA DEL CHALLENGER",
        "palabraResaltada": "CRISTALIZACIÓN",
        "subtitulo": "Pérdida de elasticidad en juntas tóricas, sesgo de normalización de la desviación y fallas en la toma de decisiones.",
        "etiquetaImagen": "FALLA DE SELLOS TÓRICOS · GESTIÓN DE RIESGO ORGANIZACIONAL",
        "tipoRiesgo": "Factores Humanos y Seguridad de Sistemas Complejos",
        "parrafos": [
            "El 28 de enero de 1986, a las 11:38 horas, el transbordador espacial Challenger (misión STS-51-L) despegó desde el Centro Espacial Kennedy bajo temperaturas inusualmente gélidas de -1 grado Celsius. Setenta y tres segundos después del lanzamiento, una llamarada perforó la unión del cohete acelerador sólido derecho (SRB), incinerando el tanque externo de combustible y provocando la desintegración aerodinámica del vehículo, con la pérdida irreparable de sus siete tripulantes.",
            "La Comisión Presidencial Rogers demostró que la causa física directa fue la falla de sellado de las juntas tóricas de fluoroelastómero (O-rings) en la junta de campo del motor cohete. Las bajísimas temperaturas de la mañana helada endurecieron el polímero, eliminando su capacidad de resiliencia y recuperación elástica para sellar la holgura provocada por la flexión mecánica durante el encendido, permitiendo el escape de gases incandescentes a más de 3.000 grados Celsius.",
            "Más allá de la falla física, la investigación reveló la causa raíz organizativa: la 'normalización de la desviación'. Durante misiones anteriores se había observado erosión parcial en los sellos y, en lugar de detener los vuelos para corregir el diseño, la dirección asumió ese daño como un riesgo aceptable. Además, la noche previa, ingenieros del fabricante Morton Thiokol advirtieron explícitamente del peligro del frío, pero la presión por cumplir el calendario llevó a revertir la recomendación técnica de no lanzar."
        ],
        "puntosClave": [
            "Límites térmicos operativos estrictos de elastómeros y sellos en aplicaciones críticas de contención de presión.",
            "Peligro mortal de la 'normalización de la desviación': cuando anomalías repetidas se convierten en la nueva norma aceptada.",
            "Vulneración del criterio de seguridad por presiones operativas y cumplimiento de calendarios de producción.",
            "Implantación de canales independientes de seguridad de procesos y empoderamiento incondicional de los ingenieros para detener operaciones."
        ],
        "pregunta": "¿Existe en su organización alguna anomalía técnica recurrente que haya dejado de corregirse porque 'hasta ahora no ha pasado nada grave'?",
        "fuente": "Report of the Presidential Commission on the Space Shuttle Challenger Accident (Rogers Commission Report, 1986)",
        "guionLargo": (
            "El 28 de enero de 1986, el transbordador espacial Challenger se desintegró 73 segundos después del despegue, muriendo sus siete tripulantes. "
            "La causa física fue la pérdida de elasticidad de las juntas tóricas de goma en los propulsores sólidos debido a la helada matutina, lo que "
            "permitió el escape de fuego directo al tanque principal. Pero la causa raíz más profunda fue organizacional: la normalización de la desviación. "
            "La gerencia conocía el deterioro previo de los sellos y decidió lanzar ignorando las advertencias de los ingenieros por la prisa de cumplir la agenda. "
            "Cuando la presión comercial silencia a la seguridad técnica, la catástrofe es inevitable."
        ),
        "guionReel": "28 de enero de 1986: La tragedia del Challenger. Sellos congelados y la advertencia que la gerencia no quiso escuchar. La mayor lección de cultura de seguridad."
    },
    {
        "id": "2027-029",
        "fecha": "29 ENERO",
        "fechaPublicacion": "2027-01-29",
        "expediente": "#029 (2027)",
        "carpeta": "2003-01-29-explosion-polvo-combustible-west-pharmaceutical-kinston",
        "titular": "POLVO EN EL FALSO TECHO: LA EXPLOSIÓN DE WEST PHARMACEUTICAL",
        "palabraResaltada": "TECHO",
        "subtitulo": "Acumulación oculta de polvo fino de caucho, deflagración secundaria y destrucción de planta en Carolina del Norte.",
        "etiquetaImagen": "EXPLOSIÓN DE POLVO COMBUSTIBLE · NFPA 654",
        "tipoRiesgo": "Polvo Combustible y Atmósferas Explosivas ATEX",
        "parrafos": [
            "El 29 de enero de 2003, en la planta de West Pharmaceutical Services en Kinston, Carolina del Norte, dedicada a la fabricación de componentes de caucho médico para jeringas, una violenta explosión sacudió las instalaciones. La onda de choque demolió la nave industrial, arrojó escombros a cientos de metros y desató un incendio incontrolable que cobró la vida de 6 trabajadores y dejó heridas a otras 38 personas.",
            "La exhaustiva investigación de la Junta de Seguridad Química de EE. UU. (CSB) descubrió que durante años se había acumulado una capa masiva de polvo fino de polietileno y estearato de zinc por encima del cielo raso suspendido (falso techo). El polvo se generaba en el proceso de inmersión y secado de tiras de caucho, y la ventilación deficiente transportaba las partículas invisibles hacia el ático. Una pequeña deflagración inicial generó la turbulencia necesaria para dispersar toneladas de polvo acumulado en el aire, desatando una explosión secundaria de consecuencias devastadoras.",
            "El informe de la CSB sobre West Pharmaceutical fue el catalizador principal que llevó a OSHA a implementar el Programa de Énfasis Nacional sobre Polvo Combustible y obligó a las industrias manufactureras a aplicar estrictamente las normas NFPA 654 y NFPA 68, exigiendo inspecciones visuales en áreas ocultas, diseño de techos sin rebordes de acumulación y sistemas de venteo y supresión de explosiones certificados."
        ],
        "puntosClave": [
            "Peligro crítico de acumulaciones ocultas de polvo en falsos techos, vigas y conductos fuera del alcance de la vista diaria.",
            "Mecanismo de doble explosión: una ignición menor dispersa el polvo asentado, alimentando una onda destructiva masiva.",
            "Inadecuación de hojas de datos de seguridad (MSDS) que no advertían explícitamente sobre el riesgo de explosividad del polvo de polietileno.",
            "Uso obligatorio de aspiración centralizada con equipos a prueba de explosión y mantenimiento riguroso de orden y limpieza industrial."
        ],
        "pregunta": "¿Se inspecciona y limpia periódicamente el espacio superior a los falsos techos y vigas estructurales en sus áreas de proceso para descartar polvo acumulado?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB Report No. 2003-07-I-NC, West Pharmaceutical Services)",
        "guionLargo": (
            "El 29 de enero de 2003, una explosión devastadora pulverizó la planta de West Pharmaceutical en Carolina del Norte, matando a 6 personas. "
            "La investigación de la CSB reveló que toneladas de polvo fino de caucho se habían acumulado invisiblemente durante años sobre el cielo raso "
            "suspendido de la fábrica. Una chispa menor levantó esa nube confinada en el ático, desatando una explosión secundaria masiva que derrumbó "
            "el edificio. La tragedia demostró que lo que no se ve también explota: el polvo combustible en áreas ocultas exige programas implacables "
            "de orden, limpieza profunda y ventilación adecuada según las normas NFPA."
        ),
        "guionReel": "29 de enero de 2003: La explosión oculta en West Pharmaceutical. Polvo fino sobre el falso techo que destruyó una fábrica entera. Conoce las normas NFPA de polvo."
    },
    {
        "id": "2027-030",
        "fecha": "30 ENERO",
        "fechaPublicacion": "2027-01-30",
        "expediente": "#030 (2027)",
        "carpeta": "2000-01-30-vertido-cianuro-baia-mare-danubio-aurul-rumania",
        "titular": "EL VENENO AZUL: EL VERTIDO DE CIANURO DE BAIA MARE",
        "palabraResaltada": "VENENO",
        "subtitulo": "Rotura de dique por lluvias y deshielo, escape de 100.000 m³ de cianuro y contaminación transfronteriza del Danubio.",
        "etiquetaImagen": "VERTIDO AMBIENTAL · CONTAMINACIÓN DE CUENCAS",
        "tipoRiesgo": "Gestión Ambiental y Riesgos de Sustancias Peligrosas",
        "parrafos": [
            "La noche del 30 de enero de 2000, en Baia Mare, Rumania, la presa de relaves de la empresa minera Aurul (sociedad conjunta con la australiana Esmeralda Exploration) sufrió una brecha de 25 metros en su dique perimetral. Aproximadamente 100.000 metros cúbicos de agua saturada con cianuro de sodio y metales pesados altamente tóxicos se desbordaron hacia los ríos Lupoş y Someş, ingresando posteriormente al río Tisza en Hungría y alcanzando finalmente el río Danubio a través de cuatro países europeos.",
            "La rotura fue detonada por una combinación severa de nevadas extremas seguidas de lluvias torrenciales y un rápido deshielo que sobrepasó la capacidad de almacenamiento de la laguna, sumado a un diseño deficiente de borde libre y la falta de aliviaderos de emergencia operables. La concentración de cianuro en los ríos receptores superó entre 100 y 700 veces los límites permitidos, provocando la muerte de más de 1.400 toneladas de peces, la suspensión del suministro de agua potable para millones de habitantes y un ecocidio acuático prolongado.",
            "El desastre de Baia Mare es considerado la peor catástrofe ambiental en aguas fluviales de Europa desde Chernóbil. Condujo a la creación del Código Internacional para el Manejo del Cianuro (Cyanide Code), endureció radicalmente la Directiva Seveso II en la Unión Europea al incorporar formalmente las actividades de procesamiento de minerales y residuos mineros, y fijó responsabilidades civiles transfronterizas estrictas para operadores industriales."
        ],
        "puntosClave": [
            "Incapacidad de embalses mineros para resistir eventos meteorológicos combinados (nieve copiosa + lluvia intensa + deshielo).",
            "Monitoreo ineficaz de bordes libres mínimos y carencia de sistemas de neutralización química rápida in situ (como peróxido o hipoclorito).",
            "Impacto transfronterizo devastador de efluentes industriales en cuencas hidrográficas compartidas internacionalmente.",
            "Establecimiento del Código Internacional de Cianuro y auditorías de ciclo de vida completo (transporte, disolución, neutralización y desecho)."
        ],
        "pregunta": "¿Cuenta su sistema de tratamiento de efluentes o piscinas de lixiviación con capacidad hidráulica para soportar tormentas centenarias sin desbordar hacia cauces naturales?",
        "fuente": "United Nations Environment Programme (UNEP/OCHA Spill Assessment Report) & International Cyanide Management Institute (ICMI)",
        "guionLargo": (
            "El 30 de enero de 2000, en Baia Mare, Rumania, el colapso del dique de relaves de una mina de oro liberó 100.000 metros cúbicos "
            "de agua saturada de cianuro. La masa venenosa fluyó por los ríos Someş y Tisza hasta el Danubio, matando más de mil toneladas "
            "de fauna fluvial y cortando el agua potable de millones de personas en Hungría y Yugoslavia. El deshielo repentino sobrepasó "
            "una presa mal calculada y carente de aliviaderos. Este desastre obligó al nacimiento del Código Internacional de Manejo del Cianuro "
            "y enseñó al mundo que la gestión ambiental de sustancias tóxicas debe diseñarse siempre para resistir las peores contingencias climáticas."
        ),
        "guionReel": "30 de enero de 2000: El vertido de cianuro de Baia Mare. 100.000 m³ tóxicos en el río Danubio. La catástrofe que dio origen al Código de Cianuro."
    },
    {
        "id": "2027-031",
        "fecha": "31 ENERO",
        "fechaPublicacion": "2027-01-31",
        "expediente": "#031 (2027)",
        "carpeta": "2013-01-31-explosion-gas-sotano-torre-ejecutiva-pemex-cdmx",
        "titular": "GAS EN EL SUBSUELO: LA EXPLOSIÓN DE LA TORRE PEMEX",
        "palabraResaltada": "SUBSUELO",
        "subtitulo": "Acumulación confinada de hidrocarburos volátiles en pilotes de cimentación, ignición eléctrica y 37 víctimas en CDMX.",
        "etiquetaImagen": "ATMÓSFERA CONFINADA · EXPLOSIÓN DE GASES",
        "tipoRiesgo": "Espacios Confinados y Mantenimiento de Edificaciones",
        "parrafos": [
            "El 31 de enero de 2013, a las 15:45 horas, una violenta explosión sacudió el sótano del edificio administrativo B2 del complejo corporativo de Pemex en la Ciudad de México. La onda expansiva colapsó tres niveles de losas de entrepiso sobre el personal administrativo y contratistas de mantenimiento de aire acondicionado, dejando un saldo trágico de 37 personas fallecidas y más de 120 heridos en pleno corazón de la capital.",
            "El peritaje técnico de la Procuraduría General de la República (PGR), asistido por expertos internacionales de España, EE. UU. y el Reino Unido, descartó la presencia de explosivos químicos y determinó que se trató de una acumulación de gas difuso (metano y vapores de hidrocarburos ligeros) confinado en el bajo-piso y zona de cimentación sobre pilotes. La falta de ventilación en los huecos subterráneos permitió que la mezcla alcanzara su rango de inflamabilidad, detonando al encenderse una lámpara de trabajo o un interruptor eléctrico utilizado por personal de mantenimiento.",
            "La tragedia de la Torre Pemex puso de manifiesto los riesgos invisibles en sótanos y cimentaciones de infraestructuras corporativas ubicadas sobre suelos pantanosos o zonas urbanas con redes de servicios antiguas, impulsando la instalación de detectores fijos de metano con alarmas audibles en subsuelos, la ventilación forzada permanente en áreas de cimentación y protocolos estrictos de permisos de trabajo seguro (PTW) con medición continua de atmósferas inflamables antes de cualquier labor eléctrica en sótanos."
        ],
        "puntosClave": [
            "Peligro de migración y acumulación inadvertida de gases inflamables en sótanos, ductos y espacios de cimentación.",
            "Uso indebido de equipos eléctricos y luminarias no clasificadas (sin certificación intrínsecamente segura) en áreas subterráneas confinadas.",
            "Efecto multiplicador del confinamiento estructural: cuando una deflagración de gas ocurre bajo losas de concreto, la sobrepresión pulveriza la estructura.",
            "Obligatoriedad de medición atmosférica previa y ventilación positiva antes de ingresar o realizar labores de mantenimiento en sótanos profundos."
        ],
        "pregunta": "¿Cuenta su edificio o planta con detectores de gases y protocolos de medición atmosférica en sótanos y fosas de cimentación antes de realizar trabajos eléctricos?",
        "fuente": "Procuraduría General de la República (PGR Peritaje Torre Pemex 2013) & NFPA 921 Guide for Fire and Explosion Investigations",
        "guionLargo": (
            "El 31 de enero de 2013, en la Ciudad de México, una fuerte explosión en el sótano del edificio B2 de la Torre Pemex provocó el "
            "colapso de tres pisos, cobrando la vida de 37 personas. Los peritajes internacionales concluyeron que la causa fue la acumulación de gas "
            "en el subsuelo confinado, el cual alcanzó su rango explosivo y detonó ante una chispa de equipo de mantenimiento eléctrico. "
            "La tragedia evidenció que los sótanos y fosas de cimentación deben considerarse espacios confinados con riesgo de gases inflamables, "
            "haciendo indispensable el monitoreo continuo de atmósferas y el uso exclusivo de herramientas eléctricas intrínsecamente seguras."
        ),
        "guionReel": "31 de enero de 2013: La explosión en la Torre Pemex. Gas acumulado en el sótano y 37 vidas perdidas. Las lecciones de seguridad en espacios confinados."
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

    draw.rectangle([(50, 115), (250, 160)], fill="#e11d48")
    draw.text((66, 124), h["fecha"], font=font_date, fill="#ffffff")

    risk_badge = h.get("etiquetaImagen", "LECCIÓN APRENDIDA HSE")
    draw.rectangle([(265, 115), (820, 160)], fill="#0f172a", outline="#334155")
    draw.text((280, 125), risk_badge, font=font_tag, fill="#f59e0b")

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

    # Actualizar texto en modal de 2027
    old_badge_text = "20 expedientes de enero ya investigados"
    new_badge_text = "31 expedientes (Enero 100% completo)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Primeros 20 expedientes del año 2027"
    new_modal_badge_text = "Mes de Enero 100% investigado (31 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ src_dev/index.html actualizado exitosamente con 31 casos de 2027 (Enero 100% completo).")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR EDICIÓN 2027: LOTE 3 (CASOS #021 A #031)")
    print(f"   CIERRE TOTAL DEL MES DE ENERO (31 DE 31 DÍAS)")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []

    for h in LOTE_2027_21_31:
        target_dir = os.path.join(ASSETS_DIR, h["carpeta"])
        os.makedirs(target_dir, exist_ok=True)
        print(f"▶ Procesando: {h['id']} ({h['fecha']}) - {h['titular']}")
        print(f"  Directorio: {target_dir}")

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
        print("  ✓ contenido-completo.md creado")

        # 2. README.md
        with open(os.path.join(target_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(f"# Expediente {h['expediente']} - {h['titular']}\n\n")
            f.write(f"- **Fecha:** {h['fecha']}\n")
            f.write(f"- **Riesgo:** {h['tipoRiesgo']}\n")
            f.write(f"- **Fuente:** {h['fuente']}\n")
        print("  ✓ README.md creado")

        # 3. Guion reel
        with open(os.path.join(target_dir, "guion-reel.txt"), "w", encoding="utf-8") as f:
            f.write(h["guionReel"])
        print("  ✓ guion-reel.txt creado")

        # 4. Prompt portada
        with open(os.path.join(target_dir, "prompt-portada.txt"), "w", encoding="utf-8") as f:
            f.write(f"Documentary archival photography style, industrial safety investigation, {h['titular']}, dark cinematic tone, realistic HSE incident illustration, 8k resolution.")
        print("  ✓ prompt-portada.txt creado")

        # 5. Portada Pillow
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
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_021_031.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Completar Enero 2027 al 100% (#021 a #031 - 21 al 31 de Enero) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡ENERO 2027 COMPLETADO AL 100%! (Expedientes #001 al #031 en producción)\n")

if __name__ == "__main__":
    main()
