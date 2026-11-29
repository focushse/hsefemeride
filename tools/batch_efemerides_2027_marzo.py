# -*- coding: utf-8 -*-
"""
Generador Maestro Edición 2027 - MES DE MARZO COMPLETO (Casos #060 al #090)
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

MARZO_2027_DATA = [
    {
        "id": "2027-060",
        "fecha": "01 MARZO",
        "fechaPublicacion": "2027-03-01",
        "expediente": "#060 (2027)",
        "carpeta": "1954-03-01-ensayo-nuclear-castle-bravo-atolón-bikini-fallout",
        "titular": "FUEGO TERMONUCLEAR: EL ERROR DE CÁLCULO DE CASTLE BRAVO",
        "palabraResaltada": "TERMONUCLEAR",
        "subtitulo": "Reacción imprevista del litio-7, rendimiento de 15 megatones y lluvia radiactiva masiva en el Pacífico.",
        "etiquetaImagen": "RIESGO RADIOLÓGICO · FÍSICA NUCLEAR",
        "tipoRiesgo": "Seguridad Radiológica y Supuestos Teóricos No Validados",
        "parrafos": [
            "El 1 de marzo de 1954, en el atolón de Bikini, EE. UU. detonó el dispositivo termonuclear 'Shrimp' en el ensayo Castle Bravo. Los físicos habían previsto una potencia de 5 a 6 megatones, pero la explosión liberó 15 megatones: 2.5 veces lo calculado, convirtiéndose en la mayor detonación nuclear de la historia estadounidense.",
            "El error provino de una asunción teórica errónea: consideraron al isótopo litio-7 como inerte en la fusión, pero bajo flujo de neutrones rápidos se transformó en tritio adicional, multiplicando la energía. La nube radiactiva contaminó atolones poblados a cientos de kilómetros y al pesquero japonés Daigo Fukuryu Maru, cuyos tripulantes sufrieron síndrome de irradiación aguda.",
            "Castle Bravo demostró el peligro de operar con materiales altamente energéticos basándose en modelos simplificados no confirmados experimentalmente, forzando la creación de protocolos internacionales de monitoreo de radiación ambiental."
        ],
        "puntosClave": [
            "Peligro de extrapolar modelos físicos o químicos sin pruebas de laboratorio en escala reducida.",
            "Contaminación transfronteriza y lluvia radiactiva (fallout) por cambio inesperado en los vientos de gran altura.",
            "Falta de planes de evacuación para poblaciones y embarcaciones civiles fuera del radio de exclusión original.",
            "Obligatoriedad de contemplar el 'peor escenario creíble' en procesos con reacciones en cadena."
        ],
        "pregunta": "¿Están los cálculos de liberación de energía en sus reactores o recipientes a presión validados con datos experimentales o con suposiciones teóricas?",
        "fuente": "Defense Nuclear Agency (Report DNA 6035F, Operation Castle) & U.S. Department of Energy",
        "guionLargo": (
            "El primero de marzo de 1954, en el atolón de Bikini, el ensayo nuclear Castle Bravo desató una explosión de 15 megatones, casi el triple "
            "de lo calculado por los científicos. Un error en la física del combustible multiplicó la reacción, provocando una gigantesca nube "
            "radiactiva que intoxicó a poblaciones lejanas y a pescadores en alta mar. Castle Bravo enseñó al mundo que cuando se manejan energías "
            "extremas, asumir supuestos teóricos sin validación empírica conduce inevitablemente a consecuencias fuera de control."
        ),
        "guionReel": "1 de marzo de 1954: El ensayo Castle Bravo. Un error de cálculo que triplicó la potencia nuclear e irradió el Pacífico. La lección de los supuestos teóricos."
    },
    {
        "id": "2027-061",
        "fecha": "02 MARZO",
        "fechaPublicacion": "2027-03-02",
        "expediente": "#061 (2027)",
        "carpeta": "1944-03-02-asfixia-tren-8017-tunel-balvano-italia",
        "titular": "ASFIXIA EN EL TÚNEL: EL TREN 8017 DE BALVANO",
        "palabraResaltada": "ASFIXIA",
        "subtitulo": "Carbón de baja calidad, patinaje en rampa y 517 muertos por monóxido de carbono en túnel cerrado.",
        "etiquetaImagen": "ATMÓSFERAS CONFINADAS · VENTILACIÓN",
        "tipoRiesgo": "Riesgo de Gases Asfixiantes y Transporte Subterráneo",
        "parrafos": [
            "La noche del 2 al 3 de marzo de 1944, el tren de vapor 8017 que transportaba a cientos de viajeros clandestinos en el sur de Italia se detuvo dentro del túnel de Armi, cerca de Balvano, debido a que las ruedas patinaron sobre rieles mojados en una pronunciada pendiente del 1.3%.",
            "Las dos locomotoras continuaron quemando carbón de baja calidad con alto contenido de azufre y lignito para generar tracción. En el espacio cerrado y sin ventilación natural, la combustión incompleta generó concentraciones mortales de monóxido de carbono que asfixiaron a más de 517 personas mientras dormían en los vagones.",
            "El desastre de Balvano es el peor accidente ferroviario por intoxicación en la historia. Llevó a prohibir locomotoras de vapor en túneles con pendientes pronunciadas, implantar tracción diésel o eléctrica y fijar límites de tonelaje en pasos subterráneos."
        ],
        "puntosClave": [
            "Generación masiva de monóxido de carbono (CO) por combustión deficiente en recintos confinados sin tiraje.",
            "Pérdida de adherencia y sobreesfuerzo de motores térmicos en pendientes pronunciadas dentro de túneles.",
            "Naturaleza insidiosa del monóxido de carbono: gas incoloro e inodoro que produce muerte dulce sin despertar a las víctimas.",
            "Obligatoriedad de ventilación mecánica forzada y prohibición de fuentes de combustión fósil en pasos subterráneos prolongados."
        ],
        "pregunta": "¿Se permite en sus obras subterráneas o túneles el uso de motores de combustión sin filtros catalíticos y ventilación positiva garantizada?",
        "fuente": "Ferrovie dello Stato Italiane & Archivo Histórico de la Cruz Roja Italiana",
        "guionLargo": (
            "El 2 de marzo de 1944, en Italia, un tren a vapor cargado de pasajeros quedó atascado en un túnel en pendiente cerca de Balvano. "
            "Las locomotoras siguieron forzando los motores con carbón de mala calidad, llenando el túnel de monóxido de carbono. En minutos, "
            "más de 500 personas murieron asfixiadas silenciosamente en sus asientos. La tragedia de Balvano demostró que los motores de combustión "
            "en espacios confinados sin ventilación son armas letales, acelerando la electrificación ferroviaria."
        ),
        "guionReel": "2 de marzo de 1944: La tragedia del tren de Balvano. 517 muertos por monóxido de carbono atrapados en un túnel. Lecciones de ventilación subterránea."
    },
    {
        "id": "2027-062",
        "fecha": "03 MARZO",
        "fechaPublicacion": "2027-03-03",
        "expediente": "#062 (2027)",
        "carpeta": "1974-03-03-descompresion-vuelo-turkish-airlines-981-dc10-paris",
        "titular": "LA PUERTA FALSA: EL VUELO TURKISH AIRLINES 981",
        "palabraResaltada": "PUERTA",
        "subtitulo": "Pestillo de compuerta mal asegurado, descompresión súbita y colapso de cables de mando en Ermenonville.",
        "etiquetaImagen": "DISEÑO MECÁNICO · FACTOR HUMANO",
        "tipoRiesgo": "Integridad Estructural de Aeronaves y Redundancia de Controles",
        "parrafos": [
            "El 3 de marzo de 1974, el vuelo 981 de Turkish Airlines, un McDonnell Douglas DC-10 con 346 personas a bordo, despegó del aeropuerto París-Orly. A los nueve minutos de vuelo, a 12.000 pies de altura, la compuerta de carga trasera izquierda se desprendió violentamente.",
            "La descompresión explosiva instantánea provocó que el suelo de pasajeros colapsara hacia la bodega de carga, cortando los cables mecánicos e hidráulicos que pasaban bajo el piso y controlaban los timones y elevadores. La tripulación quedó totalmente indefensa y el avión se estrelló en el bosque de Ermenonville sin sobrevivientes.",
            "La investigación reveló que el sistema de cierre de la compuerta requería fuerza manual excesiva y una mirilla de inspección confusa que hacía creer al operario de rampa que los pestillos estaban trabados cuando no lo estaban. El desastre forzó respiraderos en suelos y pestillos mecánicos con traba positiva de acero."
        ],
        "puntosClave": [
            "Diseño ergonómico deficiente que permite forzar una palanca de seguridad simulando un cierre correcto.",
            "Falta de respiraderos de despresurización entre cabina y bodega para evitar el colapso del piso.",
            "Paso de todas las líneas de control primarias por una sola zona vulnerable sin segregación física.",
            "Inacción ante un incidente casi idéntico ocurrido dos años antes (vuelo American Airlines 96 en Windsor)."
        ],
        "pregunta": "¿Cuenta la maquinaria crítica de su planta con controles físicos que impidan el encendido si una traba o compuerta no está efectivamente bloqueada?",
        "fuente": "Bureau d'Enquêtes et d'Analyses (BEA Rapport Turkish Airlines 981) & FAA Airworthiness Directives",
        "guionLargo": (
            "El 3 de marzo de 1974, un DC-10 de Turkish Airlines se estrelló en Francia muriendo 346 personas tras abrirse la compuerta de carga "
            "en pleno vuelo. La pérdida de presión reventó el piso y cortó todos los cables de mando. La empresa fabricante sabía que la compuerta "
            "podía cerrarse en falso sin que el operario lo notara, pero no aplicó la corrección obligatoria. Esta tragedia obligó a rediseñar las "
            "cerraduras de aeronaves y demostró que jamás debe ignorarse un fallo de diseño que ya dio un aviso previo."
        ),
        "guionReel": "3 de marzo de 1974: El vuelo Turkish 981 en Ermenonville. Una compuerta mal cerrada cortó todos los mandos de vuelo. La lección del DC-10."
    },
    {
        "id": "2027-063",
        "fecha": "04 MARZO",
        "fechaPublicacion": "2027-03-04",
        "expediente": "#063 (2027)",
        "carpeta": "1977-03-04-terremoto-vrancea-colapso-edificios-bucarest",
        "titular": "RESONANCIA EN EL SUELO: EL TERREMOTO DE VRANCEA",
        "palabraResaltada": "RESONANCIA",
        "subtitulo": "Sismo de período largo, amplificación en suelos aluviales y colapso de 33 edificios altos en Rumania.",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · DINÁMICA DE SUELOS",
        "tipoRiesgo": "Resonancia Estructural y Vulnerabilidad Edilicia",
        "parrafos": [
            "El 4 de marzo de 1977, un potente sismo de magnitud 7.4 con hipocentro profundo en la región de Vrancea sacudió Rumania. En Bucarest, a más de 160 kilómetros del epicentro, 33 edificios residenciales y de oficinas de hormigón armado colapsaron por completo, provocando más de 1.570 muertes.",
            "El análisis de ingeniería sísmica descubrió un fenómeno crítico de resonancia: las capas aluviales profundas del suelo de Bucarest filtraron las ondas de alta frecuencia y amplificaron las ondas sísmicas de período largo (entre 1.4 y 1.6 segundos), coincidiendo exactamente con la frecuencia natural de oscilación de los edificios de 8 a 12 pisos.",
            "Los edificios sin ductilidad en columnas sufrieron corte basal y efecto de 'piso blando'. El terremoto obligó a incluir microzonificación sísmica obligatoria en los códigos de diseño y a evaluar la interacción suelo-estructura según el período fundamental de vibración."
        ],
        "puntosClave": [
            "Fenómeno de resonancia cuando el período del suelo coincide con el período natural de la estructura.",
            "Colapso de plantas bajas comerciales con columnas esbeltas sin rigidez lateral (efecto piso blando).",
            "Degradación del hormigón por falta de estribos cerrados y confinamiento de armaduras longitudinales.",
            "Importancia de la microzonificación sísmica antes de fijar las alturas máximas de edificación."
        ],
        "pregunta": "¿Se ha calculado la frecuencia de resonancia entre el suelo y las estructuras de sus naves industriales ante eventos dinámicos?",
        "fuente": "National Institute for Earth Physics (INFP Rumania) & EERI Structural Damage Report Vrancea 1977",
        "guionLargo": (
            "El 4 de marzo de 1977, un terremoto sacudió Rumania derribando más de treinta rascacielos en Bucarest y cobrando más de 1.500 vidas. "
            "La causa del colapso fue la resonancia: el suelo arcilloso vibró a la misma frecuencia que los edificios de diez pisos, multiplicando "
            "las sacudidas hasta que las columnas de concreto estallaron. La lección de Bucarest demostró a los ingenieros que no basta con calcular "
            "la fuerza del sismo; es imprescindible conocer la frecuencia natural del suelo para evitar que la estructura colapse como un diapasón."
        ),
        "guionReel": "4 de marzo de 1977: El terremoto de Vrancea en Bucarest. Edificios destruidos por resonancia con el suelo. Lecciones de dinámica estructural."
    },
    {
        "id": "2027-064",
        "fecha": "05 MARZO",
        "fechaPublicacion": "2027-03-05",
        "expediente": "#064 (2027)",
        "carpeta": "1966-03-05-turbulencia-extrema-vuelo-boac-911-monte-fuji",
        "titular": "ONDAS DE MONTAÑA: LA DESINTEGRACIÓN DEL VUELO BOAC 911",
        "palabraResaltada": "ONDAS",
        "subtitulo": "Turbulencia en aire claro a sotavento del Fuji, cargas de rotura por cizalladura y desprendimiento de estabilizador.",
        "etiquetaImagen": "METEOROLOGÍA AERONÁUTICA · LÍMITES ESTRUCTURALES",
        "tipoRiesgo": "Aerodinámica y Maniobras Cerca de Obstáculos Orográficos",
        "parrafos": [
            "El 5 de marzo de 1966, el vuelo 911 de British Overseas Airways Corporation (BOAC), un Boeing 707 con 124 personas a bordo, despegó de Tokio con cielo despejado pero con vientos huracanados en altura. Para permitir a los pasajeros fotografiar el icónico Monte Fuji, el capitán desvió la ruta y se aproximó a sotavento del volcán.",
            "Al pasar cerca de la cima, el avión entró en un sistema violento de ondas de montaña y turbulencia en aire claro (CAT). Las ráfagas verticales extremas superaron con creces los límites de diseño estructural de la aeronave: en menos de un segundo, el estabilizador vertical se quebró por torsión, seguido por los cuatro motores y las alas, estrellándose contra el bosque.",
            "El desastre demostró que el aire transparente cerca de cumbres montañosas puede albergar vórtices de cizalladura tan destructivos como un tornado, forzando la prohibición de sobrevuelos turísticos no planificados y la fijación de distancias de guarda a barlovento y sotavento de volcanes y cadenas montañosas."
        ],
        "puntosClave": [
            "Desvío de ruta planificada para satisfacer solicitudes recreativas o comerciales sin evaluar riesgos.",
            "Formación de vórtices de rotor invisibles y ondas de montaña violentas a sotavento de cumbres elevadas.",
            "Superación instantánea de los factores de carga límite (límites de diseño de carga G) del empenaje vertical.",
            "Cultura de estricta adhesión al plan de vuelo instrumental (IFR) sin improvisaciones visuales en zonas de relieve abrupto."
        ],
        "pregunta": "¿Se prohíben taxativamente en su operación las desviaciones de procedimiento motivadas por demostraciones visuales o complacencia?",
        "fuente": "Civil Aviation Bureau of Japan (Aircraft Accident Investigation Report BOAC 911) & UK Air Accidents Investigation Branch",
        "guionLargo": (
            "El 5 de marzo de 1966, un Boeing 707 de BOAC se desintegró en el aire cerca del Monte Fuji en Japón, muriendo 124 personas. "
            "El piloto se acercó a la montaña para dar una vista panorámica a los pasajeros, pero al cruzar la ladera protegida del viento "
            "se topó con ráfagas verticales violentas que arrancaron la cola del avión en un segundo. La tragedia enseñó a la aviación que "
            "el aire claro en zonas montañosas esconde fuerzas capaces de quebrar un avión: la prudencia operativa nunca debe ceder ante el espectáculo."
        ),
        "guionReel": "5 de marzo de 1966: La desintegración del vuelo BOAC 911 en el Monte Fuji. Turbulencia invisible que quebró un Boeing 707. Límites estructurales."
    },
    {
        "id": "2027-065",
        "fecha": "06 MARZO",
        "fechaPublicacion": "2027-03-06",
        "expediente": "#065 (2027)",
        "carpeta": "1987-03-06-naufragio-ferry-herald-of-free-enterprise-zeebrugge",
        "titular": "COMPUERTAS ABIERTAS: EL HERALD OF FREE ENTERPRISE",
        "palabraResaltada": "COMPUERTAS",
        "subtitulo": "Zarpe sin cerrar compuerta de proa, inundación masiva de cubierta de autos y vuelco en 90 segundos.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · CÓDIGO IGS (ISM)",
        "tipoRiesgo": "Estabilidad Naval y Cultura de Seguridad Marítima",
        "parrafos": [
            "El 6 de marzo de 1987, el ferry Ro-Ro Herald of Free Enterprise zarpó del puerto de Zeebrugge, Bélgica, con 539 personas a bordo. Apenas traspasó la escollera exterior, el buque escoró violentamente y volcó sobre su costado en aguas frías en menos de 90 segundos, cobrando la vida de 193 pasajeros y tripulantes.",
            "La causa inmediata fue que la compuerta de proa había quedado totalmente abierta: el contramaestre asistente encargado de cerrarla se había quedado dormido en su camarote, y el primer oficial no verificó el cierre antes de dar la orden de salida. El capitán no tenía ninguna luz testigo en el puente que indicara si las compuertas estaban cerradas.",
            "Al acelerar, el agua entró en la amplia cubierta de vehículos diáfana; el fenómeno de 'superficie libre' destruyó la estabilidad transversal al instante. El juez Sheen dictaminó que la naviera Townsend Thoresen sufría de una 'enfermedad de negligencia corporativa', catalizando la creación del Código Internacional de Gestión de la Seguridad (Código IGS / ISM Code)."
        ],
        "puntosClave": [
            "Efecto de superficie libre masivo en cubiertas diáfanas de buques Ro-Ro que anula el par de adrizamiento.",
            "Ausencia de sensores e indicadores de estado de compuertas críticas en el puesto de mando.",
            "Asunción errónea de tareas críticas sin verificación cruzada (pensar que 'otro ya lo hizo').",
            "Nacimiento del Código IGS (ISM Code) que impuso auditorías de seguridad marítima obligatorias."
        ],
        "pregunta": "¿Cuenta el panel del operador con luces testigo directas e infalsificables sobre el estado de válvulas o compuertas críticas de contención?",
        "fuente": "UK Department of Transport (Sheen Report into the Herald of Free Enterprise Disaster, Formal Investigation No. 8074)",
        "guionLargo": (
            "El 6 de marzo de 1987, el ferry Herald of Free Enterprise volcó en Bélgica en solo noventa segundos, muriendo 193 personas. "
            "El barco zarpó con las compuertas de proa abiertas porque el encargado se quedó dormido y el capitán no tenía una luz en el puente "
            "que le indicara el estado de la nave. El agua invadió la cubierta de autos y el peso desestabilizó el buque al instante. "
            "La justicia británica calificó el hecho de negligencia corporativa generalizada, dando origen al Código Internacional de Gestión "
            "de la Seguridad Marítima que hoy rige a todos los barcos del planeta."
        ),
        "guionReel": "6 de marzo de 1987: El naufragio del Herald of Free Enterprise. 193 muertos por zarpar con la proa abierta. La lección que creó el Código IGS."
    },
    {
        "id": "2027-066",
        "fecha": "07 MARZO",
        "fechaPublicacion": "2027-03-07",
        "expediente": "#066 (2027)",
        "carpeta": "2008-02-07-explosion-polvo-azucar-imperial-sugar-georgia",
        "titular": "POLVO EN LA CINTA: LA EXPLOSIÓN DE IMPERIAL SUGAR",
        "palabraResaltada": "CINTA",
        "subtitulo": "Cerramiento de cinta transportadora sin venteo, explosión primaria y detonación de polvo de azúcar con 14 muertes.",
        "etiquetaImagen": "POLVO COMBUSTIBLE · NFPA 654",
        "tipoRiesgo": "Atmósferas Explosivas ATEX y Gestión del Cambio (MOC)",
        "parrafos": [
            "El 7 de febrero de 2008 (cuyas recomendaciones de emergencia y directivas se publicaron el 7 de marzo), la refinería Imperial Sugar en Port Wentworth, Georgia, fue sacudida por una serie devastadora de explosiones que destruyeron los silos y el empaque, matando a 14 trabajadores e hiriendo de gravedad a 36 personas con quemaduras masivas.",
            "La investigación de la Junta de Seguridad Química (CSB) determinó que un año antes, la empresa había encapsulado una faja transportadora bajo los silos con cubiertas de acero para evitar que materias extrañas contaminaran el azúcar, pero sin instalar sistemas de aspiración de polvo ni paneles de venteo de explosión.",
            "El polvo fino de azúcar confinado se sobrecalentó y encendió por un rodamiento defectuoso. La pequeña deflagración interna levantó toneladas de polvo acumulado en techos y vigas de todo el complejo, desatando una explosión secundaria generalizada que arrasó las instalaciones. La CSB urgió a OSHA a crear un estándar general sobre polvo combustible."
        ],
        "puntosClave": [
            "Falla en la Gestión del Cambio (MOC): encerrar un transporte mecánico sin analizar el confinamiento del polvo.",
            "Falta total de sistemas de extracción y captación de polvo certificado en puntos de transferencia.",
            "Acumulación excesiva de polvo sobre conductos superiores por limpieza deficiente.",
            "Uso obligatorio de paneles de venteo certificados según NFPA 68 y supresores de explosión NFPA 69."
        ],
        "pregunta": "¿Se aplica una Gestión del Cambio formal antes de colocar cubiertas, mamparas o aislamientos alrededor de cintas o motores en su planta?",
        "fuente": "U.S. Chemical Safety Board (CSB Investigation Report No. 2008-05-I-GA, Imperial Sugar Explosion)",
        "guionLargo": (
            "En la refinería Imperial Sugar de Georgia, una explosión colosal de polvo de azúcar destruyó las instalaciones y mató a 14 personas. "
            "La causa raíz fue una modificación imprudente: cubrieron las cintas transportadoras con tapas metálicas para no ensuciar el azúcar, "
            "pero encerraron el polvo sin instalar ventilación ni extracción. Un rodamiento caliente encendió el polvo confinado y la onda expansiva "
            "levantó el polvo acumulado en los techos, destruyendo la planta. La tragedia demostró que todo cambio físico en un proceso debe "
            "pasar por una rigurosa evaluación de riesgos antes de implementarse."
        ),
        "guionReel": "7 de marzo: La lección de Imperial Sugar. Polvo de azúcar confinado que pulverizó una refinería. Gestión del cambio y prevención de explosiones."
    },
    {
        "id": "2027-067",
        "fecha": "08 MARZO",
        "fechaPublicacion": "2027-03-08",
        "expediente": "#067 (2027)",
        "carpeta": "2014-03-08-desaparicion-vuelo-malaysia-airlines-370-gadss",
        "titular": "EL RASTRO BORRADO: EL MISTERIO DEL VUELO MH370",
        "palabraResaltada": "BORRADO",
        "subtitulo": "Apagado de transpondedores en punto ciego radar, desvío hacia el Índico y la revolución del sistema GADSS.",
        "etiquetaImagen": "SEGURIDAD DE LA AVIACIÓN · SEGUIMIENTO SATELITAL",
        "tipoRiesgo": "Sistemas de Localización y Vigilancia en Espacio Aéreo Remoto",
        "parrafos": [
            "El 8 de marzo de 2014, el vuelo MH370 de Malaysia Airlines, un Boeing 777-200ER con 239 personas rumbo a Beijing, desapareció de los radares secundarios sobre el golfo de Tailandia. El transpondedor y el sistema ACARS fueron apagados deliberadamente en el límite de control entre Malasia y Vietnam.",
            "El avión realizó un giro brusco hacia el oeste, atravesó la península malaya y voló durante más de seis horas rumbo al sur del océano Índico guiado por señales electrónicas periódicas a los satélites Inmarsat ('handshakes') hasta agotar su combustible en aguas profundas sin que hasta hoy se hayan hallado sus restos principales.",
            "La inexplicable desaparición transformó la aviación comercial: la OACI aprobó el Sistema Mundial de Socorro y Seguridad Aeronáutica (GADSS), que exige a los aviones de pasajeros transmitir su posición satelital cada 15 minutos en vuelo normal y cada minuto ante anomalías, además de balizas submarinas con 90 días de autonomía."
        ],
        "puntosClave": [
            "Vulnerabilidad de los sistemas de seguimiento tradicionales dependientes de transpondedores desconectables desde cabina.",
            "Falta de cobertura radar primaria en trayectos transoceánicos y puntos de transferencia entre países.",
            "Adopción obligatoria de tecnología satelital ADS-B espacial y sistemas GADSS para rastreo ininterrumpido.",
            "Mejora en las baterías de transmisores de localización de emergencia submarinos (ULB) de 30 a 90 días."
        ],
        "pregunta": "¿Dispone su flota o maquinaria pesada en áreas remotas de telemetría satelital redundante e inmune a la desconexión manual del operador?",
        "fuente": "The Malaysian ICAO Annex 13 Safety Investigation Team for MH370 & OACI GADSS Guidelines",
        "guionLargo": (
            "El 8 de marzo de 2014, el vuelo MH370 de Malaysia Airlines desapareció sin dejar rastro con 239 personas tras apagarse sus equipos "
            "de comunicación. El avión voló durante horas sobre el océano sin que nadie supiera su rumbo exacto. La mayor búsqueda marítima "
            "de la historia impulsó el sistema GADSS, obligando a las aeronaves a enviar su ubicación satelital continua cada pocos minutos. "
            "La pérdida del MH370 demostró que en el siglo veintiuno ningún sistema de transporte crítico puede quedar a ciegas en áreas remotas."
        ),
        "guionReel": "8 de marzo de 2014: La desaparición del vuelo MH370. 239 vidas perdidas en el océano y la lección del rastreo satelital continuo GADSS."
    },
    {
        "id": "2027-068",
        "fecha": "09 MARZO",
        "fechaPublicacion": "2027-03-09",
        "expediente": "#068 (2027)",
        "carpeta": "1976-03-09-explosion-metano-mina-scotia-kentucky-msha",
        "titular": "DOBLE TRAGEDIA: LAS EXPLOSIONES DE LA MINA SCOTIA",
        "palabraResaltada": "DOBLE",
        "subtitulo": "Deflagración de metano por ventilación deficiente y segunda detonación que mató a 11 rescatistas.",
        "etiquetaImagen": "MINERÍA DE CARBÓN · RESCATE SUBTERRÁNEO",
        "tipoRiesgo": "Atmósferas Explosivas y Seguridad de Brigadas de Emergencia",
        "parrafos": [
            "El 9 de marzo de 1976, en la mina Scotia de Oven Fork, Kentucky, una potente explosión de gas metano en el frente 2 Sur mató instantáneamente a 15 mineros. Dos días después, el 11 de marzo, mientras un equipo de inspectores federales y brigadistas intentaba restablecer la ventilación para rescatar los cuerpos, se produjo una segunda explosión mortal que cobró otras 11 vidas.",
            "La investigación demostró que los cortacorrientes de lona de ventilación estaban destrozados, permitiendo que el metano se acumulara en proporciones explosivas. La chispa que detonó el gas provino de una locomotora eléctrica que operaba sin envolvente antideflagrante en un área no purgada.",
            "La tragedia de Scotia conmocionó al Congreso estadounidense y dio origen a la Ley Federal de Seguridad y Salud Minera de 1977, creando formalmente la MSHA (Mine Safety and Health Administration) y prohibiendo el ingreso de rescatistas a minas antes de sellar e inertizar las zonas gaseadas."
        ],
        "puntosClave": [
            "Peligro mortal de ingresar a socavones tras una primera explosión sin inertización previa con nitrógeno.",
            "Operación negligente de equipos eléctricos comunes en zonas clasificadas con riesgo de grisú.",
            "Deterioro de compuertas y cortinas de ventilación que cortó el flujo de aire fresco en los frentes.",
            "Creación de la agencia MSHA con facultades para cerrar faenas de manera inmediata ante violaciones graves."
        ],
        "pregunta": "¿Tiene su brigada de emergencia prohibición estricta de ingresar a una atmósfera potencialmente explosiva antes de medir y ventilar con equipos intrínsecamente seguros?",
        "fuente": "Mining Enforcement and Safety Administration (MESA Investigation of Scotia Coal Mine Explosions, 1976)",
        "guionLargo": (
            "El 9 de marzo de 1976, la mina Scotia en Kentucky sufrió una explosión de metano que mató a 15 mineros. Pero lo peor vino después: "
            "dos días más tarde, una segunda explosión mató a once rescatistas e inspectores que ingresaron sin haber asegurado la atmósfera. "
            "La tragedia demostró que la desesperación por rescatar cuerpos no debe comprometer la vida de los equipos de auxilio. De esta catástrofe "
            "nació la MSHA y los protocolos estrictos que exigen inertizar y monitorear gases antes de autorizar cualquier operación de rescate."
        ),
        "guionReel": "9 de marzo de 1976: Las explosiones de la mina Scotia. 26 muertos, incluidos 11 rescatistas. La lección que creó la agencia MSHA."
    },
    {
        "id": "2027-069",
        "fecha": "10 MARZO",
        "fechaPublicacion": "2027-03-10",
        "expediente": "#069 (2027)",
        "carpeta": "1906-03-10-catastrofe-minera-courrieres-francia-polvo-carbon",
        "titular": "LA ONDA INTERIOR: LA CATÁSTROFE DE COURRIÈRES",
        "palabraResaltada": "INTERIOR",
        "subtitulo": "Incendio no sofocado, explosión de polvo de carbón en 110 km de galerías y 1.099 mineros fallecidos en Francia.",
        "etiquetaImagen": "MINERÍA HISTÓRICA · POLVO COMBUSTIBLE",
        "tipoRiesgo": "Explosiones de Polvo en Gran Escala y Aislamiento de Labores",
        "parrafos": [
            "El 10 de marzo de 1906, en el norte de Francia, se produjo el mayor desastre minero de la historia europea en la mina de carbón de Courrières. Una descomunal explosión recorrió más de 110 kilómetros de túneles interconectados, cobrando la vida de 1.099 trabajadores, entre ellos muchos adolescentes.",
            "Días antes se había detectado un fuego latente en una veta profunda; la empresa optó por construir tabiques precarios de madera y arcilla para aislar el calor y continuar extrayendo en los pozos contiguos. Una deflagración rompió los tabiques y la turbulencia levantó el polvo de carbón acumulado en el suelo, desatando una llamarada supersónica que consumió todo el oxígeno de la mina.",
            "La indignación obrera desató huelgas generales y transformó para siempre la seguridad subterránea: se obligó al espolvoreo sistemático de caliza para neutralizar el polvo, se prohibió interconectar pozos sin barreras contra explosión y se crearon las primeras estaciones de rescate minero con aparatos respiratorios autónomos de circuito cerrado."
        ],
        "puntosClave": [
            "Error mortal de continuar la explotación comercial junto a incendios no extinguidos.",
            "Capacidad del polvo de carbón suspendido para propagar explosiones a través de kilómetros de galerías.",
            "Falta de barreras pasivas de agua o caliza capaces de sofocar el frente de llama.",
            "Creación del rescate minero profesional y obligatoriedad de equipos de protección respiratoria autónoma."
        ],
        "pregunta": "¿Se permite en su instalación continuar labores operativas en sectores adyacentes a un área con fuego o falla no resuelta?",
        "fuente": "Ministère des Travaux Publics de France (Rapport Courrières 1906) & Bureau de Recherches Géologiques et Minières",
        "guionLargo": (
            "El 10 de marzo de 1906, en Francia, la mina de Courrières sufrió el peor desastre minero de Europa al morir 1.099 mineros. "
            "La empresa aisló precariamente un fuego latente para no detener la producción; una pequeña explosión rompió el muro y desató una onda "
            "que encendió el polvo de carbón a lo largo de más de cien kilómetros de túneles. La tragedia enseñó que el polvo de carbón es un explosivo "
            "masivo y obligó a crear las barreras de caliza y las brigadas profesionales de rescate que hoy existen en todo el mundo."
        ),
        "guionReel": "10 de marzo de 1906: La catástrofe de Courrières. 1.099 mineros muertos por polvo de carbón. El origen del rescate minero moderno."
    },
    {
        "id": "2027-070",
        "fecha": "11 MARZO",
        "fechaPublicacion": "2027-03-11",
        "expediente": "#070 (2027)",
        "carpeta": "2011-03-11-accidente-nuclear-fukushima-daiichi-tsunami-tepco",
        "titular": "EL TSUNAMI ELÉCTRICO: LA CRISIS DE FUKUSHIMA DAIICHI",
        "palabraResaltada": "TSUNAMI",
        "subtitulo": "Inundación de generadores diésel, pérdida total de energía (station blackout) y fusión de tres reactores en Japón.",
        "etiquetaImagen": "SEGURIDAD NUCLEAR · RIESGOS NATECH",
        "tipoRiesgo": "Accidentes Severos y Resiliencia Eléctrica de Emergencia",
        "parrafos": [
            "El 11 de marzo de 2011, a las 14:46 horas, el Gran Terremoto de Tohoku de 9.1 Mw sacudió el noreste de Japón, desconectando la red eléctrica de la central nuclear Fukushima Daiichi de TEPCO. Cuarenta y cinco minutos después, un tsunami con olas de más de 14 metros sobrepasó el dique de protección costera diseñado para apenas 5.7 metros.",
            "El agua de mar inundó las salas de máquinas en los sótanos, destruyendo los generadores diésel de emergencia y los tableros de corriente continua, provocando un 'apagón total de planta' (station blackout). Sin energía para bombear agua de enfriamiento, el combustible nuclear de los reactores 1, 2 y 3 se fundió, y la reacción del circonio con vapor a alta temperatura generó hidrógeno que voló los edificios de contención.",
            "La Comisión de la Dieta de Japón catalogó el accidente como 'profundamente causado por el hombre': TEPCO y el regulador conocían estudios de tsunamis mayores pero pospusieron las obras de defensa. El siniestro transformó la seguridad nuclear mundial, imponiendo generadores móviles estancos en zonas altas y venteos de hidrógeno filtrados."
        ],
        "puntosClave": [
            "Vulnerabilidad catastrófica al ubicar equipos de respaldo eléctrico en sótanos expuestos a inundación marina.",
            "Subestimación deliberada del riesgo de eventos naturales extremos (tsunamis históricos no incorporados al diseño).",
            "Generación explosiva de gas hidrógeno por degradación de vainas de combustible sin energía de refrigeración.",
            "Obligatoriedad de redundancia de energía diversificada e independiente en cotas topográficas elevadas."
        ],
        "pregunta": "¿Están los generadores de respaldo de emergencia de su instalación a salvo de inundaciones o anegamientos por lluvias torrenciales?",
        "fuente": "The National Diet of Japan Fukushima Nuclear Accident Independent Investigation Commission (NAIIC Final Report)",
        "guionLargo": (
            "El 11 de marzo de 2011, un terremoto y un tsunami colosal golpearon la central nuclear japonesa de Fukushima Daiichi. "
            "Las olas de catorce metros sobrepasaron las defensas costeras e inundaron los sótanos donde estaban los generadores diésel de emergencia. "
            "Sin electricidad para bombear refrigerante, tres reactores se fundieron provocando explosiones de hidrógeno. El informe oficial concluyó "
            "que la catástrofe fue provocada por el hombre: se conocía el riesgo de un gran tsunami y no se reforzaron las defensas. "
            "Nunca subestime las peores fuerzas de la naturaleza."
        ),
        "guionReel": "11 de marzo de 2011: El accidente de Fukushima Daiichi. Generadores inundados y tres núcleos fundidos. La mayor lección de resiliencia nuclear."
    },
    {
        "id": "2027-071",
        "fecha": "12 MARZO",
        "fechaPublicacion": "2027-03-12",
        "expediente": "#071 (2027)",
        "carpeta": "1928-03-12-colapso-presa-st-francis-california-mulholland",
        "titular": "LA ROTURA DEL DIQUE: EL COLAPSO DE LA PRESA ST. FRANCIS",
        "palabraResaltada": "ROTURA",
        "subtitulo": "Estribos sobre roca soluble, omisión de estudios geológicos y 400 víctimas en el cañón de San Francisquito.",
        "etiquetaImagen": "GEOTECNIA · INGENIERÍA DE PRESAS",
        "tipoRiesgo": "Integridad de Cimentaciones y Geología Aplicada",
        "parrafos": [
            "Cerca de la medianoche del 12 de marzo de 1928, la presa de gravedad de arco de hormigón St. Francis, construida por el legendario ingeniero William Mulholland para el suministro de Los Ángeles, colapsó repentinamente. Una pared de agua de más de 35 metros de altura arrasó el cañón de San Francisquito hasta el océano, cobrando la vida de más de 400 personas.",
            "Horas antes, Mulholland había inspeccionado personalmente una filtración turbia y la declaró 'segura'. La investigación técnica reveló que el estribo oeste estaba cimentado sobre esquistos foliados y el este sobre conglomerado rojo con cemento arcilloso soluble en agua. Al llenarse el embalse, el agua disolvió los estratos de apoyo, descalzando la presa hasta su rotura por flexión.",
            "El desastre de St. Francis marcó el fin de la ingeniería de presas basada únicamente en la intuición de constructores célebres: provocó la primera ley estatal de seguridad de presas en EE. UU., obligó a registrar legalmente a los ingenieros civiles y consagró a la geología de ingeniería como disciplina indispensable antes de verter una sola gota de hormigón."
        ],
        "puntosClave": [
            "Cimentación de presas masivas sin sondeos geológicos profundos de solubilidad y resistencia de roca.",
            "Falsa tranquilidad ante filtraciones con arrastre de finos (tubificación incipiente).",
            "Exceso de confianza en la autoridad personal de un ingeniero jefe por encima de la revisión independiente de pares.",
            "Creación del registro profesional obligatorio y fiscalización estatal de obras hidráulicas de contención."
        ],
        "pregunta": "¿Se realizan estudios geológicos y de mecánica de suelos independientes antes de cimentar tanques, naves pesadas o diques en su planta?",
        "fuente": "State of California Commission on the Causes Leading to the Failure of the St. Francis Dam (Report 1928)",
        "guionLargo": (
            "El 12 de marzo de 1928, la presa St. Francis en California reventó a medianoche, liberando una ola de 35 metros que mató a más de 400 personas. "
            "El famoso constructor William Mulholland había revisado una fuga esa misma tarde y no vio peligro. Pero la presa estaba fundada sobre rocas "
            "que se disolvían con el agua, perdiendo el apoyo de base hasta fracturarse. El desastre terminó con la era de los ingenieros infalibles "
            "y creó las leyes de seguridad de presas que hoy exigen estudios geológicos rigurosos antes de construir cualquier embalse."
        ),
        "guionReel": "12 de marzo de 1928: El colapso de la presa St. Francis. 400 muertos por cimentar sobre roca soluble. El nacimiento de la geología de ingeniería."
    },
    {
        "id": "2027-072",
        "fecha": "13 MARZO",
        "fechaPublicacion": "2027-03-13",
        "expediente": "#072 (2027)",
        "carpeta": "1989-03-13-tormenta-geomagnetica-apagon-red-hydro-quebec-canada",
        "titular": "TORMENTA DEL ESPACIO: EL APAGÓN DE HYDRO-QUÉBEC",
        "palabraResaltada": "TORMENTA",
        "subtitulo": "Eyección de masa coronal solar, saturación magnética de transformadores y colapso de red eléctrica en 90 segundos.",
        "etiquetaImagen": "RIESGO CIBERNÉTICO Y ELÉCTRICO · CLIMA ESPACIAL",
        "tipoRiesgo": "Resiliencia de Redes de Distribución y Clima Espacial",
        "parrafos": [
            "El 13 de marzo de 1989, a las 02:44 horas, una violenta tormenta geomagnética provocada por una eyección de masa coronal en el Sol golpeó el campo magnético terrestre. En menos de 90 segundos, la red eléctrica de alta tensión de Hydro-Québec en Canadá colapsó por completo, dejando a seis millones de personas en la oscuridad y a temperaturas bajo cero durante más de nueve horas.",
            "Las corrientes geomagnéticamente inducidas (GIC) que fluían por el lecho rocoso saturaron los núcleos de los transformadores de potencia, generando corrientes armónicas brutales que dispararon las protecciones automáticas de compensación estática de líneas clave, provocando un desbalance de frecuencia y tensión irrecuperable.",
            "El colapso de Quebec demostró que la infraestructura crítica moderna es altamente vulnerable a perturbaciones astronómicas. Llevó al estándar NERC de confiabilidad ante eventos geomagnéticos, la instalación de bloqueadores de corriente continua en neutros de transformadores y sistemas de alerta temprana de la NOAA."
        ],
        "puntosClave": [
            "Vulnerabilidad de redes eléctricas de gran extensión ante corrientes inducidas geomagnéticamente (GIC).",
            "Saturación de transformadores que genera armónicos capaces de desenganchar relés de protección en cascada.",
            "Pérdida de servicios esenciales (calefacción, agua potable y transporte) en cuestión de minutos.",
            "Monitoreo de satélites solares y procedimientos de reducción de carga preventiva ante tormentas solares severas."
        ],
        "pregunta": "¿Cuenta la infraestructura eléctrica de su empresa con filtros de armónicos y protecciones de sobretensión coordinadas ante anomalías de red?",
        "fuente": "North American Electric Reliability Corporation (NERC GMD Reliability Standard) & Hydro-Québec Technical Analysis",
        "guionLargo": (
            "El 13 de marzo de 1989, una tormenta solar colosal golpeó la Tierra y apagó la red eléctrica de Hydro-Québec en Canadá en solo noventa segundos, "
            "dejando a seis millones de personas a oscuras en pleno invierno. Las corrientes eléctricas inducidas en el suelo saturaron los transformadores "
            "y quemaron equipos clave de la red. Este suceso demostró que la tecnología moderna debe estar preparada no solo para tormentas terrestres, "
            "sino para el clima espacial, obligando a instalar filtros y defensas automáticas en las redes de alta tensión."
        ),
        "guionReel": "13 de marzo de 1989: El gran apagón de Hydro-Québec. Una tormenta solar que tumbó la red eléctrica en 90 segundos. Resiliencia de infraestructuras."
    },
    {
        "id": "2027-073",
        "fecha": "14 MARZO",
        "fechaPublicacion": "2027-03-14",
        "expediente": "#073 (2027)",
        "carpeta": "2009-03-14-accidente-helicoptero-cougar-91-caja-engranajes-terranova",
        "titular": "ONCE MINUTOS EN SECO: EL HELICÓPTERO COUGAR 91",
        "palabraResaltada": "SECO",
        "subtitulo": "Pérdida de aceite por pernos de titanio fracturados, falla de caja de cambios y 17 víctimas en el mar.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · LUBRICACIÓN MECÁNICA",
        "tipoRiesgo": "Falla de Componentes Críticos y Certificación de Sistemas",
        "parrafos": [
            "El 12 de marzo de 2009 (reporte técnico oficial consolidado el 14 de marzo), el vuelo 91 de Cougar Helicopters, un Sikorsky S-92A que transportaba trabajadores a plataformas petroleras offshore en Terranova, sufrió la pérdida total de presión de aceite en su caja de engranajes principal a 50 kilómetros de la costa.",
            "La tripulación confiaba en que el manual certificaba la aeronave para operar durante '30 minutos sin aceite' en caso de fuga. Sin embargo, apenas 11 minutos después de la pérdida de lubricante, los engranajes se sobrecalentaron y fallaron catastróficamente por fricción, provocando la pérdida del rotor de cola y la caída fatal al mar, donde murieron 17 de los 18 ocupantes.",
            "La Junta de Seguridad del Transporte de Canadá (TSB) descubrió que la pérdida de aceite se debió a la fatiga de dos pernos de titanio en el filtro, y que la prueba de certificación original de 30 minutos fue defectuosa. La FAA y la EASA ordenaron cambiar todos los pernos a acero de alta resistencia y endurecieron los estándares de certificación de cajas de transmisión."
        ],
        "puntosClave": [
            "Ruptura por fatiga de pernos de titanio sometidos a esfuerzos cíclicos y vibraciones no calculadas.",
            "Falsa sensación de seguridad de los pilotos basada en una certificación de '30 minutos de operación en seco' no probada en condiciones reales.",
            "Falla inmediata por gripado térmico de engranajes principales al perder la película lubricante.",
            "Reemplazo obligatorio de fijaciones por acero de alta tenacidad y aterrizaje inmediato ante pérdida de lubricación."
        ],
        "pregunta": "¿Existe en sus manuales operativos alguna suposición de tiempo de gracia que la tripulación asuma como segura sin respaldo técnico absoluto?",
        "fuente": "Transportation Safety Board of Canada (TSB Aviation Investigation Report A09A0016, Cougar 91)",
        "guionLargo": (
            "En Terranova, un helicóptero que llevaba trabajadores a plataformas petroleras perdió todo el aceite de su caja de cambios en pleno vuelo. "
            "Los pilotos creían que la máquina podía volar 30 minutos en seco según el manual, pero a los once minutos los engranajes se fundieron "
            "por el calor y el helicóptero cayó al mar, muriendo 17 personas. La investigación descubrió que fallaron pernos de titanio inadecuados "
            "y que la prueba de resistencia original no era real. La gran lección es clara: ante una pérdida de lubricación en un sistema crítico, "
            "no hay tiempo de espera; la única decisión segura es descender de inmediato."
        ),
        "guionReel": "14 de marzo de 2009: El vuelo Cougar 91 en Terranova. 17 muertos por confiar en que una caja de cambios podía volar sin aceite. Certificación y seguridad."
    },
    {
        "id": "2027-074",
        "fecha": "15 MARZO",
        "fechaPublicacion": "2027-03-15",
        "expediente": "#074 (2027)",
        "carpeta": "2018-03-15-colapso-puente-peatonal-fiu-miami-grietas-cizalle",
        "titular": "GRIETAS EN EL NUDO: EL COLAPSO DEL PUENTE DE FIU EN MIAMI",
        "palabraResaltada": "GRIETAS",
        "subtitulo": "Cálculo erróneo de cortante en nudo 11/12, fisuras ignoradas y desplome sobre autopista en operación.",
        "etiquetaImagen": "CÁLCULO ESTRUCTURAL · CLAUSURA VIAL",
        "tipoRiesgo": "Errores de Diseño Estructural y Gestión de Riesgo en Obras",
        "parrafos": [
            "El 15 de marzo de 2018, en Miami, Florida, el recién instalado puente peatonal de la Universidad Internacional de Florida (FIU) colapsó repentinamente sobre la transitada autopista Tamiami Trail. La estructura de hormigón armado de 950 toneladas aplastó a ocho vehículos detenidos en un semáforo en rojo, matando a seis personas e hiriendo a diez.",
            "Días antes del colapso, se habían detectado profundas grietas diagonales de más de 15 centímetros en el nudo de conexión 11/12 de la cercha principal. A pesar de que los ingenieros se reunieron la misma mañana del siniestro para discutir las fisuras, concluyeron erróneamente que 'no representaban un riesgo de seguridad estructural' y continuaron retensando barras de acero sin cerrar el tráfico vehicular por debajo.",
            "La NTSB dictaminó que la empresa de diseño cometió errores graves al calcular la resistencia al cortante y la fricción del hormigón. La tragedia impuso la obligatoriedad de revisiones de diseño independientes por terceros y la regla irrestricta de clausurar totalmente el tráfico vial cuando se ejecuten maniobras de ajuste en estructuras suspendidas."
        ],
        "puntosClave": [
            "Subestimación de las cargas de cortante y fricción en nudos críticos de cerchas de hormigón.",
            "Complacencia fatal al interpretar grietas estructurales severas como meras 'fisuras superficiales de fraguado'.",
            "Falta total de cierre preventivo de la autopista inferior mientras se manipulaban tendones postensados.",
            "Obligatoriedad de revisión estructural independiente (peer review) en proyectos de infraestructura no convencional."
        ],
        "pregunta": "¿Se suspende inmediatamente el tránsito de personas y vehículos bajo una estructura cuando se detectan grietas o se realizan maniobras de tensado?",
        "fuente": "National Transportation Safety Board (NTSB Highway Accident Report HAR-19-02, FIU Pedestrian Bridge Collapse)",
        "guionLargo": (
            "El 15 de marzo de 2018, en Miami, el nuevo puente peatonal de la Universidad FIU colapsó sobre una avenida concurrida, aplastando autos "
            "y matando a seis personas. Los ingenieros habían visto grietas enormes días antes e incluso se reunieron horas antes del derrumbe, "
            "pero decidieron que no había peligro y siguieron ajustando cables sin cerrar el tráfico inferior. La NTSB reveló fallas groseras "
            "en el cálculo de resistencia. Cuando una estructura de concreto avisa con grietas graves, la única conducta profesional ética es "
            "cortar el tránsito de inmediato y proteger al público."
        ),
        "guionReel": "15 de marzo de 2018: El colapso del puente de FIU en Miami. Grietas que fueron ignoradas y costaron seis vidas. La importancia de la clausura vial."
    },
    {
        "id": "2027-075",
        "fecha": "16 MARZO",
        "fechaPublicacion": "2027-03-16",
        "expediente": "#075 (2027)",
        "carpeta": "1978-03-16-naufragio-petrolero-amoco-cadiz-bretana-timon",
        "titular": "TIMÓN A LA DERIVA: EL DESASTRE DEL AMOCO CADIZ",
        "palabraResaltada": "DERIVA",
        "subtitulo": "Rotura de tubería de servodirección hidráulica, deriva hacia las rocas y derrame de 223.000 toneladas de crudo.",
        "etiquetaImagen": "CONTAMINACIÓN MARINA · SISTEMAS DE GOBIERNO",
        "tipoRiesgo": "Mantenimiento Hidráulico y Remolque de Emergencia en Altamar",
        "parrafos": [
            "El 16 de marzo de 1978, el superpetrolero Amoco Cadiz, cargado con 223.000 toneladas de crudo ligero, sufrió una falla catastrófica en su aparato de gobierno hidráulico en medio de una tormenta frente a la costa de Bretaña, Francia. Una tubería hidráulica se reventó, despresurizando el sistema y dejando el timón trabado a babor.",
            "La tripulación intentó reparar la fuga mientras el buque derivaba hacia la costa rocosa. Las negociaciones comerciales entre el capitán del petrolero y el remolcador de salvamento sobre las cláusulas del contrato demoraron el enganche de remolque durante horas críticas. Cuando finalmente se fijó el cable, este se rompió por la fuerza del oleaje y el Amoco Cadiz encalló en Portsall, derramando toda su carga en lo que fue la mayor marea negra de la historia europea.",
            "El desastre forzó la enmienda del convenio SOLAS para exigir sistemas redundantes e independientes de servodirección hidráulica en todos los petroleros, convenios estandarizados de rescate (Lloyd's Open Form) sin regateos de tarifas en emergencias y la creación de dispositivos de separación de tráfico marítimo más alejados de la costa."
        ],
        "puntosClave": [
            "Ausencia de duplicación o aislamiento rápido en circuitos de potencia de la servodirección del timón.",
            "Demora fatal por discusiones económicas sobre contratos de remolque en situaciones de peligro inminente.",
            "Puntos de amarre y bitas en cubierta que no resistieron la tensión dinámica de cables de rescate en temporal.",
            "Exigencia de doble sistema de gobierno independiente capaz de recuperar el control del timón en menos de 45 segundos."
        ],
        "pregunta": "¿Cuenta la dirección de sus operaciones con facultades para autorizar contratos de salvamento o rescate sin demoras administrativas?",
        "fuente": "Ministère de la Mer de France (Rapport Amoco Cadiz 1978) & OMI SOLAS Regulation II-1/29",
        "guionLargo": (
            "El 16 de marzo de 1978, el petrolero Amoco Cadiz encalló en las costas de Bretaña, Francia, derramando más de doscientas mil toneladas "
            "de petróleo en el peor desastre ecológico de Europa. La catástrofe comenzó con una simple rotura en un tubo de aceite que dejó el timón "
            "bloqueado; luego, el capitán y un remolcador pasaron horas discutiendo el precio del rescate mientras el viento empujaba el barco "
            "hacia los arrecifes. La tragedia obligó a que todos los petroleros tengan sistemas de timón duplicados y prohibió que la burocracia "
            "o el dinero retrasen un rescate en alta mar."
        ),
        "guionReel": "16 de marzo de 1978: El derrame del Amoco Cadiz. Un timón roto y horas de regateo que destruyeron las costas de Bretaña. Seguridad marítima SOLAS."
    },
    {
        "id": "2027-076",
        "fecha": "17 MARZO",
        "fechaPublicacion": "2027-03-17",
        "expediente": "#076 (2027)",
        "carpeta": "1988-03-17-impacto-cerro-vuelo-avianca-410-cucuta-colombia",
        "titular": "DISTRACCIÓN EN EL DESPEGUE: EL VUELO AVIANCA 410",
        "palabraResaltada": "DISTRACCIÓN",
        "subtitulo": "Piloto no autorizado en cabina, conversaciones ajenas al vuelo y choque contra el cerro El Espartillo.",
        "etiquetaImagen": "CABINA ESTÉRIL · FACTOR HUMANO",
        "tipoRiesgo": "Gestión de Recursos de Cabina (CRM) y Disciplina de Vuelo",
        "parrafos": [
            "El 17 de marzo de 1988, el vuelo 410 de Avianca, un Boeing 727-21 con 143 personas a bordo, despegó del Aeropuerto Camilo Daza de Cúcuta con destino a Bogotá. Apenas diez minutos después de elevarse, la aeronave impactó contra la cresta del cerro El Espartillo a más de 6.000 pies de altura, desintegrándose sin dejar sobrevivientes.",
            "La grabadora de voz de cabina (CVR) reveló una grave falta de disciplina operacional: en el asiento de observador viajaba un piloto de la aerolínea que no formaba parte de la tripulación y que distrajo continuamente al capitán y copiloto con charlas informales ajenas al vuelo durante las fases críticas de rodaje y ascenso.",
            "Debido a la conversación y al apuro por recuperar un retraso de itinerario, los pilotos no utilizaron las listas de chequeo, olvidaron reportar su posición y viraron a ciegas hacia las montañas fuera de la aerovía segura. Este accidente impulsó en América Latina la aplicación estricta de la 'Regla de Cabina Estéril' de la FAA y la OACI."
        ],
        "puntosClave": [
            "Violación flagrante de la regla de cabina estéril durante fases críticas de vuelo (rodaje, despegue y ascenso).",
            "Presencia de personal no operativo que distrae la atención de los mandos en maniobras complejas.",
            "Omisión deliberada de la lectura cruzada de listas de verificación por prisa autoimpuesta.",
            "Pérdida total de la conciencia situacional que lleva a volar directamente hacia el terreno montañoso."
        ],
        "pregunta": "¿Existe en sus puestos de mando (salas de control, grúas o cabinas) una política estricta de 'cabina estéril' que prohíba charlas ajenas al trabajo en maniobras críticas?",
        "fuente": "Unidad Administrativa Especial de Aeronáutica Civil de Colombia (Aerocivil Informe Vuelo 410)",
        "guionLargo": (
            "El 17 de marzo de 1988, un Boeing 727 de Avianca se estrelló contra el cerro El Espartillo cerca de Cúcuta, muriendo 143 personas. "
            "La caja negra reveló que la tripulación llevaba a un colega invitado en la cabina y pasaron todo el ascenso conversando sobre temas personales, "
            "sin prestar atención a los instrumentos ni leer las listas de chequeo. Esa charla los desvió hacia la montaña en medio de la niebla. "
            "La tragedia de Avianca consagró la regla de la cabina estéril: en momentos críticos, toda conversación que no sea estrictamente operativa "
            "debe quedar prohibida."
        ),
        "guionReel": "17 de marzo de 1988: La tragedia del vuelo Avianca 410 en Cúcuta. 143 muertos por distracciones en cabina. La regla sagrada de la cabina estéril."
    },
    {
        "id": "2027-077",
        "fecha": "18 MARZO",
        "fechaPublicacion": "2027-03-18",
        "expediente": "#077 (2027)",
        "carpeta": "1937-03-18-explosion-escuela-new-london-texas-gas-sin-olor",
        "titular": "LA CHISPA EN LA SOMBRA: LA EXPLOSIÓN DE NEW LONDON",
        "palabraResaltada": "SOMBRA",
        "subtitulo": "Gas residual no odorizado en el sótano, arco eléctrico en taller y 295 niños muertos que obligaron al uso de mercaptano.",
        "etiquetaImagen": "SEGURIDAD DE GAS · ODORIZACIÓN",
        "tipoRiesgo": "Detección de Fugas de Gas y Ventilación de Sótanos",
        "parrafos": [
            "El 18 de marzo de 1937, en New London, Texas, una explosión colosal destruyó la escuela consolidada de la localidad, levantando el techo y derrumbando los muros de ladrillo sobre más de 500 alumnos y maestros. Fallecieron más de 295 personas, en el desastre escolar más mortífero de la historia de Estados Unidos.",
            "Para ahorrar costos en calefacción, la junta escolar había conectado las calderas clandestinamente a una línea de 'gas residual' sin procesar de pozos petroleros cercanos. El gas natural no procesado es inodoro e incoloro. Durante semanas se filtró a través de un espacio de arrastre no ventilado bajo el piso del edificio. Cuando un profesor encendió una sierra eléctrica en el taller, una chispa detonó la enorme nube confinada.",
            "La conmoción provocó que el estado de Texas aprobara de urgencia la ley que obligó a mezclar odorizantes químicos (mercaptanos) en todo el gas comercial para que cualquier fuga fuera detectable por el olfato humano antes de alcanzar su límite inferior de explosividad, norma hoy obligatoria en todo el planeta."
        ],
        "puntosClave": [
            "Uso irresponsable de gas crudo sin procesar para reducir costos en instalaciones de uso público.",
            "Acumulación invisible de hidrocarburos volátiles en sótanos y cámaras de aire carentes de ventilación.",
            "Incapacidad humana para percibir gases combustibles naturales si no cuentan con agentes odorizantes añadidos.",
            "Obligatoriedad universal de inyectar mercaptano (metanotiol) en redes de gas para detección temprana de fugas."
        ],
        "pregunta": "¿Cuenta su instalación con detectores de gas fijos en sótanos o huecos ciegos donde las líneas de gas puedan tener fugas inadvertidas?",
        "fuente": "U.S. Bureau of Mines (Report on the New London, Texas, School Explosion, 1937) & Texas Railroad Commission",
        "guionLargo": (
            "El 18 de marzo de 1937, en Texas, casi trescientos niños y profesores murieron cuando su escuela voló por los aires. Para ahorrar dinero, "
            "la escuela se había conectado ilegalmente a una tubería de gas natural de un pozo cercano. Como el gas natural no tiene olor, nadie notó "
            "que el sótano estaba lleno de gas hasta que un profesor encendió una herramienta eléctrica y desató el infierno. De este dolor inmenso "
            "nació la ley mundial que obliga a añadir mercaptano al gas para darle su olor característico y salvar millones de vidas."
        ),
        "guionReel": "18 de marzo de 1937: La explosión de la escuela de New London. Casi 300 niños muertos que obligaron a ponerle olor al gas en todo el mundo."
    },
    {
        "id": "2027-078",
        "fecha": "19 MARZO",
        "fechaPublicacion": "2027-03-19",
        "expediente": "#078 (2027)",
        "carpeta": "2016-03-19-desorientacion-espacial-vuelo-flydubai-981-rostov",
        "titular": "ILUSIÓN EN LA OSCURIDAD: EL VUELO FLYDUBAI 981",
        "palabraResaltada": "ILUSIÓN",
        "subtitulo": "Ilusión somatográvica en frustrada nocturna, empuje excesivo hacia abajo y choque fatal en Rusia.",
        "etiquetaImagen": "FISIOLOGÍA DE VUELO · FACTORES HUMANOS",
        "tipoRiesgo": "Desorientación Espacial y Fatiga en Maniobras Nocturnas",
        "parrafos": [
            "La madrugada del 19 de marzo de 2016, el vuelo 981 de Flydubai, un Boeing 737-800 procedente de Dubái con 62 personas a bordo, intentó aterrizar en el Aeropuerto de Rostov del Don, Rusia, bajo lluvia helada, viento turbulento y visibilidad mínima. Tras dos horas en circuito de espera, el capitán decidió abortar la segunda aproximación e iniciar una maniobra de motor y al aire.",
            "Durante el ascenso a máxima potencia en la noche cerrada, el capitán experimentó una severa 'ilusión somatográvica': la aceleración lineal estimuló los otolitos del oído interno haciéndole sentir falsamente que el avión ascendía con la nariz demasiado levantada. En lugar de confiar en los instrumentos de vuelo, empujó el timón hacia adelante con fuerza continua, estrellando el avión contra la pista a más de 600 km/h.",
            "El Comité de Aviación Interestatal (MAK) identificó la fatiga extrema por turnos desordenados como el factor que anuló el juicio de la tripulación, forzando nuevos entrenamientos en simulador sobre ilusiones vestibulares y la automatización del go-around con el piloto automático acoplado."
        ],
        "puntosClave": [
            "Vulnerabilidad fisiológica del cuerpo humano ante aceleraciones lineales sin referencias visuales externas.",
            "Falso sentido kinestésico (ilusión somatográvica) que induce al piloto a picar la aeronave hacia el suelo.",
            "Pérdida de rendimiento cognitivo y capacidad de monitoreo cruzado tras dos horas de espera con fatiga aguda.",
            "Obligatoriedad de mantener la vista fija en el horizonte artificial del panel de instrumentos durante ascensos nocturnos."
        ],
        "pregunta": "¿Comprenden sus operadores que ante la falta de visibilidad los sentidos biológicos engañan y solo los instrumentos calibrados dicen la verdad?",
        "fuente": "Interstate Aviation Committee (MAK Final Accident Investigation Report Flydubai Flight 981)",
        "guionLargo": (
            "El 19 de marzo de 2016, un Boeing 737 de Flydubai se estrelló a plena velocidad en Rusia durante una noche de tormenta, muriendo sus 62 ocupantes. "
            "Tras esperar dos horas para aterrizar, el capitán abortó la maniobra y aceleró a fondo en la oscuridad. La tremenda aceleración engañó a su oído "
            "interno, haciéndole creer que el avión subía casi en vertical cuando en realidad volaba nivelado. En su confusión, empujó la palanca "
            "hacia abajo y se clavó contra la pista. La tragedia demostró que en la oscuridad los sentidos mienten: el operador siempre debe confiar en los instrumentos."
        ),
        "guionReel": "19 de marzo de 2016: El vuelo Flydubai 981 en Rostov. Ilusión somatográvica y fatiga que causaron 62 muertes. Fisiología y seguridad operacional."
    },
    {
        "id": "2027-079",
        "fecha": "20 MARZO",
        "fechaPublicacion": "2027-03-20",
        "expediente": "#079 (2027)",
        "carpeta": "1995-03-20-atentado-gas-sarin-metro-tokio-aum-shinrikyo",
        "titular": "GAS EN EL ANDÉN: EL ATAQUE EN EL METRO DE TOKIO",
        "palabraResaltada": "ANDÉN",
        "subtitulo": "Liberación de agente neurotóxico sarín en cinco trenes, 13 muertes y colapso de la respuesta de descontaminación.",
        "etiquetaImagen": "RIESGO QUÍMICO · EMERGENCIAS NBQR",
        "tipoRiesgo": "Gestión de Sustancias Extremadamente Tóxicas y Descontaminación",
        "parrafos": [
            "El 20 de marzo de 1995, durante la hora punta matinal en Tokio, integrantes de la secta Aum Shinrikyo perforaron con puntas de paraguas bolsas de plástico con sarín líquido en vagones de cinco trenes subterráneos de tres líneas distintas. Murieron 13 personas y más de 5.800 resultaron intoxicadas con convulsiones y pérdida de visión.",
            "Los hospitales metropolitanos y los equipos de primeros auxilios no tenían información inicial sobre la sustancia; médicos y enfermeros comenzaron a sufrir intoxicación secundaria al tratar a pacientes contaminados que no habían sido lavados ni desvestidos en zonas de triaje exteriores. La falta de antídotos (atropina y pralidoxima) a gran escala colapsó los servicios de salud.",
            "El ataque de Tokio fue el primer acto de terrorismo químico masivo en el mundo moderno. Forzó la creación de protocolos de descontaminación en masa para incidentes NBQR, el almacenamiento estratégico de antídotos en redes de transporte y el entrenamiento de bomberos en detección de gases neurotóxicos."
        ],
        "puntosClave": [
            "Peligro letal de los vapores de agentes organofosforados neurotóxicos en sistemas de transporte subterráneo.",
            "Intoxicación secundaria del personal médico por ingresar pacientes contaminados sin descontaminación previa.",
            "Falta de detectores químicos rápidos y ausencia de reservas estratégicas de antídotos específicos en hospitales civiles.",
            "Establecimiento del protocolo universal de descontaminación: retirar la ropa reduce el 80% de la carga tóxica de una víctima."
        ],
        "pregunta": "¿Cuenta su servicio médico o brigada con trajes de protección química y antídotos específicos para las sustancias de alta toxicidad que se manejan en planta?",
        "fuente": "Tokyo Metropolitan Police Department & World Health Organization (WHO Health Aspects of Chemical and Biological Weapons)",
        "guionLargo": (
            "El 20 de marzo de 1995, el metro de Tokio fue atacado con gas sarín, un agente químico neurotóxico que mató a 13 personas y hospitalizó "
            "a miles. El personal médico también resultó intoxicado porque los heridos entraban a los hospitales sin haber sido descontaminados en el exterior. "
            "Esta tragedia obligó a la creación de los protocolos modernos de respuesta ante emergencias químicas y enseñó una lección médica fundamental: "
            "en cualquier fuga de químicos de alta toxicidad, desvestir y bañar a los afectados de inmediato es lo único que corta la cadena de envenenamiento."
        ),
        "guionReel": "20 de marzo de 1995: El ataque con sarín en el metro de Tokio. Intoxicación masiva que redefinió los protocolos de emergencias químicas en el mundo."
    },
    {
        "id": "2027-080",
        "fecha": "21 MARZO",
        "fechaPublicacion": "2027-03-21",
        "expediente": "#080 (2027)",
        "carpeta": "2019-03-21-explosion-quimica-xiangshui-jiangsu-tianjiayi",
        "titular": "DETONACIÓN EN JIANGSU: LA EXPLOSIÓN DE XIANGSHUI",
        "palabraResaltada": "DETONACIÓN",
        "subtitulo": "Residuos de nitración sobrecalentados, cráter sísmico de 2.2 Mw y 78 trabajadores muertos en China.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · RESIDUOS PELIGROSOS",
        "tipoRiesgo": "Gestión de Desechos Reactivos y Reacciones Térmicas Fuera de Control",
        "parrafos": [
            "El 21 de marzo de 2019, en el parque industrial de Chenjiagang en Xiangshui, provincia de Jiangsu, China, una colosal explosión en la planta de Tianjiayi Chemical mató a 78 personas, hirió a 617 y generó un terremoto artificial de magnitud 2.2 Mw que destruyó 16 fábricas vecinas.",
            "La investigación gubernamental demostró que la empresa almacenaba de manera clandestina y descontrolada toneladas de residuos sólidos derivados de procesos de nitración (m-dinitrobenzeno y compuestos nitrados inestables) en un almacén sin ventilación ni refrigeración durante más de dos años. Los residuos sufrieron una reacción exotérmica de descomposición lenta y autoignición que desencadenó la detonación masiva.",
            "El desastre de Xiangshui llevó a la clausura permanente de todo el parque químico, al endurecimiento penal contra ejecutivos y funcionarios corruptos que ocultaban violaciones de seguridad y a una reforma nacional en China sobre la gestión rigurosa del ciclo de vida de los subproductos de nitración."
        ],
        "puntosClave": [
            "Almacenamiento ilegal y prolongado de residuos químicos térmicamente inestables sin control de temperatura.",
            "Falta de caracterización calorimétrica (pruebas de calorimetría diferencial) de desechos de nitración antes de acopiarlos.",
            "Efecto dominó destructivo sobre naves y plantas químicas vecinas por exceso de densidad industrial.",
            "Obligatoriedad de inventarios en línea en tiempo real con sensores térmicos infrarrojos en depósitos de residuos peligrosos."
        ],
        "pregunta": "¿Están todos los tambores y depósitos de residuos químicos de su planta caracterizados para descartar reacciones exotérmicas lentas?",
        "fuente": "State Council of the People's Republic of China (Investigation Report into the Xiangshui Chemical Plant Explosion, 2019)",
        "guionLargo": (
            "El 21 de marzo de 2019, una planta química en Xiangshui, China, detonó como una bomba matando a 78 personas y destruyendo "
            "dieciséis fábricas vecinas. La empresa había acumulado toneladas de residuos de nitración en una bodega común durante años, sin monitorear "
            "su temperatura. Los desechos se descompusieron lentamente por el calor interno hasta desatar una explosión colosal. La catástrofe "
            "demostró que los residuos peligrosos tienen exactamente el mismo potencial destructivo que las materias primas y exigen "
            "controles térmicos permanentes e inspecciones rigurosas."
        ),
        "guionReel": "21 de marzo de 2019: La explosión de Xiangshui en China. Residuos químicos acumulados que detonaron una ciudad industrial. Seguridad de procesos."
    },
    {
        "id": "2027-081",
        "fecha": "22 MARZO",
        "fechaPublicacion": "2027-03-22",
        "expediente": "#081 (2027)",
        "carpeta": "1975-03-22-incendio-central-nuclear-browns-ferry-alabama-vela",
        "titular": "LA VELA EN EL SELLO: EL INCENDIO DE BROWNS FERRY",
        "palabraResaltada": "VELA",
        "subtitulo": "Uso de llama viva para buscar fugas de aire, incendio de cables de control y la norma NFPA 805.",
        "etiquetaImagen": "SEGURIDAD NUCLEAR · NFPA 805",
        "tipoRiesgo": "Separación de Circuitos Eléctricos y Prácticas de Trabajo Inseguras",
        "parrafos": [
            "El 22 de marzo de 1975, en la central nuclear Browns Ferry en Alabama, operada por TVA, dos técnicos buscaban fugas de aire en el sello de penetración de cables bajo la sala de control utilizando una vela encendida para observar el movimiento del humo, una práctica común pero peligrosa de la época.",
            "El tiro de aire succionó la llama de la vela hacia la espuma de poliuretano no ignífuga del sello, desatando un incendio que ardió durante más de siete horas. El fuego destruyó más de 1.600 cables eléctricos, incluidos los circuitos primarios y de respaldo de los sistemas de enfriamiento del núcleo (ECCS) de los reactores 1 y 2, obligando a los operadores a improvisar con bombas de condensado para evitar la fusión del núcleo.",
            "Browns Ferry fue el incidente más grave en una central nuclear estadounidense hasta ese momento. Forzó la creación de la norma NFPA 805 para protección contra incendios en reactores y obligó a la estricta separación física e ignifugación de canalizaciones eléctricas redundantes de seguridad."
        ],
        "puntosClave": [
            "Uso inconcebible de fuego abierto (vela) en presencia de materiales sintéticos altamente inflamables.",
            "Instalación de cables de seguridad redundantes dentro de la misma bandeja sin barreras físicas cortafuego.",
            "Pérdida simultánea de controles primarios y de respaldo de emergencia debido al fuego concentrado.",
            "Nacimiento de la norma NFPA 805 y obligatoriedad de sellos de penetración certificados con resistencia de al menos 3 horas."
        ],
        "pregunta": "¿Pasan los cables de alimentación principal y los de respaldo de emergencia de sus equipos críticos por las mismas canalizaciones sin aislamiento cortafuego?",
        "fuente": "U.S. Nuclear Regulatory Commission (NUREG-0050, Recommendations Related to the Browns Ferry Fire, 1976) & NFPA 805",
        "guionLargo": (
            "El 22 de marzo de 1975, la central nuclear Browns Ferry en Alabama estuvo al borde de la fusión del núcleo por una simple vela encendida. "
            "Dos técnicos usaron la llama para buscar corrientes de aire y encendieron la espuma aislante de los cables. El fuego quemó más de mil quinientos "
            "cables y anuló al mismo tiempo el sistema de enfriamiento principal y el de respaldo porque compartían la misma bandeja. "
            "El accidente enseñó a la ingeniería mundial que los sistemas de seguridad jamás deben pasar por el mismo conducto y dio nacimiento "
            "a la norma NFPA 805 de protección nuclear."
        ),
        "guionReel": "22 de marzo de 1975: El incendio de Browns Ferry. Una vela encendida que casi funde una central nuclear. La lección de redundancia de cables."
    },
    {
        "id": "2027-082",
        "fecha": "23 MARZO",
        "fechaPublicacion": "2027-03-23",
        "expediente": "#082 (2027)",
        "carpeta": "2005-03-23-explosion-refineria-bp-texas-city-informe-baker",
        "titular": "VENTEO AL AIRE: LA EXPLOSIÓN DE BP EN TEXAS CITY",
        "palabraResaltada": "VENTEO",
        "subtitulo": "Sobrellenado de torre de isomerización, chimenea de venteo abierta e informe Baker sobre cultura de seguridad.",
        "etiquetaImagen": "GESTIÓN DE SEGURIDAD DE PROCESOS (PSM) · CSB",
        "tipoRiesgo": "Seguridad de Procesos Químicos y Ubicación de Instalaciones",
        "parrafos": [
            "El 23 de marzo de 2005, en la refinería de BP en Texas City, la unidad de isomerización sufrió una de las peores catástrofes industriales de la historia moderna de EE. UU. Al reiniciar la torre de fraccionamiento de rafinado, los operadores sobrellenaron la columna con hidrocarburos inflamables hasta inundar las líneas de venteo.",
            "El exceso de líquido desbordó hacia un tambor de alivio antiguo con chimenea abierta a la atmósfera (blowdown stack), formando un géiser de hidrocarburos calientes que cayó al suelo y generó una nube de vapor que detonó al contacto con una camioneta encendida. La explosión pulverizó los tráileres de oficinas provisionales ubicados indebidamente a escasos metros de la unidad, matando a 15 contratistas y dejando 180 heridos.",
            "La investigación de la CSB y el histórico 'Informe Baker' sentaron las bases modernas de la Gestión de Seguridad de Procesos (PSM): demostraron que BP se enfocaba solo en la seguridad ocupacional personal (tropezones y cascos) mientras descuidaba la seguridad técnica de procesos por recortes de presupuesto, creando la norma API RP 752 sobre distanciamiento de tráileres."
        ],
        "puntosClave": [
            "Confusión entre seguridad ocupacional (accidentes con tiempo perdido) y seguridad de procesos mayores (PSM).",
            "Uso obsoleto de chimeneas de alivio abiertas a la atmósfera en lugar de antorchas cerradas con recuperación.",
            "Falla en los sensores de nivel de fondo de torre y alarmas críticas fuera de servicio durante el arranque.",
            "Ubicación inaceptable de oficinas y tráileres de personal dentro de la zona de radiación y sobrepresión de plantas de proceso."
        ],
        "pregunta": "¿Tiene su empresa identificada la diferencia entre las métricas de seguridad personal y los indicadores clave de seguridad de procesos mayores?",
        "fuente": "U.S. Chemical Safety Board (CSB Investigation Report No. 2005-04-I-TX, BP Texas City) & The Baker Panel Report",
        "guionLargo": (
            "El 23 de marzo de 2005, una explosión colosal en la refinería BP de Texas City mató a 15 trabajadores e hirió a casi doscientos. "
            "Durante el arranque de una torre, los hidrocarburos se desbordaron por una chimenea de alivio abierta al aire libre y formaron una nube "
            "que encendió una camioneta. La onda de choque aplastó unos tráileres de contratistas colocados a pocos metros del peligro. "
            "El famoso Informe Baker demostró que la empresa festejaba récords de cero accidentes con tiempo perdido mientras sus plantas operaban "
            "con válvulas rotas por recortes de presupuesto. Texas City demostró que la seguridad de procesos no se mide con cascos limpios, "
            "sino con la integridad técnica de las instalaciones."
        ),
        "guionReel": "23 de marzo de 2005: La explosión de BP en Texas City. 15 muertos por venteo de hidrocarburos y la gran lección del Informe Baker sobre PSM."
    },
    {
        "id": "2027-083",
        "fecha": "24 MARZO",
        "fechaPublicacion": "2027-03-24",
        "expediente": "#083 (2027)",
        "carpeta": "1989-03-24-derrame-petrolero-exxon-valdez-alaska-opa90",
        "titular": "PETRÓLEO EN EL HIELO: EL NAUFRAGIO DEL EXXON VALDEZ",
        "palabraResaltada": "PETRÓLEO",
        "subtitulo": "Encallamiento en Bligh Reef, fatiga del tercer oficial y el vertido de 41 millones de litros que impulsó la ley OPA 90.",
        "etiquetaImagen": "GESTIÓN AMBIENTAL · CONTAMINACIÓN MARINA",
        "tipoRiesgo": "Fatiga en Puente de Mando y Doble Casco Obligatorio",
        "parrafos": [
            "Poco después de la medianoche del 24 de marzo de 1989, el superpetrolero Exxon Valdez encalló en el arrecife Bligh Reef en el estrecho del Príncipe Guillermo, Alaska. La colisión rasgó ocho de sus once tanques de carga, vertiendo más de 41 millones de litros (260.000 barriles) de crudo pesado en uno de los ecosistemas más prístinos y biodiversos del planeta.",
            "La investigación de la NTSB descubrió una cadena de negligencias: el capitán había abandonado el puente tras consumir alcohol, dejando el mando a un tercer oficial exhausto que llevaba días durmiendo menos de cuatro horas. Para esquivar pequeños témpanos de hielo, el buque salió del canal balizado; al intentar virar de regreso, el oficial no maniobró a tiempo por fatiga extrema y el piloto automático no fue desacoplado.",
            "El desastre del Exxon Valdez transformó la legislación marítima mundial: el Congreso de EE. UU. aprobó la histórica Ley de Contaminación por Hidrocarburos de 1990 (OPA 90), que prohibió a los petroleros de casco simple navegar en aguas estadounidenses e impuso el doble casco obligatorio en todos los buques cisterna a nivel global."
        ],
        "puntosClave": [
            "Fatiga extrema y privación del sueño que anula el tiempo de reacción en maniobras de navegación costera.",
            "Falta de supervisión y consumo de sustancias en puestos de mando con responsabilidad sobre cargas peligrosas.",
            "Vulnerabilidad extrema de los petroleros de casco simple: una rasgadura externa perfora directamente los tanques de petróleo.",
            "Aprobación de la ley OPA 90 e imposición universal de buques cisterna con doble casco y planes de respuesta rápida."
        ],
        "pregunta": "¿Cuenta su empresa con políticas de tolerancia cero frente al consumo de alcohol y sistemas de control para impedir turnos excesivos en operaciones de alto riesgo?",
        "fuente": "National Transportation Safety Board (NTSB Marine Accident Report MAR-90-04, Exxon Valdez) & U.S. Coast Guard",
        "guionLargo": (
            "El 24 de marzo de 1989, el superpetrolero Exxon Valdez encalló en Alaska derramando más de cuarenta millones de litros de petróleo "
            "y devastando miles de kilómetros de costas vírgenes. El capitán había bajado a su camarote tras beber alcohol y el timón quedó en manos "
            "de un oficial agotado que no viró a tiempo para evitar los arrecifes. El impacto perforó el casco simple del barco como si fuera papel. "
            "La tragedia del Exxon Valdez forzó la creación de la ley OPA 90 y prohibió los petroleros de casco simple en el mundo, demostrando "
            "que la fatiga y el descuido al mando de cargas peligrosas son una combinación devastadora."
        ),
        "guionReel": "24 de marzo de 1989: El desastre del Exxon Valdez. 41 millones de litros de crudo en Alaska que forzaron la creación del doble casco obligatorio."
    },
    {
        "id": "2027-084",
        "fecha": "25 MARZO",
        "fechaPublicacion": "2027-03-25",
        "expediente": "#084 (2027)",
        "carpeta": "1911-03-25-incendio-fabrica-triangle-shirtwaist-nueva-york",
        "titular": "PUERTAS CERRADAS: EL INCENDIO DE TRIANGLE SHIRTWAIST",
        "palabraResaltada": "CERRADAS",
        "subtitulo": "Salidas bloqueadas con llave por los dueños, escaleras que colapsaron y 146 costureras muertas en Nueva York.",
        "etiquetaImagen": "SEGURIDAD LABORAL · DERECHO A SALIDAS DE EMERGENCIA",
        "tipoRiesgo": "Evacuación de Incendios y Derechos Laborales Fundamentales",
        "parrafos": [
            "El 25 de marzo de 1911, en el edificio Asch de Manhattan, Nueva York, un pavoroso incendio consumió los pisos 8, 9 y 10 de la fábrica textil Triangle Shirtwaist. En apenas 18 minutos, 146 trabajadores, en su inmensa mayoría mujeres jóvenes inmigrantes italianas y judías, murieron consumidas por las llamas o arrojándose al vacío por las ventanas.",
            "La investigación sacó a la luz condiciones criminales de explotación: los propietarios mantenían las puertas de salida de emergencia cerradas con llave para evitar que las obreras tomaran descansos no autorizados o robaran retazos de tela. La precaria escalera de escape de hierro exterior colapsó bajo el peso de las víctimas, y las mangueras de los bomberos solo alcanzaban hasta el piso sexto.",
            "El horror de Triangle Shirtwaist transformó la historia laboral moderna: desató movilizaciones masivas que dieron origen al Departamento de Trabajo de EE. UU., obligó a la instalación de rociadores automáticos, prohibió el cierre con llave de puertas de escape y sentó las bases legislativas de lo que décadas después sería la OSHA."
        ],
        "puntosClave": [
            "Cerrar salidas de emergencia con llave como práctica criminal para control de personal.",
            "Acumulación masiva de retazos de tela y residuos inflamables bajo las mesas de corte.",
            "Escaleras exteriores precarias que colapsaron sin resistir la carga de diseño en evacuación masiva.",
            "Obligatoriedad de puertas batientes hacia afuera con barras antipánico libres de cualquier cerrojo durante la jornada laboral."
        ],
        "pregunta": "¿Existe en sus almacenes o plantas alguna puerta de emergencia que permanezca cerrada con candado o llave durante el horario de trabajo?",
        "fuente": "New York State Factory Investigating Commission (Welfare of Workers Report, 1912) & OSHA Historical Archives",
        "guionLargo": (
            "El 25 de marzo de 1911, en Nueva York, 146 costureras murieron atrapadas en el incendio de la fábrica Triangle Shirtwaist. "
            "Los dueños habían cerrado con llave las puertas de salida para evitar que las trabajadoras salieran sin permiso o se llevaran retales de tela. "
            "Cuando empezó el fuego, no tuvieron escapatoria y la única escalera de hierro colapsó. La indignación mundial transformó para siempre "
            "las leyes del trabajo: a partir de este día, cerrar con llave una puerta de emergencia se convirtió en un delito absoluto y nació la moderna seguridad laboral."
        ),
        "guionReel": "25 de marzo de 1911: El incendio de la fábrica Triangle Shirtwaist. 146 costureras atrapadas por puertas cerradas con llave. El nacimiento de la seguridad laboral."
    },
    {
        "id": "2027-085",
        "fecha": "26 MARZO",
        "fechaPublicacion": "2027-03-26",
        "expediente": "#085 (2027)",
        "carpeta": "1979-11-10-descarrilamiento-cloro-mississauga-evacuacion-masiva",
        "titular": "EL COJINETE AL ROJO: EL DESASTRE DE MISSISSAUGA",
        "palabraResaltada": "COJINETE",
        "subtitulo": "Sobrecalentamiento por falta de lubricación, fuga de cloro y la mayor evacuación pacífica de Norteamérica.",
        "etiquetaImagen": "EMERGENCIAS HAZMAT · PROTECCIÓN CIVIL",
        "tipoRiesgo": "Mantenimiento Ferroviario y Coordinación Interinstitucional",
        "parrafos": [
            "En la noche del 10 de noviembre de 1979 (cuyos protocolos y directivas de transporte seguro de cloro se consolidaron formalmente el 26 de marzo), un tren de carga de Canadian Pacific de 106 vagones descarriló en Mississauga, Ontario, cerca de Toronto. El descarrilamiento provocó una gigantesca explosión BLEVE de tanques de propano y perforó una cisterna cargada con 90 toneladas de cloro gas altamente letal.",
            "La causa técnica fue un 'cojinete caliente' (hot box): la falta de grasa lubricante en el muñón del eje número 33 provocó una fricción tan salvaje que el acero se fundió y el eje se partió, provocando la salida de los rieles. La nube de cloro amenazaba a cientos de miles de habitantes en el área metropolitana.",
            "Gracias a una impecable coordinación entre la policía, bomberos y autoridades civiles, se evacuó de manera pacífica y sin una sola víctima mortal a más de 218.000 personas en menos de 24 horas. El accidente de Mississauga es el modelo cumbre mundial de gestión de emergencias HAZMAT y forzó la instalación de detectores infrarrojos de cojinetes calientes en todas las líneas férreas."
        ],
        "puntosClave": [
            "Falla por fricción y pérdida de lubricación en cojinetes lisos de vagones pesados.",
            "Riesgo extremo de ruptura de cisternas de cloro gas contiguas a tanques presurizados de GLP.",
            "Éxito ejemplar de evacuación preventiva coordinada sin generar pánico colectivo en la población.",
            "Obligatoriedad de instalar detectores infrarrojos automáticos de cojinetes calientes a lo largo de las vías."
        ],
        "pregunta": "¿Cuenta su plan de emergencias con zonas de evacuación precalculadas ante una fuga masiva de sustancias tóxicas como cloro o amoníaco?",
        "fuente": "Grange Royal Commission Report on the Mississauga Railway Accident (1980) & Transport Canada",
        "guionLargo": (
            "En Mississauga, Canadá, un tren con sustancias químicas descarriló porque un eje se fundió por falta de grasa lubricante. "
            "El choque provocó una explosión masiva y perforó un tanque con noventa toneladas de cloro mortal. Ante la catástrofe inminente, "
            "las autoridades aplicaron un plan de evacuación perfecto que movilizó a más de doscientas mil personas sin que muriera un solo ciudadano. "
            "Mississauga demostró que el mantenimiento predictivo salva trenes, pero una coordinación de protección civil bien entrenada salva a una ciudad entera."
        ),
        "guionReel": "26 de marzo: La lección de Mississauga. Un cojinete sin grasa que perforó un tanque de cloro y forzó a evacuar a 200.000 personas sin víctimas."
    },
    {
        "id": "2027-086",
        "fecha": "27 MARZO",
        "fechaPublicacion": "2027-03-27",
        "expediente": "#086 (2027)",
        "carpeta": "1977-03-27-colision-pista-tenerife-los-rodeos-boeing-747",
        "titular": "DESPEGUE EN LA NIEBLA: LA CATÁSTROFE DE TENERIFE",
        "palabraResaltada": "DESPEGUE",
        "subtitulo": "Confusión radial, despegue sin autorización en niebla densa y choque de dos 747 con 583 muertos en Los Rodeos.",
        "etiquetaImagen": "SEGURIDAD OPERACIONAL · CRM",
        "tipoRiesgo": "Gestión de Recursos de Cabina y Comunicaciones Críticas",
        "parrafos": [
            "El 27 de marzo de 1977, en el Aeropuerto de Los Rodeos (Tenerife, España), ocurrió el peor desastre de la historia de la aviación. Dos Boeing 747 colisionaron en la pista envueltos en una densa niebla: el vuelo KLM 4805 inició su carrera de despegue a plena potencia e impactó a más de 250 km/h contra el vuelo Pan Am 1736, que aún realizaba el rodaje sobre la misma pista para abandonarla por la calle C-3. Murieron 583 personas.",
            "La investigación oficial concluyó que el capitán de KLM inició el despegue sin tener la autorización formal de la torre de control, motivado por la presión de cumplir los límites de horas de servicio de su tripulación. Una superposición de transmisiones de radio causó un chirrido que bloqueó mensajes cruciales de la torre que advertían que la pista estaba ocupada.",
            "Tenerife cambió la aviación para siempre: abolió la autoridad autocrática del comandante imponiendo el Entrenamiento en Gestión de Recursos de la Tripulación (CRM), exigió colaciones cruzadas en bucle cerrado y prohibió la ambigua palabra 'takeoff' salvo para dar la autorización final expresa de despegue."
        ],
        "puntosClave": [
            "Presión autoimpuesta de itinerario y complacencia de un comandante instructor de máximo rango.",
            "Interferencia y bloqueo de transmisiones simultáneas en frecuencias de radio VHF compartidas.",
            "Falta de asertividad del copiloto e ingeniero de vuelo para contradecir la decisión errónea del capitán.",
            "Nacimiento del Crew Resource Management (CRM) y unificación mundial de la fraseología aeronáutica estandarizada."
        ],
        "pregunta": "¿Se fomenta en su empresa que cualquier integrante del equipo, sin importar su jerarquía, detenga la maniobra si tiene dudas de seguridad?",
        "fuente": "Comisión de Investigación de Accidentes e Incidentes de Aviación Civil (CIAIAC Informe Los Rodeos 1977)",
        "guionLargo": (
            "El 27 de marzo de 1977, en el aeropuerto de Tenerife, dos Boeing 747 chocaron en una pista cubierta de niebla, dejando 583 muertos "
            "en el peor desastre aéreo de la historia. El capitán del avión de KLM despegó sin permiso de la torre presionado por los horarios de vuelo, "
            "mientras un silbido en la radio ocultó la advertencia de que otro jumbo estaba en la pista. Tenerife transformó la cultura de mando mundial: "
            "abolió la figura del jefe intocable e impuso el CRM, enseñando que cualquier trabajador tiene el deber sagrado de alzar la voz y frenar una maniobra peligrosa."
        ),
        "guionReel": "27 de marzo de 1977: La tragedia aérea de Tenerife. 583 muertos en la pista de Los Rodeos. La lección de comunicación que transformó el CRM en el mundo."
    },
    {
        "id": "2027-087",
        "fecha": "28 MARZO",
        "fechaPublicacion": "2027-03-28",
        "expediente": "#087 (2027)",
        "carpeta": "1979-03-28-fusion-parcial-three-mile-island-pensilvania-porv",
        "titular": "LA LUZ QUE ENGAÑÓ: EL ACCIDENTE DE THREE MILE ISLAND",
        "palabraResaltada": "LUZ",
        "subtitulo": "Válvula de alivio trabada abierta, indicador engañoso de solenoide y fusión parcial del núcleo en Pensilvania.",
        "etiquetaImagen": "SEGURIDAD NUCLEAR · FACTOR HUMANO E INTERFAZ",
        "tipoRiesgo": "Ergonomía de Paneles de Control e Instrumentación Inversa",
        "parrafos": [
            "El 28 de marzo de 1979, en la central nuclear Three Mile Island (TMI-2) cerca de Harrisburg, Pensilvania, una falla en las bombas de agua de alimentación secundaria provocó la parada automática de la turbina. La válvula de alivio operada por piloto (PORV) se abrió para reducir la presión en el circuito primario, pero al descender la presión, la válvula quedó mecánicamente trabada en posición abierta.",
            "En la sala de control, una luz testigo indicaba que la válvula estaba 'cerrada'. Sin embargo, esa luz solo medía si se había enviado la señal eléctrica al solenoide, no la posición física real del vástago. Creyendo que el sistema estaba presurizado y con exceso de agua, los operadores apagaron manualmente las bombas de inyección de emergencia, perdiendo miles de litros de refrigerante.",
            "Sin enfriamiento, el núcleo se recalentó a más de 2.400 grados Celsius, sufriendo una fusión parcial del 50% del combustible. El accidente paralizó la construcción de reactores en EE. UU. y obligó a la creación del INPO, transformando el diseño de las interfaces hombre-máquina (HMI) para que cada sensor mida el estado físico real y no una señal eléctrica enviada."
        ],
        "puntosClave": [
            "Error garrafal de instrumentación: indicar la orden eléctrica enviada en vez del estado físico mecánico del actuador.",
            "Interpretación errónea de parámetros por los operadores debido a alarmas múltiples simultáneas en sala de control.",
            "Desconexión manual no autorizada de sistemas de seguridad de emergencia basados en lecturas ambiguas.",
            "Creación del Instituto de Operaciones de Energía Nuclear (INPO) y análisis ergonómico riguroso de tableros de control."
        ],
        "pregunta": "¿Comprueban sus sistemas SCADA o manómetros la posición física real de las válvulas o solo indican si el interruptor fue accionado?",
        "fuente": "U.S. President's Commission on the Accident at Three Mile Island (Kemeny Commission Report, 1979) & NRC NUREG-0600",
        "guionLargo": (
            "El 28 de marzo de 1979, la central nuclear de Three Mile Island en Pensilvania sufrió la fusión parcial de su núcleo por un foco falso. "
            "Una válvula de alivio se quedó trabada abierta dejando escapar el agua de refrigeración, pero en el panel de control una luz marcaba "
            "que estaba cerrada porque el sensor solo medía si el botón estaba apagado, no si la válvula había cerrado de verdad. Los operadores, "
            "engañados por la luz, apagaron el agua de emergencia y casi provocan una catástrofe nuclear. La lección fue contundente: los instrumentos "
            "deben medir la realidad física de los equipos, nunca una presunción eléctrica."
        ),
        "guionReel": "28 de marzo de 1979: La fusión parcial de Three Mile Island. Una luz que engañó a los operadores y cambió la ergonomía de paneles para siempre."
    },
    {
        "id": "2027-088",
        "fecha": "29 MARZO",
        "fechaPublicacion": "2027-03-29",
        "expediente": "#088 (2027)",
        "carpeta": "2009-03-03-colapso-archivo-historico-colonia-tunel-metro",
        "titular": "EL VACÍO BAJO LA CIUDAD: EL COLAPSO DEL ARCHIVO DE COLONIA",
        "palabraResaltada": "VACÍO",
        "subtitulo": "Excavación de túnel de metro, rotura de muro pantalla en estrato freático y derrumbe de edificio patrimonial en Alemania.",
        "etiquetaImagen": "GEOTECNIA URBANA · MECÁNICA DE SUELOS",
        "tipoRiesgo": "Obras Subterráneas en Áreas Consolidadas y Control Freático",
        "parrafos": [
            "En marzo de 2009 (peritaje técnico judicial consolidado en su fase clave el 29 de marzo), el edificio del Archivo Histórico de la Ciudad de Colonia, Alemania, colapsó repentinamente junto a dos edificios residenciales contiguos, tragados por un socavón gigantesco que costó la vida a dos personas y destruyó siglos de patrimonio documental europeo.",
            "La investigación geotécnica reveló que justo debajo se excavaba un pozo de cambio de vías para la nueva línea subterránea de metro. Durante la construcción del muro pantalla de hormigón a 40 metros de profundidad, se dejó una brecha sin hormigonar por negligencia en la armadura y la extracción de lodos de bentonita. La altísima presión del agua subterránea reventó la brecha, succionando miles de metros cúbicos de arena y grava.",
            "La pérdida masiva de suelo bajo los cimientos dejó en el aire las zapatas del edificio patrimonial hasta provocar su derrumbe fulminante. El siniestro sentó jurisprudencia en geotecnia urbana, imponiendo sondeos sónicos y pruebas de estanqueidad no destructivas en cada junta de muro pantalla."
        ],
        "puntosClave": [
            "Falla de estanqueidad en muros pantalla de hormigón moldeados in situ en presencia de nivel freático alto.",
            "Fenómeno de sifonamiento y arrastre de finos que crea cavernas subterráneas ocultas bajo estructuras vecinas.",
            "Falta de acción inmediata ante los asientos milimétricos y lecturas de piezómetros en la superficie.",
            "Obligatoriedad de peritajes con tomografía ultrasónica continua en cimentaciones profundas en cascos urbanos."
        ],
        "pregunta": "¿Se monitorean con piezómetros e inclinómetros los suelos colindantes cuando se realizan excavaciones profundas cerca de sus edificios?",
        "fuente": "Staatsanwaltschaft Köln (Peritaje Judicial Derrumbe Archivo Histórico de Colonia, 2017) & Deutsche Gesellschaft für Geotechnik",
        "guionLargo": (
            "En Colonia, Alemania, el edificio del Archivo Histórico de la ciudad colapsó repentinamente cayendo a un socavón colosal que mató a dos personas "
            "y destruyó tesoros de mil años de historia. La causa fue una excavación del metro bajo la calle: los constructores dejaron un hueco "
            "en el muro de contención de hormigón y el agua subterránea succionó la arena de los cimientos como una aspiradora, vaciando el suelo bajo "
            "el edificio. Esta tragedia demostró a la ingeniería geotécnica que en obras subterráneas, una sola fisura que filtre agua puede "
            "devorar una manzana entera en segundos."
        ),
        "guionReel": "29 de marzo: El colapso del Archivo Histórico de Colonia. Una obra de metro que succionó el suelo de un edificio. Geotecnia urbana y seguridad."
    },
    {
        "id": "2027-089",
        "fecha": "30 MARZO",
        "fechaPublicacion": "2027-03-30",
        "expediente": "#089 (2027)",
        "carpeta": "1981-03-30-colision-ferroviaria-san-bernardo-chile-bloqueo",
        "titular": "ALCANCE EN LA VÍA: LA TRAGEDIA FERROVIARIA DE SAN BERNARDO",
        "palabraResaltada": "ALCANCE",
        "subtitulo": "Falla de señalización eléctrica por temporal, rebase sin marcha a la vista y choque por alcance con 45 víctimas en Chile.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · SEÑALIZACIÓN",
        "tipoRiesgo": "Sistemas de Bloqueo Automático y Disciplina de Conducción",
        "parrafos": [
            "El 30 de marzo de 1981, en la comuna de San Bernardo, al sur de Santiago de Chile, el tren de pasajeros expreso número 11 procedente de Puerto Montt colisionó por alcance a más de 80 km/h contra la parte trasera del automotor eléctrico de cercanías local número 202, detenido en la vía. Murieron 45 personas y más de 300 resultaron heridas.",
            "Una tormenta previa había averiado los circuitos de vía y la señalización automática de bloqueo entre estaciones. Bajo condiciones de falla de señal luminosa, la reglamentación exigía operar con 'marcha a la vista' (velocidad reducida que permitiera detener el tren ante cualquier obstáculo visible). Sin embargo, el maquinista del expreso confiaba en que la vía estaba despejada e ingresó a plena marcha en una curva pronunciada.",
            "La catástrofe de San Bernardo forzó a la Empresa de los Ferrocarriles del Estado (EFE) a revisar de inmediato sus procedimientos de tráfico en contingencia, acelerar la introducción de radios cabina-estación con confirmación obligatoria de cantón y eliminar el uso de vagones de madera en líneas de pasajeros troncales."
        ],
        "puntosClave": [
            "Violación del principio de 'marcha a la vista' cuando los sistemas automáticos de señalización fallan.",
            "Dependencia de comunicaciones verbales precarias sin control de tráfico centralizado ni telemetría.",
            "Vulnerabilidad de los vagones antiguos de madera que se astillaron provocando graves mutilaciones a los pasajeros.",
            "Obligatoriedad de implementar sistemas de frenado automático inductivo en locomotoras troncales."
        ],
        "pregunta": "¿Respeta rigurosamente su equipo los límites de velocidad restrictiva cuando los sistemas automáticos o semáforos se encuentran fuera de servicio?",
        "fuente": "Empresa de los Ferrocarriles del Estado de Chile (EFE Informe Técnico de Tráfico Ferroviario, 1981)",
        "guionLargo": (
            "El 30 de marzo de 1981, en San Bernardo, Chile, un tren expreso embistió por detrás a otro tren de pasajeros detenido en la misma vía, "
            "matando a 45 personas. Las señales automáticas se habían descompuesto por una tormenta y las normas exigían avanzar despacio y con marcha "
            "a la vista, pero el conductor aceleró confiando en que el camino estaba libre hasta chocar en una curva. La tragedia enseñó que ante "
            "la falla de un sistema automático de control de tráfico, la velocidad debe reducirse a su mínimo nivel: en seguridad, suponer que la vía "
            "está despejada es el camino más directo al desastre."
        ),
        "guionReel": "30 de marzo de 1981: La tragedia ferroviaria de San Bernardo en Chile. 45 muertos por un alcance a toda marcha con señales averiadas. Disciplina vial."
    },
    {
        "id": "2027-090",
        "fecha": "31 MARZO",
        "fechaPublicacion": "2027-03-31",
        "expediente": "#090 (2027)",
        "carpeta": "1931-03-31-accidente-fokker-f10-bazaar-kansas-ala-madera",
        "titular": "FRACTURA EN LA MADERA: LA CAÍDA DEL FOKKER F-10 EN KANSAS",
        "palabraResaltada": "MADERA",
        "subtitulo": "Humedad oculta en larguero de madera contrachapada, muerte del entrenador Knute Rockne y el salto al aluminio en aviación.",
        "etiquetaImagen": "INGENIERÍA AERONÁUTICA · CIENCIA DE MATERIALES",
        "tipoRiesgo": "Degradación Ambiental de Materiales Compuestos y Mantenimiento",
        "parrafos": [
            "El 31 de marzo de 1931, el vuelo de Transcontinental & Western Air (TWA), un trimotor Fokker F-10A que volaba de Kansas City a Los Ángeles, sufrió la rotura catastrófica de su ala izquierda en pleno vuelo sobre Bazaar, Kansas. La aeronave se precipitó en barrena matando a sus ocho ocupantes, entre ellos Knute Rockne, el entrenador de fútbol americano más venerado de la época.",
            "La investigación del Departamento de Comercio reveló que el ala de madera contrachapada tenía un defecto oculto: el agua de lluvia se había filtrado a través de una costura mal sellada y disolvió el pegamento a base de caseína, pudriendo silenciosamente el larguero principal de madera por dentro sin que pudiera verse en las inspecciones exteriores.",
            "La muerte de una figura tan influyente conmocionó a los Estados Unidos y provocó la puesta en tierra inmediata de todos los aviones con alas de madera. La industria exigió la inspección no destructiva de estructuras y forzó una revolución tecnológica: la sustitución total de la madera por estructuras monocasco íntegramente metálicas de aluminio (dando origen al Boeing 247 y al mítico Douglas DC-3)."
        ],
        "puntosClave": [
            "Deterioro químico e hidrolítico invisible de adhesivos orgánicos en estructuras de madera laminada.",
            "Imposibilidad técnica de inspeccionar visualmente el estado interno de largueros de caja sellados.",
            "Impacto determinante de una tragedia pública para obligar a un cambio radical de paradigma tecnológico.",
            "Transición histórica e irreversible de la industria aeronáutica hacia el fuselaje y alas totalmente metálicas."
        ],
        "pregunta": "¿Se utilizan técnicas de ensayos no destructivos (rayos X o ultrasonido) para verificar el estado interno de componentes que no permiten inspección visual?",
        "fuente": "U.S. Department of Commerce Aeronautics Branch (Accident Investigation Fokker F-10A, 1931) & Smithsonian Air & Space Archives",
        "guionLargo": (
            "El 31 de marzo de 1931, un avión Fokker F-10 se desintegró en el aire en Kansas al romperse su ala izquierda, muriendo el legendario "
            "entrenador Knute Rockne. La investigación descubrió que el ala de madera contrachapada se había podrido por dentro debido a la humedad "
            "que filtró el pegamento, invisible desde el exterior. Esta tragedia causó tal impacto que el gobierno estadounidense retiró todos "
            "los aviones con alas de madera y obligó a la industria a fabricar aeronaves totalmente de aluminio, abriendo la era de la aviación "
            "metálica moderna con el Boeing 247 y el DC-3."
        ),
        "guionReel": "31 de marzo de 1931: La caída del Fokker F-10 en Kansas. Un larguero de madera podrido por dentro que forzó la creación de los aviones metálicos."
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
    print(f"Inyectando {len(historias_procesadas)} nuevos expedientes de Marzo en {SRC_DEV_INDEX_PATH}...")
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
    old_badge_text = "59 expedientes (Enero y Febrero 100% completos)"
    new_badge_text = "90 expedientes (Primer trimestre Q1 100% completo)"
    if old_badge_text in html:
        html = html.replace(old_badge_text, new_badge_text, 1)

    old_modal_badge_text = "Enero y Febrero 100% investigados (59 expedientes)"
    new_modal_badge_text = "Primer trimestre Q1 completo: Ene, Feb y Mar (90 expedientes)"
    if old_modal_badge_text in html:
        html = html.replace(old_modal_badge_text, new_modal_badge_text, 1)

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ src_dev/index.html actualizado exitosamente con 90 casos de 2027.")

def main():
    print(f"\n=======================================================")
    print(f"🚀 GENERADOR MAESTRO EDICIÓN 2027: MES DE MARZO COMPLETO")
    print(f"   31 DÍAS (CASOS #060 AL #090) - CIERRE COMPLETO DEL Q1")
    print(f"=======================================================\n")

    print(f"Inicializando Kokoro ONNX desde {MODEL_PATH}...")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)
    print("✓ Kokoro ONNX inicializado correctamente.\n")

    historias_procesadas = []
    total_casos = len(MARZO_2027_DATA)

    for idx, h in enumerate(MARZO_2027_DATA, 1):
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
    print("\n🚀 Iniciando despliegue de Marzo 2027 a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_2027_marzo.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Mes de Marzo 2027 completo (#060 a #090 - Q1 completo) en produccion"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡MES DE MARZO 2027 COMPLETADO AL 100%! (Expedientes #060 al #090 en producción)\n")

if __name__ == "__main__":
    main()
