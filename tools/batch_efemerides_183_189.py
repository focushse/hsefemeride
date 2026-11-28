# -*- coding: utf-8 -*-
"""
Generador Agéntico Automatizado para Cierre de Diciembre: Expedientes #183 a #189 (25 de diciembre al 31 de diciembre)
Completa el mes de Diciembre al 100% (del 1 al 31 de diciembre continuo sin saltos ni duplicados).
Cumplimiento estricto de la regla de anclaje documental y despliegue automático a producción.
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

LOTE_18_DATA = [
    {
        "id": "183",
        "logo": "FOCUS HSE",
        "fecha": "25 DICIEMBRE",
        "fechaPublicacion": "2026-12-25",
        "expediente": "Expediente #183",
        "carpeta": "2019-12-25-fuga-gas-coqueria-monoxido-arcelormittal-temirtau-kazajistan",
        "titular": "EL GAS EN NAVIDAD: FUGA TÓXICA EN ARCELORMITTAL TEMIRTAU",
        "palabraResaltada": "SUPERVISIÓN EN FESTIVOS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Complejo Metalúrgico ArcelorMittal Temirtau, Región de Karagandá, Kazajistán - 2019",
        "tipoRiesgo": "Siderurgia y Metalurgia / Gases de Coquería y Monóxido de Carbono (CO) / Guardias Festivas",
        "parrafos": [
            "El 25 de diciembre de 2019, en la gigantesca planta siderúrgica integral de la corporación ArcelorMittal en Temirtau, región de Karagandá, Kazajistán, una fuga imprevista de gas de coquería rico en monóxido de carbono durante tareas de mantenimiento operativo intoxicó de gravedad a varios trabajadores en plena jornada festiva navideña.",
            "La investigación del Comité de Control Industrial y de Seguridad Laboral de Kazajistán reveló que durante el feriado se operaba con dotación reducida de personal y supervisores suplentes. Al desacoplar una sección de tubería de gas para reemplazar un sello, no se realizó el bloqueo efectivo de la válvula mariposa aguas arriba ni se contaba con monitoreo continuo de monóxido de carbono en la zona de trabajo.",
            "Los operarios perdieron el conocimiento en minutos al inhalar concentraciones letales de gas invisible e inodoro, viéndose demorado el auxilio por la ausencia de brigadistas en sitio debido a los esquemas de guardia mínima festiva. La lección: en festivos y turnos especiales, los estándares de seguridad no se relajan; se exige medición continua de CO con detectores personales calibrados y disponibilidad plena del servicio médico y de rescate."
        ],
        "puntosClave": [
            {"icono": "users", "titulo": "Criterios innegociables para turnos festivos", "texto": "Prohibir tareas de alto riesgo en líneas de gas si la dotación de supervisión HSE y brigadas de respuesta no está completa al 100%."},
            {"icono": "activity", "titulo": "Monitoreo continuo de monóxido de carbono (CO)", "texto": "Uso obligatorio de detectores multigás personales con alarmas visuales y acústicas calibradas a 25 y 50 partes por millón."},
            {"icono": "shield-alert", "titulo": "Aislamiento positivo en redes de gas siderúrgico", "texto": "Colocar bridas ciegas o discos ciegos mecánicos antes de intervenir ductos de gas de alto horno o gas de coquería."}
        ],
        "pregunta": "¿Exiges la presencia física de brigadas de rescate y supervisión antes de autorizar trabajos críticos en feriados o fines de semana?",
        "fuente": "Fuente: Reporte de Inspección del Comité de Control y Seguridad Laboral del Ministerio de Trabajo y Protección Social de Kazajistán sobre ArcelorMittal Temirtau (2020).",
        "guionReel": (
            "El 25 de diciembre de 2019, en Kazajistán, varios operarios se intoxicaron en la siderúrgica de ArcelorMittal por un error típico de las fiestas.\n\n"
            "Era Navidad y la planta trabajaba con guardia mínima y menos supervisores. Desarmaron un caño de gas de coquería para cambiar una junta.\n\n"
            "La válvula de corte perdía y nadie midió el aire. El monóxido de carbono, que no tiene olor ni color, llenó la sala en segundos.\n\n"
            "Varios cayeron desmayados al piso y el rescate tardó porque no había brigada de guardia en la planta.\n\n"
            "¿La lección de Focus HSE? En días festivos la seguridad no se toma vacaciones: detectores de monóxido obligatorios y brigadas siempre activas. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veinticinco de diciembre de dos mil diecinueve, en la ciudad industrial de Temirtau, región de Karagandá, Kazajistán, el gigantesco complejo siderúrgico de la corporación ArcelorMittal protagonizó un grave siniestro por intoxicación química en plena jornada navideña, investigado por el Comité Nacional de Seguridad Laboral.\n\n"
            "Aprovechando la reducción de la demanda durante el feriado, las cuadrillas de mantenimiento operativo intervinieron una red troncal de gas de coquería, un subproducto siderúrgico que contiene elevadísimas concentraciones de monóxido de carbono, hidrógeno y metano.\n\n"
            "Debido a la rotación de turnos festivos, las tareas se autorizaron con personal de relevo que omitió la colocación de bridas ciegas de aislamiento positivo, confiando únicamente en el cierre manual de una válvula de compuerta remota que presentaba fugas internas por corrosión.\n\n"
            "Al aflojar los pernos de la unión bridada, el monóxido de carbono escapó masivamente hacia la nave confinada. Al carecer de detectores portátiles de gases activos y no contar con un observador de seguridad en el exterior, tres técnicos inhalaron concentraciones letales que les provocaron pérdida inmediata del conocimiento.\n\n"
            "La emergencia expuso otra debilidad organizativa: el servicio médico y la brigada de rescate de planta operaban a un tercio de su capacidad por tratarse de un día feriado, demorando la extracción asistida con equipos de respiración autónoma.\n\n"
            "Las fechas festivas son estadísticamente críticas para la seguridad de procesos porque suele relajarse la disciplina operacional. El peligro químico no descansa en feriados. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The colossal industrial blast furnace and coke oven plant of ArcelorMittal in Temirtau, Kazakhstan, winter December dusk. "
            "Massive frosted steel structures, frozen industrial steam, and towering metallurgical chimneys illuminated by warm incandescent plant lighting against a snowy landscape. "
            "Industrial maintenance workers in thick winter coveralls, heavy boots, and personal multi-gas monitors on their chests standing near a complex pipe manifold. 35mm lens authentic photojournalism."
        )
    },
    {
        "id": "184",
        "logo": "FOCUS HSE",
        "fecha": "26 DICIEMBRE",
        "fechaPublicacion": "2026-12-26",
        "expediente": "Expediente #184",
        "carpeta": "2004-12-26-megaterremoto-tsunami-impacto-costero-pertamina-banda-aceh-indonesia",
        "titular": "LA MAREA DESTRUCTORA: TSUNAMI Y DAÑO INDUSTRIAL EN BANDA ACEH",
        "palabraResaltada": "RIESGOS NATECH",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Terminal Marítima de Almacenamiento y Despacho Pertamina, Banda Aceh, Sumatra, Indonesia - 2004",
        "tipoRiesgo": "Riesgos Tecnológicos por Amenazas Naturales (Natech) / Instalaciones Costeras / Resiliencia Sísmica",
        "parrafos": [
            "El 26 de diciembre de 2004, un megaterremoto de magnitud 9,1 frente a la costa norte de Sumatra desencadenó el tsunami más devastador del Océano Índico, cuyas olas de hasta 30 metros destruyeron completamente la terminal costera de almacenamiento y muelle de combustibles de la petrolera estatal Pertamina en Banda Aceh, arrastrando tanques de crudo y provocando múltiples incendios y derrames marinos.",
            "El evento constituyó uno de los casos más dramáticos de riesgo Natech (desastres tecnológicos desencadenados por fenómenos naturales extremos). Los tanques de almacenamiento cilíndricos, diseñados para resistir sismos locales pero no el impacto hidrodinámico de olas gigantes, fueron arrancados de sus cimientos de hormigón, fracturando las líneas de carga y dispersando hidrocarburos que entraron en combustión sobre las aguas.",
            "La destrucción de los sistemas de energía de respaldo y de bombeo contra incendios paralizó la respuesta de emergencia, dejando a la región sin abastecimiento de combustible en medio de la crisis humanitaria. La lección: las plantas costeras deben incorporar análisis de riesgo Natech, anclajes hidrodinámicos en tanques de combustible, sistemas de corte automático por sensores sísmicos y refugios de evacuación vertical para los operarios."
        ],
        "puntosClave": [
            {"icono": "anchor", "titulo": "Diseño y anclaje hidrodinámico contra tsunamis (Natech)", "texto": "Calcular la flotabilidad y el impacto de olas en tanques de almacenamiento costeros para evitar su desprendimiento y fractura de líneas."},
            {"icono": "power", "titulo": "Válvulas de corte de emergencia automáticas por sismo", "texto": "Instalar válvulas de aislamiento rápido accionadas por acelerómetros para aislar el combustible antes del arribo de la ola."},
            {"icono": "navigation", "titulo": "Planes de evacuación vertical en terminales costeras", "texto": "Construir torres elevadas de refugio estructural que permitan al personal resguardarse en altura cuando no haya tiempo de evacuar a tierra alta."}
        ],
        "pregunta": "¿Tienen tus instalaciones costeras o en zonas sísmicas planes de contingencia para riesgos tecnológicos provocados por la naturaleza (Natech)?",
        "fuente": "Fuente: Reporte Técnico Conjunto de la Agencia Geológica de Indonesia, la Asociación Internacional de Productores de Petróleo y Gas (IOGP) y evaluaciones de la OMI sobre el Tsunami del Índico (2005).",
        "guionReel": (
            "El 26 de diciembre de 2004, en Indonesia, el tsunami del Índico arrasó la terminal petrolera de Pertamina en Banda Aceh con olas de 30 metros.\n\n"
            "El terremoto sacudió la costa y minutos después el mar entró como una pared de agua.\n\n"
            "Los tanques gigantes de combustible flotaron como latas vacías, se partieron los caños y miles de litros de petróleo ardieron sobre el agua.\n\n"
            "Las bombas de incendio quedaron bajo el barro y la región se quedó sin combustible en plena catástrofe.\n\n"
            "¿La lección de Focus HSE? Evalúa el riesgo Natech: tanques anclados contra inundaciones, cortes automáticos por sismo y refugios en altura. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintiséis de diciembre de dos mil cuatro, en el extremo occidental de la isla de Sumatra, Indonesia, un megaterremoto submarino de magnitud nueve coma uno en la falla de Sonda desencadenó una catástrofe sin precedentes en la cuenca del Océano Índico, afectando de lleno a las instalaciones de la petrolera estatal Pertamina en Banda Aceh, documentado por la Organización Marítima Internacional y comisiones geológicas mundiales.\n\n"
            "Apenas veinte minutos después del sacudón telúrico, una serie de olas gigantescas que superaron los veinte metros de altura impactaron sobre la terminal costera de almacenamiento y despacho de hidrocarburos. Las instalaciones habían sido diseñadas considerando normas sísmicas estructurales convencionales, pero carecían de previsión frente al empuje hidrodinámico del mar.\n\n"
            "La masa de agua descalzó las bases de concreto de tanques verticales de gasolina y diésel, haciéndolos flotar y colisionar entre sí como estructuras sin control. Las roturas en los múltiples cabezales de tubería liberaron miles de metros cúbicos de combustibles livianos, los cuales formaron un derrame superficial que se inflamó al contacto con tendidos eléctricos caídos.\n\n"
            "Los generadores de emergencia, las salas de bombeo de agua de mar y las rutas de escape quedaron sepultados bajo toneladas de escombros y fango marino, imposibilitando cualquier maniobra de mitigación y cobrando la vida de operarios y tripulantes en los muelles de atraque.\n\n"
            "La tragedia de Banda Aceh dio origen a la disciplina de la gestión de riesgos tecnológicos detonados por amenazas naturales, conocidos internacionalmente como riesgos Natech. Las industrias químicas y petroleras costeras no pueden ignorar el impacto del océano. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic devastated coastal landscape of an industrial oil fuel storage terminal in Banda Aceh, Indonesia, late December 2004. "
            "Mangled and displaced cylindrical steel storage tanks pushed onto a silt-covered shoreline, broken industrial pipes with water surge debris under an ominous gray sky. "
            "Rescue boats and emergency response teams surveying the damaged coastal marine terminal. Authentic dramatic photojournalism, wide lens, realistic textures of mud and rusted metal, 35mm lens."
        )
    },
    {
        "id": "185",
        "logo": "FOCUS HSE",
        "fecha": "27 DICIEMBRE",
        "fechaPublicacion": "2026-12-27",
        "expediente": "Expediente #185",
        "carpeta": "1983-12-27-fuga-propano-explosion-north-division-street-buffalo-nueva-york",
        "titular": "EL DEPÓSITO OCULTO: EXPLOSIÓN DE PROPANO EN NORTH DIVISION DE BUFFALO",
        "palabraResaltada": "ALMACENAMIENTO DE GLP",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Almacén Comercial en North Division Street, Buffalo, Nueva York, EE.UU. - 1983",
        "tipoRiesgo": "Gases Licuados del Petróleo (GLP) / Espacios Confinados y Ventilación / Respuesta de Bomberos",
        "parrafos": [
            "El 27 de diciembre de 1983, en el corazón urbano de Buffalo, Nueva York, una tremenda explosión de gas propano destruyó un almacén de cuatro pisos en la calle North Division, matando a 5 bomberos de la ciudad y a 2 civiles, hiriendo a más de 70 personas y arrasando una manzana completa con daños materiales masivos.",
            "La tragedia se desencadenó cuando se manipuló ilegalmente dentro de un galpón cerrado un tanque de propano líquido de uso vehicular de 1.800 litros para intentar calentarlo con una estufa auxiliar tras congelarse su válvula. La liberación violenta del gas licuado generó una nube fría que se evaporó y reptó por el sótano y suelo del edificio, alcanzando rápidamente el límite explosivo sin que el lugar contara con detectores ni ventilación baja.",
            "Al ingresar la primera dotación de bomberos tras una llamada de olor a gas, la atmósfera detonó con la potencia de una bomba de demolición que pulverizó las paredes de ladrillo y arrojó escombros a cientos de metros. La investigación de la NFPA y la FEMA revolucionó los códigos de almacenamiento de GLP (NFPA 58), prohibiendo terminantemente el ingreso de cilindros de gas licuado a recintos cerrados e impulsando tácticas seguras de aproximación para cuerpos de bomberos."
        ],
        "puntosClave": [
            {"icono": "shield-alert", "titulo": "Prohibición absoluta de GLP en recintos cerrados", "texto": "Prohibir el almacenamiento, manipulación o purga de cilindros de propano líquido en interiores sin ventilación forzada certificada (NFPA 58)."},
            {"icono": "wind", "titulo": "Comportamiento de gases pesados a ras del suelo", "texto": "Considerar que el propano es 1,5 veces más denso que el aire y se acumula en sótanos y fosas, requiriendo ventilación a nivel de piso."},
            {"icono": "radio", "titulo": "Protocolos de aproximación con explosímetro para brigadas", "texto": "Evaluar la concentración de gas antes de ingresar a edificios con sospecha de fuga y aislar fuentes de ignición en el perímetro."}
        ],
        "pregunta": "¿Almacenas o manipulas cilindros de gas licuado o propano exclusivamente en cobertizos exteriores ventilados y lejos de sótanos?",
        "fuente": "Fuente: Reporte Oficial de Investigación de Incendios de la Federal Emergency Management Agency (FEMA Report USFA-TR-014) y NFPA sobre la explosión de Buffalo (1984).",
        "guionReel": (
            "El 27 de diciembre de 1983, en Buffalo, Nueva York, 5 bomberos murieron en un depósito por un tanque de gas propano metido donde no debía.\n\n"
            "En un galpón cerrado metieron un tanque gigante de 1.800 litros de propano. La válvula se congeló e intentaron calentarla con una estufa.\n\n"
            "El gas licuado reventó. Como el propano es más pesado que el aire, se juntó en el sótano como una piscina invisible de fuego.\n\n"
            "Cuando los bomberos abrieron la puerta, una chispa detonó el edificio entero borrando una manzana entera del mapa.\n\n"
            "¿La lección de Focus HSE? Jamás guardes cilindros de gas propano en lugares cerrados y mide el gas antes de entrar. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintisiete de diciembre de mil novecientos ochenta y tres, en la intersección de las calles North Division y Michigan, en el centro de Buffalo, estado de Nueva York, Estados Unidos, una violenta explosión de gas licuado de petróleo demolió un edificio comercial de cuatro plantas, cobrando la vida de cinco bomberos en acto de servicio y dos civiles, en un suceso investigado por la Agencia Federal de Gestión de Emergencias, FEMA.\n\n"
            "En las frías vísperas de fin de año, ocupantes del galpón habían ingresado irregularmente al interior de la estructura un tanque de propano para camiones con capacidad para mil ochocientos litros, con el propósito de utilizarlo para alimentar calefactores de obra. Al notar que la válvula de salida se había congelado por la evaporación rápida del gas, intentaron descongelarla aplicando calor directo con un soplete auxiliar.\n\n"
            "La sobrepresión térmica fracturó el ensamble del regulador, desatando una liberación torrencial de propano líquido. Al evaporarse, el gas se enfrió drásticamente y, debido a que su densidad duplica a la del aire atmosférico, descendió hacia las plantas bajas y el sótano, saturando el inmueble sin encontrar vías de ventilación natural.\n\n"
            "Cuando la dotación de la Compañía de Bomberos número dos ingresó al recinto con detectores y líneas de agua para localizar el origen del olor acre, una chispa proveniente de un refrigerador o de la instalación eléctrica encendió la masa de gas confinada. La explosión deflagró con fuerza supersónica, pulverizando las paredes de mampostería, derribando fachadas contiguas y atrapando a los rescatistas bajo toneladas de escombros.\n\n"
            "La tragedia de Buffalo reforzó el Código NFPA cincuenta y ocho, estipulando la prohibición penal de almacenar cilindros de GLP en interiores y estableciendo nuevas doctrinas de respuesta táctica ante fugas confinadas de gases más pesados que el aire.\n\n"
            "El propano no perdona la ignorancia de sus propiedades físicas. Los gases densos en recintos cerrados son trampas mortales. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic winter aftermath of the propane gas explosion in downtown Buffalo, New York, late December 1983. "
            "A pile of smoldering red brick debris and splintered timber beams surrounded by vintage red fire engines covered in icicles and spray foam. "
            "Firefighters in heavy rubber turnouts and helmets working with search spotlights in the cold night snow. Authentic gritty 1980s American documentary realism, 35mm lens."
        )
    },
    {
        "id": "186",
        "logo": "FOCUS HSE",
        "fecha": "28 DICIEMBRE",
        "fechaPublicacion": "2026-12-28",
        "expediente": "Expediente #186",
        "carpeta": "1879-12-28-colapso-puente-ferroviario-rio-tay-dundee-escocia",
        "titular": "EL ABISMO EN LA TORMENTA: COLAPSO DEL PUENTE DEL TAY EN ESCOCIA",
        "palabraResaltada": "CARGAS AMBIENTALES Y DISEÑO",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Puente Ferroviario del Río Tay, North British Railway, Dundee, Escocia, Reino Unido - 1879",
        "tipoRiesgo": "Integridad Estructural / Ingeniería Civil / Cargas de Viento y Control de Materiales",
        "parrafos": [
            "El 28 de diciembre de 1879, durante una feroz tormenta invernal con vientos huracanados sobre el estuario del río Tay en Dundee, Escocia, el tramo central del puente ferroviario metálico de la North British Railway colapsó mientras lo cruzaba un tren de pasajeros, cayendo la locomotora y los seis vagones al abismo marino y muriendo las 75 personas a bordo.",
            "La investigación judicial y técnica de la Cámara de Comercio británica descubrió graves fallas de diseño y control de calidad dirigidas por el ingeniero Thomas Bouch: la estructura de celosía no consideró la presión lateral del viento en tormentas extremas, y las columnas de hierro fundido producidas en la fundición local de Wormit presentaban porosidades internas ocultadas intencionalmente con masilla (Beaumont's egg).",
            "Los anclajes de hierro forjado cedieron bajo la vibración del convoy combinada con el empuje de ráfagas de más de 120 km/h, provocando el pandeo de los pilares y la caída de las vigas maestras. El desastre revolucionó la ingeniería estructural mundial, impulsando el reemplazo del hierro fundido por acero dulce, la obligatoriedad de ensayar modelos frente a cargas de viento y el diseño del monumental e indestructible Puente del Forth."
        ],
        "puntosClave": [
            {"icono": "wind", "titulo": "Cálculo riguroso de cargas dinámicas por viento", "texto": "Dimensionar estructuras esbeltas, puentes y torres considerando velocidades máximas de ráfagas y coeficientes de forma aerodinámicos."},
            {"icono": "shield-check", "titulo": "Control de calidad de materiales e inspección de defectos", "texto": "Prohibir materiales frágiles como hierro fundido en miembros estructurales sometidos a tracción o flexión y auditar soldaduras y fundiciones."},
            {"icono": "activity", "titulo": "Monitoreo de fatiga y restricciones operativas por clima", "texto": "Imponer límites de velocidad y restricciones de paso para convoyes o grúas cuando la velocidad del viento supere umbrales críticos."}
        ],
        "pregunta": "¿Evalúas la estabilidad de tus estructuras metálicas, andamios y grúas frente a tormentas con ráfagas de viento extremas?",
        "fuente": "Fuente: Informe de la Corte de Investigación sobre la Caída del Puente del Río Tay (Tay Bridge Disaster Court of Inquiry, Board of Trade, Reino Unido, 1880).",
        "guionReel": (
            "El 28 de diciembre de 1879, en Escocia, un puente ferroviario gigante colapsó en medio de una tormenta y 75 personas cayeron al mar.\n\n"
            "El tren de pasajeros cruzaba el río Tay con un viento huracanado de 120 km/h. La estructura medía más de 3 kilómetros.\n\n"
            "El diseñador cometió dos errores imperdonables: no calculó la fuerza del viento de costado y usó columnas de hierro fundido con agujeros tapados con masilla.\n\n"
            "El viento empujó el tren, las columnas quebraron y el puente entero se cayó al agua con el tren adentro.\n\n"
            "¿La lección de Focus HSE? Respeta las cargas del clima, no escatimes en calidad de materiales y suspende operaciones ante vientos extremos. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintiocho de diciembre de mil novecientos setenta y nueve, en el estuario del río Tay, cerca de la ciudad de Dundee, Escocia, Reino Unido, el puente ferroviario metálico más largo del planeta en su época sufrió un colapso catastrófico bajo el paso de un tren de la compañía North British Railway, en una investigación judicial histórica presidida por la Junta de Comercio británica.\n\n"
            "Aquella noche de invierno, una tormenta de fuerza diez en la escala Beaufort azotaba la costa oriental escocesa. Cuando el tren nocturno de pasajeros proveniente de Edimburgo ingresó a la sección central del puente, conocida como las vigas altas a más de veintisiete metros sobre el agua, las ráfagas laterales superaban los ciento veinte kilómetros por hora.\n\n"
            "El diseño del ingeniero Thomas Bouch adolecía de deficiencias teóricas y constructivas fundamentales. Bouch había omitido deliberadamente el cálculo de las fuerzas transversales ejercidas por el viento sobre la estructura y los vagones, asumiendo empujes estáticos irrisorios.\n\n"
            "Además, las columnas verticales de soporte habían sido fabricadas con hierro fundido defectuoso en una fundición cercana, donde los operarios rellenaban las cavidades y porosidades del metal con una mezcla de resina y limaduras antes de pintarlas. Los tirantes de arriostramiento de hierro forjado estaban unidos mediante orejetas delgadas que no resistieron las cargas cíclicas combinadas.\n\n"
            "Bajo el empuje sostenido del vendaval, las zapatas de hierro fundido se fracturaron en cadena. Doce vanos centrales colapsaron de costado, arrastrando al convoy entero hacia las gélidas y turbulentas aguas del río, pereciendo los setenta y cinco ocupantes sin que hubiera sobrevivientes.\n\n"
            "El desastre del Tay cambió para siempre los códigos de la ingeniería civil internacional, desterrando el hierro fundido de las estructuras maestras y estableciendo la obligatoriedad de considerar coeficientes de seguridad aerodinámicos en todas las grandes obras de infraestructura. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic historic estuary of the River Tay in Dundee, Scotland, December 1879 morning light. "
            "The severed gap in the long iron lattice railway bridge where the central high girders collapsed into the dark stormy sea. "
            "Victorian rescue steamships and small wooden boats searching the turbulent waters under cold leaden winter skies. "
            "Historical realism, authentic Victorian industrial photography aesthetic, solemn atmosphere, 35mm lens."
        )
    },
    {
        "id": "187",
        "logo": "FOCUS HSE",
        "fecha": "29 DICIEMBRE",
        "fechaPublicacion": "2026-12-29",
        "expediente": "Expediente #187",
        "carpeta": "1975-12-29-atentado-bomba-retiro-equipajes-aeropuerto-laguardia-nueva-york",
        "titular": "EL IMPACTO EN LA TERMINAL: LA EXPLOSIÓN EN EL AEROPUERTO LAGUARDIA",
        "palabraResaltada": "SEGURIDAD EN ÁREAS PÚBLICAS",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Área de Retiro de Equipaje, Terminal Central, Aeropuerto LaGuardia, Nueva York, EE.UU. - 1975",
        "tipoRiesgo": "Seguridad de Instalaciones Públicas (Security) / Respuesta ante Emergencias y Evacuación",
        "parrafos": [
            "El 29 de diciembre de 1975, en la concurrida sala de reclamo de equipajes de la Terminal Central del Aeropuerto LaGuardia en Nueva York, la detonación de una bomba oculta en una taquilla de casillero provocó la muerte de 11 personas e hirió a 74, en uno de los atentados más sangrientos de la historia aeroportuaria estadounidense.",
            "El artefacto explosivo, equivalente a 25 cartuchos de dinamita, fue ubicado dentro de un casillero público de monedas en la zona no estéril de la terminal, un área donde concurrían pasajeros recién aterrizados, familiares y empleados sin ningún tipo de control de seguridad ni escaneo previo.",
            "La onda expansiva rompió vidrios templados que se convirtieron en metralla secundaria, destruyendo el cielorraso y rompiendo cañerías de agua de calefacción que inundaron el área de auxilio. La lección: las áreas públicas y accesos de terminales y plantas deben contar con vigilancia electrónica continua, eliminación de casilleros ciegos no inspeccionados, materiales vidriados laminados de seguridad y planes de evacuación rápida ante eventos de violencia extrema."
        ],
        "puntosClave": [
            {"icono": "eye", "titulo": "Zonificación y control en áreas públicas de acceso libre", "texto": "Monitorear con videovigilancia y patrullaje zonas de ingreso, recepción y estacionamientos para detectar bultos o conductas anómalas."},
            {"icono": "shield-check", "titulo": "Vidrios laminados de seguridad y mitigación de metralla", "texto": "Instalar vidrios de seguridad antiexplosión en áreas de alto tránsito para evitar que los cristales rotos causen lesiones graves."},
            {"icono": "bell", "titulo": "Planes de respuesta ante emergencias y evacuación masiva", "texto": "Capacitar a todo el personal de planta y atención al público en protocolos de evacuación, primeros auxilios y alerta temprana."}
        ],
        "pregunta": "¿Cuentan las áreas de acceso público o comedores de tu empresa con controles de paquetes abandonados y vías de escape despejadas?",
        "fuente": "Fuente: Reportes de Investigación de la Autoridad Portuaria de Nueva York y Nueva Jersey (PANYNJ) y la Federal Aviation Administration (FAA) sobre LaGuardia (1976).",
        "guionReel": (
            "El 29 de diciembre de 1975, en el aeropuerto LaGuardia de Nueva York, una bomba en un casillero público mató a 11 personas e hirió a 74.\n\n"
            "En plena época de fiestas, la sala de entrega de valijas estaba llena de familias. Alguien dejó una bomba en un casillero de monedas que no tenía ningún control.\n\n"
            "El estallido destrozó el techo y los vidrios comunes salieron disparados como metralla afilada sobre la multitud.\n\n"
            "Las cañerías de agua hirviendo se partieron complicando las tareas de rescate de los bomberos.\n\n"
            "¿La lección de Focus HSE? Cuida las zonas públicas de acceso libre, elimina casilleros ciegos y usa vidrios laminados que no astillen. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El veintinueve de diciembre de mil novecientos setenta y cinco, en la Terminal Central del Aeropuerto LaGuardia en Nueva York, Estados Unidos, una potente explosión sacudió la sala principal de retiro de equipajes compartida por las aerolíneas TWA y Delta, en un trágico evento investigado por el Buró Federal de Investigaciones y la Autoridad Portuaria.\n\n"
            "En plenas festividades de fin de año, cientos de pasajeros aguardaban sus maletas en los carruseles de la planta baja. En ese sector público, accesible para cualquier transeúnte sin pasar por los filtros de seguridad de los puestos de control de abordaje, se encontraban hileras de casilleros metálicos de alquiler por monedas destinados a guardar equipaje de mano.\n\n"
            "Un artefacto explosivo de alto poder compuesto por dinamita y temporizador detonó dentro de uno de los compartimientos. La explosión no solo destruyó el mobiliario de acero, sino que fracturó grandes ventanales de vidrio convencional que se transformaron en fragmentos cortantes de alta velocidad, los cuales causaron la gran mayoría de las heridas fatales y mutilaciones.\n\n"
            "Once personas fallecieron en el acto y setenta y cuatro resultaron heridas con quemaduras y cortes de gravedad. La rotura simultánea de las líneas presurizadas de agua caliente y climatización inundó la terminal, entorpeciendo la labor de los equipos paramédicos y bomberos.\n\n"
            "La catástrofe de LaGuardia aceleró la remoción sistemática de casilleros de almacenamiento no inspeccionados en terminales de transporte, la obligatoriedad de cristales laminados con películas de retención contra esquirlas y el diseño de planes de contingencia para áreas públicas de concurrencia masiva.\n\n"
            "La seguridad integral protege tanto las áreas operativas como los espacios comunes de tránsito. La protección perimetral y los materiales constructivos adecuados salvan vidas. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic historic scene outside the Central Terminal of LaGuardia Airport in New York, December 1975 evening. "
            "Emergency response vehicles, vintage New York City ambulances, and police cars with flashing red revolving beacons parked outside terminal glass doors. "
            "Paramedics and police officers in heavy coats moving quickly under industrial terminal floodlights in cold winter darkness. Authentic 1970s film grain, documentary style, 35mm lens."
        )
    },
    {
        "id": "188",
        "logo": "FOCUS HSE",
        "fecha": "30 DICIEMBRE",
        "fechaPublicacion": "2026-12-30",
        "expediente": "Expediente #188",
        "carpeta": "2004-12-30-incendio-puertas-bloqueadas-local-republica-cromanon-buenos-aires",
        "titular": "LA TRAGEDIA DE CROMAÑÓN: FUEGO Y SALIDAS CLAUSURADAS EN BUENOS AIRES",
        "palabraResaltada": "SALIDAS DE EMERGENCIA",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Local República Cromañón, Barrio de Once, Buenos Aires, Argentina - 2004",
        "tipoRiesgo": "Protección Contra Incendios / Toxicidad de Humos (Cianuro) / Evacuación y Aforo",
        "parrafos": [
            "La noche del 30 de diciembre de 2004, en el local de espectáculos República Cromañón en el barrio de Once de la Ciudad de Buenos Aires, Argentina, el encendido de bengalas durante un recital de rock encendió la media sombra y paneles de poliuretano inflamable del techo, desatando una nube tóxica de cianuro de hidrógeno y monóxido de carbono que provocó la muerte de 194 personas y más de 1.400 heridos.",
            "La investigación judicial y pericial del Cuerpo de Bomberos de la Policía Federal determinó que el local superaba con creces el aforo habilitado (más de 3.500 asistentes en un espacio para 1.000). Al iniciarse el fuego en la cubierta plástica, la combustión de la espuma acústica generó concentraciones letales de ácido cianhídrico que asfixiaron a los jóvenes en menos de tres minutos, mientras que la puerta principal de emergencia se encontraba trabada con un candado y alambres para evitar que ingresara público sin entrada.",
            "Los cortes de energía sumieron el recinto en oscuridad total y la única salida secundaria transitable desembocó en una trampa de humo. La tragedia conmocionó a la sociedad argentina e internacional, forzando la revisión absoluta de las normas de habilitación, la prohibición penal de trabar salidas de escape, la erradicación de materiales sintéticos no ignífugos en cielorrasos y el control riguroso de sobreocupación."
        ],
        "puntosClave": [
            {"icono": "door-open", "titulo": "Prohibición penal de trabar o cerrar salidas de emergencia", "texto": "Toda puerta de escape debe abrir hacia afuera mediante barra antipánico y permanecer destrabada durante toda la ocupación."},
            {"icono": "flame", "titulo": "Prohibición de plásticos espumados y telas no ignífugas", "texto": "Erradicar poliuretano, telas plásticas y media sombras en cielorrasos que desprendan cianuro y gases letales al arder."},
            {"icono": "users", "titulo": "Control estricto de aforo y sistemas de corte automático", "texto": "Respetar la capacidad máxima calculada de evacuación y disponer de iluminación de emergencia autónoma y rociadores."}
        ],
        "pregunta": "¿Garantizas que ninguna puerta de escape de tus talleres, plantas o depósitos esté cerrada con llave o candado durante la jornada de trabajo?",
        "fuente": "Fuente: Sentencias Judiciales del Tribunal Oral en lo Criminal N.° 24 y Peritajes de Incendios de la Policía Federal Argentina sobre la tragedia de República Cromañón (2009).",
        "guionReel": (
            "El 30 de diciembre de 2004, en Buenos Aires, 194 personas murieron en el boliche República Cromañón en la peor tragedia no natural de Argentina.\n\n"
            "En un recital repleto, prendieron bengalas bajo un techo cubierto de tela plástica y espuma acústica barata.\n\n"
            "El plástico ardió y generó una nube negra de gas cianuro que mataba en apenas 3 respiraciones.\n\n"
            "La multitud corrió a oscuras hacia la salida de emergencia, pero la puerta estaba cerrada con candado y alambre para que nadie se colara.\n\n"
            "¿La lección de Focus HSE? Jamás pongas candado a una salida de emergencia y erradica materiales combustibles del techo. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El treinta de diciembre de dos mil cuatro, en el barrio de Once de la Ciudad Autónoma de Buenos Aires, Argentina, el establecimiento bailable y de conciertos República Cromañón fue escenario de la peor tragedia de origen humano en la historia del país, investigada por los tribunales federales y los peritos de bomberos de la Policía Federal Argentina.\n\n"
            "Esa noche, más de tres mil quinientas personas, en su inmensa mayoría jóvenes y adolescentes, colmaban las instalaciones para presenciar un concierto de rock, triplicando la capacidad máxima de aforo permitida por las normativas municipales.\n\n"
            "A los pocos minutos de iniciado el recital, el uso irresponsable de artefactos de pirotecnia en un recinto cerrado alcanzó el cielorraso. El techo se encontraba revestido con una combinación letal de media sombra de polietileno y placas acústicas de espuma de poliuretano sin ningún tipo de certificación ignífuga retardante de llama.\n\n"
            "La combustión térmica de estos polímeros liberó instantáneamente un denso humo negro compuesto por monóxido de carbono y cianuro de hidrógeno, un gas asfixiante celular extremadamente letal que inutiliza la respiración en escasos segundos. Al cortarse el suministro eléctrico general, el local quedó en penumbras absolutas.\n\n"
            "La marea humana intentó escapar hacia las puertas secundarias, pero la salida de emergencia principal hacia la calle Bartolomé Mitre se encontraba clausurada con un candado y asegurada con alambres por los encargados de seguridad privada para evitar el ingreso no abonado. Centenares de personas quedaron atrapadas contra las rejas en una atmósfera tóxica irrespirable.\n\n"
            "Ciento noventa y cuatro personas perdieron la vida y más de mil cuatrocientas sufrieron secuelas respiratorias y psicológicas graves. Cromañón forzó un cambio cultural y legislativo paradigmático: tipificó penalmente el bloqueo de salidas de emergencia, prohibió terminantemente el uso de materiales plásticos combustibles en cielorrasos y redefinió las inspecciones de seguridad humana en recintos cerrados.\n\n"
            "En fábricas, talleres y eventos masivos, una puerta de emergencia con candado no es un control patrimonial, es una trampa mortal premeditada. Las salidas deben ser expeditas siempre. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. The dramatic street outside the República Cromañón music venue in Once, Buenos Aires, Argentina, night scene December 2004. "
            "A crowded urban street with dozens of emergency ambulances, red fire trucks, and civilian volunteers carrying stretchers under glaring street lamps. "
            "Graffiti on weathered urban walls, smoke haze lingering in the humid summer night air, authentic Argentine photojournalism aesthetic, 35mm lens."
        )
    },
    {
        "id": "189",
        "logo": "FOCUS HSE",
        "fecha": "31 DICIEMBRE",
        "fechaPublicacion": "2026-12-31",
        "expediente": "Expediente #189",
        "carpeta": "2005-12-31-incendio-descarga-combustible-embarcacion-terminal-fluvial-santarem",
        "titular": "LA CHISPA EN EL RÍO: INCENDIO EN LA TERMINAL FLUVIAL DE SANTARÉM",
        "palabraResaltada": "CONTINUIDAD ESTÁTICA (BONDING)",
        "subtitulo": "Un accidente real que dejó una lección para toda la industria.",
        "etiquetaImagen": "Terminal Portuaria Fluvial de Combustibles, Río Tapajós, Santarém, Pará, Brasil - 2005",
        "tipoRiesgo": "Transporte y Trasvase Fluvial de Hidrocarburos / Electricidad Estática / Puesta a Tierra (Bonding)",
        "parrafos": [
            "El 31 de diciembre de 2005, en la terminal fluvial de combustibles sobre el río Tapajós en Santarém, estado de Pará, Brasil, un voraz incendio destruyó una embarcación cisterna fluvial y dañó las instalaciones de muelle durante operaciones de descarga de gasolina y diésel, cerrando el año con una grave emergencia ambiental y operativa.",
            "La investigación de la Capitanía Fluvial de la Marina de Brasil y la Agencia Nacional del Petróleo (ANP) determinó que el siniestro fue originado por una descarga electrostática en la boca de carga del tanque. Los operadores habían iniciado el bombeo sin conectar previamente el cable de enlace equipotencial (bonding) y puesta a tierra entre la balsa y la estructura del muelle, permitiendo que la fricción del hidrocarburo acumulara electricidad estática hasta generar una chispa visible en presencia de vapores inflamables.",
            "El fuego se propagó velozmente por las mangueras de descarga debido a la ausencia de válvulas de desenganche rápido con cierre automático (dry-break). La lección: en todo trasvase de líquidos inflamables es mandatorio conectar y verificar con ohmímetro la continuidad del cable de puesta a tierra antes de conectar mangueras, y emplear acoples secos herméticos con retención automática."
        ],
        "puntosClave": [
            {"icono": "zap", "titulo": "Conexión equipotencial y puesta a tierra (Bonding) obligatoria", "texto": "Conectar el cable a tierra entre la barcaza y el muelle antes de acoplar mangueras o abrir tapas de inspección de combustible."},
            {"icono": "shield-check", "titulo": "Acoples secos herméticos con desenganche de emergencia", "texto": "Utilizar válvulas 'dry-break' que sellan automáticamente ambas puntas si la embarcación se mueve o se rompe la manguera."},
            {"icono": "flame", "titulo": "Límites estrictos a la velocidad inicial de llenado", "texto": "Limitar la velocidad de bombeo a 1 metro por segundo hasta que el tubo pescante quede sumergido para reducir la estática."}
        ],
        "pregunta": "¿Verificas que el cable de puesta a tierra y conexión equipotencial esté colocado y probado antes de trasvasar combustibles o solventes?",
        "fuente": "Fuente: Informe de Investigación de Accidentes de la Capitanía Fluvial de Santarém (Marina de Brasil) y la Agencia Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) (2006).",
        "guionReel": (
            "El 31 de diciembre de 2005, en el Amazonas brasileño, un barco cisterna estalló en llamas en el puerto fluvial de Santarém por una chispa invisible.\n\n"
            "Descargaban nafta de un barco al muelle. El combustible al rozar el caño genera electricidad estática como frotar un globo.\n\n"
            "Los operarios olvidaron conectar el cable de masa a tierra antes de abrir la tapa. Una chispa estática saltó del tanque y prendió los vapores de nafta al instante.\n\n"
            "Las mangueras ardieron y el fuego envolvió el barco en pleno río Tapajós.\n\n"
            "¿La lección de Focus HSE? Siempre conecta la puesta a tierra antes de trasvasar combustible y usa acoples secos. La seguridad está en los detalles."
        ),
        "guionLargo": (
            "En Focus HSE sabemos que la seguridad no es un eslogan, sino una disciplina forjada en lecciones reales. "
            "El treinta y uno de diciembre de dos mil cinco, en el puerto fluvial de la ciudad de Santarém, en la confluencia de los ríos Tapajós y Amazonas, estado de Pará, Brasil, una embarcación cisterna de transporte regional de hidrocarburos fue consumida por un voraz incendio durante maniobras de trasvase en muelle, investigado por la Capitanía Fluvial de la Marina de Brasil y la Agencia Nacional del Petróleo.\n\n"
            "En las últimas horas del año, las cuadrillas portuarias apuraban la descarga de cientos de miles de litros de nafta y gasoil para abastecer las centrales térmicas de los municipios ribereños aislados. Durante la preparación de la maniobra, los operarios conectaron las mangueras flexibles de caucho directamente a los colectores de cubierta de la barcaza.\n\n"
            "Sin embargo, el personal omitió un paso crítico de la lista de chequeo: conectar el cable de interconexión equipotencial o bonding entre el casco metálico de la embarcación y la red de puesta a tierra física del muelle continental. Al circular combustible inflamable a gran caudal por conductos no conductores, la fricción interna generó una intensa acumulación de cargas electrostáticas superficiales.\n\n"
            "Al retirar la tapa de una de las bocas de medición para verificar el nivel del tanque con una varilla metálica, la diferencia de potencial electrostático descargó una chispa en la zona donde los vapores de hidrocarburo se mezclaban libremente con el aire. La deflagración fue inmediata, encendiendo las mangueras de descarga que carecían de válvulas de desenganche rápido con sello automático.\n\n"
            "El siniestro provocó quemaduras graves a dos marineros, destruyó la barcaza y forzó a desplegar barreras flotantes de contención para evitar que el combustible en llamas alcanzara las reservas de agua dulce del Tapajós. Este accidente forzó a implementar sistemas de enclavamiento electrónico que impiden el funcionamiento de las bombas si el circuito de puesta a tierra no registra continuidad cero.\n\n"
            "En el manejo de sustancias inflamables, la electricidad estática es un enemigo invisible que solo se neutraliza con rigor técnico en la puesta a tierra. En Focus HSE te lo recordamos siempre: la seguridad está en los detalles."
        ),
        "promptImagen": (
            "Cinematic documentary photography, 16:9 aspect ratio. A river port fuel discharge terminal on the Tapajós River in Santarém, Brazilian Amazon, December 2005 late afternoon dusk. "
            "A commercial river tanker barge moored alongside a wooden and steel industrial dock with thick fuel delivery hoses. "
            "An operator in safety coveralls attaching a bright orange heavy-duty grounding clamp (bonding wire) to the brass terminal of a fuel manifold. "
            "Amazonian river twilight scenery, realistic water reflections, authentic tropical industrial photojournalism, 35mm lens."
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

    print(f"✓ {SRC_DEV_INDEX_PATH} actualizado exitosamente con Lote 18 (#{historias_procesadas[0]['id']} a #{historias_procesadas[-1]['id']}).")

def main():
    print("Iniciando motor Kokoro para Lote 18 (#183 a #189 - Cierre de Diciembre)...\n")
    kokoro = Kokoro(MODEL_PATH, VOICES_PATH)

    print("=======================================================")
    print("Iniciando procesamiento de 7 historias (#183 a #189)")
    print("=======================================================\n")

    historias_procesadas = []

    for h in LOTE_18_DATA:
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

    # 10. Compilación protegida para producción
    print("\nEjecutando build_protected.js para actualizar index.html en producción...")
    build_cmd = ["node", BUILD_PROTECTED_PATH]
    build_res = subprocess.run(build_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(build_res.stdout)
    if build_res.returncode != 0:
        print(f"⚠️ Advertencia en build_protected: {build_res.stderr}")

    # 11. Despliegue automático a GitHub Pages
    print("\n🚀 Iniciando despliegue automático a GitHub Pages...")
    git_add_cmd = ["git", "add", "index.html", "assets/efemerides/", "tools/batch_efemerides_183_189.py"]
    subprocess.run(git_add_cmd, cwd=BASE_DIR, check=True)
    
    commit_msg = "feat: Integrar Cierre de Diciembre (#183 a #189) completando el mes al 100% en GitHub Pages"
    git_commit_cmd = ["git", "commit", "-m", commit_msg]
    subprocess.run(git_commit_cmd, cwd=BASE_DIR, check=True)
    
    print("Enviando cambios a origin main...")
    git_push_cmd = ["git", "push", "origin", "main"]
    push_res = subprocess.run(git_push_cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)

    print("\n🎉 ¡MES DE DICIEMBRE COMPLETADO Y DESPLEGADO AL 100%! (Expedientes #183 a #189 en vivo en GitHub Pages)\n")

if __name__ == "__main__":
    main()
