# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_agosto.py
Genera la estructura de metadatos completa para los 31 días de Agosto 2027 (#213 al #243).
"""

import os
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_agosto.py"

CASOS_AGOSTO = [
    {
        "id": "2027-213",
        "fecha": "01 AGOSTO",
        "fechaPublicacion": "2027-08-01",
        "expediente": "#213 (2027)",
        "carpeta": "2004-08-01-incendio-supermercado-ycua-bolanos-paraguay-puertas-bloqueadas",
        "titular": "PUERTAS CERRADAS BAJO LLAVE: LA TRAGEDIA DE YCUÁ BOLAÑOS",
        "palabraResaltada": "PUERTAS",
        "subtitulo": "Incendio en cocina, propagación de humo letal y bloqueo deliberado de salidas de emergencia con 327 fallecidos.",
        "etiquetaImagen": "SEGURIDAD HUMANA · VÍAS DE EVACUACIÓN",
        "tipoRiesgo": "Seguridad contra Incendios y Evacuación de Emergencia",
        "parrafos": [
            "El 1 de agosto de 2004, en Asunción, Paraguay, un incendio originado en la chimenea de la parrilla del patio de comidas del supermercado Ycuá Bolaños V desató una acumulación de gases calientes y grasa en el falso techo que explotó sobre la nave central abarrotada con cientos de familias.",
            "Ante el conato de fuego, la administración ordenó a los guardias de seguridad cerrar y trancar con candados las puertas de acceso y salidas de emergencia para evitar saqueos o la fuga de clientes sin pagar, atrapando a una multitud aterrorizada en la oscuridad total bajo temperaturas superiores a 800 grados.",
            "La catástrofe causó la muerte de 327 personas y más de 500 heridos graves por inhalación de monóxido de carbono y cianuro. El desastre consagró la doctrina legal indiscutible de que las vías de evacuación jamás pueden bloquearse bajo ninguna circunstancia patrimonial, obligando al uso de barras antipánico homologadas."
        ],
        "puntosClave": [
            "Orden criminal de bloquear con cerrojos y candados las puertas de evacuación ante una emergencia activa.",
            "Falta total de mantenimiento de deshollinado en conductos de extracción de humos y parrillas comerciales.",
            "Inexistencia de sistemas automáticos de rociadores de agua según NFPA 13 y ventilación mecánica de humos.",
            "Obligatoriedad de barras antipánico de apertura inmediata por empuje simple en recintos de concurrencia pública."
        ],
        "pregunta": "¿Existe en sus instalaciones alguna puerta o salida de emergencia con candados o cerraduras que impidan la apertura libre e instantánea en caso de evacuación?",
        "fuente": "Fiscalía General del Estado de Paraguay & Peritaje Técnico Internacional del Desastre Ycuá Bolaños"
    },
    {
        "id": "2027-214",
        "fecha": "02 AGOSTO",
        "fechaPublicacion": "2027-08-02",
        "expediente": "#214 (2027)",
        "carpeta": "1985-08-02-vuelo-delta-191-microrrafaga-cizalladura-dallas",
        "titular": "LA TRAMPA EN LA TORMENTA: EL VUELO DELTA 191",
        "palabraResaltada": "TORMENTA",
        "subtitulo": "Lockheed L-1011 atrapado en una microrráfaga convectiva severa en corta final: detección de cizalladura de viento.",
        "etiquetaImagen": "METEOROLOGÍA AERONÁUTICA · MICROBURST",
        "tipoRiesgo": "Factores Humanos, Meteorología Severa y Maniobras de Escape",
        "parrafos": [
            "El 2 de agosto de 1985, el vuelo 191 de Delta Air Lines, un trirreactor Lockheed L-1011 con 163 ocupantes, realizaba su aproximación al Aeropuerto de Dallas-Fort Worth bajo una tormenta eléctrica aislada cuando penetró una columna de aire descendente de violencia extrema a menos de 300 metros del suelo.",
            "El avión experimentó primero un viento de frente que incrementó la sustentación y llevó a reducir empuje, seguido de una feroz corriente vertical de 50 pies por segundo y viento de cola que desplomó la sustentación alar. A pesar de aplicar empuje máximo, la aeronave colisionó contra el terreno y tanques de agua en llamas.",
            "Murieron 137 personas. La investigación de la NTSB determinó que la industria carecía de sistemas de alerta temprana para microrráfagas, forzando la instalación obligatoria de radares Doppler en grandes aeropuertos y el desarrollo de sistemas predictivos de cizalladura de viento a bordo de aeronaves comerciales."
        ],
        "puntosClave": [
            "Pérdida súbita de sustentación alar provocada por cizalladura de viento horizontal y vertical extrema (microburst).",
            "Falta de tecnología de detección meteorológica Doppler en tiempo real en la torre de control y en la cabina.",
            "Toma de decisiones de aproximación en condiciones meteorológicas convectivas marginales en corta final.",
            "Doctrina mandatoria de escape inmediato de cizalladura con aplicación instantánea de empuje máximo y cabeceo."
        ],
        "pregunta": "¿Cuentan sus procedimientos operacionales con límites meteorológicos estrictos que obliguen a suspender maniobras críticas sin depender de la intuición humana?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-86/05, Delta Air Lines Flight 191 Aircraft Accident Report)"
    },
    {
        "id": "2027-215",
        "fecha": "03 AGOSTO",
        "fechaPublicacion": "2027-08-03",
        "expediente": "#215 (2027)",
        "carpeta": "1979-08-03-derrumbe-techo-mina-bentley-colliery-yorkshire",
        "titular": "EL COLAPSO DEL MACIZO: LA TRAGEDIA DE BENTLEY COLLIERY",
        "palabraResaltada": "COLAPSO",
        "subtitulo": "Descarrilamiento de tren subterráneo de personal por falla de frenado y caída de cuadros de sostenimiento con 7 muertos.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · TRANSPORTE DE PERSONAL",
        "tipoRiesgo": "Sistemas de Transporte en Faenas Subterráneas e Integridad de Galerías",
        "parrafos": [
            "El 3 de agosto de 1979, en la mina subterránea Bentley Colliery en South Yorkshire, Inglaterra, un tren de transporte de personal con 60 mineros descendía por una rampa inclinada a 600 metros de profundidad cuando sufrió una falla mecánica catastrófica en su mecanismo de frenado de emergencia.",
            "El convoy a la deriva alcanzó velocidades incontrolables en el túnel estrecho y descarriló violentamente en una curva, derribando los cuadros de acero de sostenimiento y provocando el derrumbe masivo del techo rocoso sobre los propios vagones aplastados, con un saldo de 7 fallecidos y 40 heridos graves.",
            "La investigación del Servicio de Minas británico demostró que los frenos de carril tenían un mantenimiento deficiente y holguras excesivas, forzando la adopción de frenos automáticos redundantes de carril, velocímetros con corte autónomo de tracción e inspección no destructiva de cables."
        ],
        "puntosClave": [
            "Falla mecánica y desajuste por mantenimiento deficiente en las zapatas del sistema de frenado de emergencia.",
            "Velocidad excesiva por embalamiento en planos inclinados subterráneos sin sistemas de corte autónomo de energía.",
            "Impacto y derribo de cuadros de sostenimiento estructural de la galería que desató el colapso del macizo rocoso.",
            "Exigencia de ensayos no destructivos periódicos y certificación redundante en equipos de transporte de personal."
        ],
        "pregunta": "¿Se auditan los sistemas de transporte de personal auxiliar con el mismo rigor y mantenimiento preventivo que los equipos de producción primaria?",
        "fuente": "UK Health and Safety Executive (HSE Mining Inspectorate Report on the Bentley Colliery Manriding Train Accident)"
    },
    {
        "id": "2027-216",
        "fecha": "04 AGOSTO",
        "fechaPublicacion": "2027-08-04",
        "expediente": "#216 (2027)",
        "carpeta": "2014-08-04-colapso-presa-relaves-mount-polley-arcilla-glaciar",
        "titular": "LA BRECHA DEL DIQUE: EL COLAPSO DE MOUNT POLLEY",
        "palabraResaltada": "BRECHA",
        "subtitulo": "Ruptura de presa de relaves mineros por cizallamiento profundo en estrato de arcilla glacial basal no detectado.",
        "etiquetaImagen": "GEOTECNIA · PRESAS DE RELAVES MINEROS",
        "tipoRiesgo": "Estabilidad Geomecánica y Gestión de Pasivos Mineros",
        "parrafos": [
            "El 4 de agosto de 2014, la presa de relaves de la mina de cobre y oro Mount Polley en Columbia Británica, Canadá, colapsó repentinamente en un tramo de 400 metros de dique, liberando 25 millones de metros cúbicos de agua de proceso y sedimentos tóxicos hacia el lago Quesnel y la cuenca fluvial.",
            "El panel independiente de expertos dictaminó que la falla no se debió a sobrellenado por lluvias, sino a una omisión crítica en el estudio geotécnico de cimentación: una capa débil de arcilla glacial preconsolidada a 8 metros bajo el dique no fue caracterizada y falló por cizallamiento ante recrecimientos empinados.",
            "Aunque no hubo pérdidas humanas, el impacto ambiental y reputacional fue inmenso. El desastre impulsó la creación del Estándar Global de Gestión de Relaves Mineros (GISTM), la supervisión obligatoria por paneles de expertos independientes y el abandono progresivo de presas con agua libre."
        ],
        "puntosClave": [
            "Falla en la caracterización geomecánica del subsuelo al omitir un estrato basal de arcilla glacial precortada.",
            "Recrecimientos sucesivos del dique con taludes pronunciados que superaron la resistencia al corte del cimiento.",
            "Ausencia de instrumentación piezométrica de cuerda vibrante en tiempo real en los sectores críticos de la presa.",
            "Implementación del Estándar Global de Gestión de Relaves con auditorías técnicas independientes vinculantes."
        ],
        "pregunta": "¿Se somete el diseño y recrecimiento de sus depósitos de residuos mineros o industriales a revisión ciega por expertos externos independientes?",
        "fuente": "Independent Expert Engineering Investigation and Review Panel (Mount Polley Tailings Dam Failure Report)"
    },
    {
        "id": "2027-217",
        "fecha": "05 AGOSTO",
        "fechaPublicacion": "2027-08-05",
        "expediente": "#217 (2027)",
        "carpeta": "1949-08-05-incendio-forestal-mann-gulch-trampa-de-fuego",
        "titular": "EL FUEGO DE ESCAPE: LA TRAGEDIA DE MANN GULCH",
        "palabraResaltada": "ESCAPE",
        "subtitulo": "Atrapamiento mortal de 13 brigadistas paracaidistas en una tormenta ígnea: nacimiento de los Diez Órdenes de Combate.",
        "etiquetaImagen": "RESPUESTA A EMERGENCIAS · COMBATE FORESTAL",
        "tipoRiesgo": "Gestión de Riesgos en Emergencias, Comportamiento del Fuego y Liderazgo",
        "parrafos": [
            "El 5 de agosto de 1949, en el cañón de Mann Gulch, Montana, 15 bomberos paracaidistas (smokejumpers) del Servicio Forestal de los Estados Unidos combatían un incendio forestal cuando un súbito cambio de viento y temperaturas extremas desató una tormenta de fuego que avanzó a 900 metros por minuto.",
            "Atrapados en una ladera empinada, el capataz Wag Dodge encendió un fuego intencional de escape hacia adelante y ordenó a su equipo refugiarse sobre las cenizas quemadas; sin embargo, en medio del pánico y el rugido infernal, sus hombres continuaron corriendo hacia la cima y 13 de ellos fueron alcanzados y calcinados.",
            "La tragedia revolucionó la ciencia forestal y la seguridad en emergencias. Dio origen a los Diez Órdenes Estándar de Combate de Incendios, los refugios portátiles de aluminio de supervivencia y la estricta doctrina de mantener siempre vigías, rutas de escape y zonas de seguridad verificadas."
        ],
        "puntosClave": [
            "Velocidad explosiva de propagación del fuego alimentada por combustible fino seco, pendiente ascendente y viento.",
            "Colapso de la comunicación y del liderazgo en situaciones de pánico extremo y estrés biológico incontrolado.",
            "Técnica pionera del fuego de escape (escape fire) para eliminar combustible vegetal frente al avance del frente ígneo.",
            "Creación de las Dieciocho Situaciones de Alerta y protocolos LCES (Lookout, Communication, Escape routes, Safety zones)."
        ],
        "pregunta": "¿Tienen sus brigadistas de emergencia claramente definidas y libres de obstáculos sus rutas de escape y zonas de seguridad antes de intervenir?",
        "fuente": "U.S. Forest Service (USDA, The Mann Gulch Fire: A Tragedy and Its Lessons by Richard C. Rothermel)"
    },
    {
        "id": "2027-218",
        "fecha": "06 AGOSTO",
        "fechaPublicacion": "2027-08-06",
        "expediente": "#218 (2027)",
        "carpeta": "1997-08-06-vuelo-korean-air-801-cfit-colina-nimitz-guam",
        "titular": "IMPACTO EN LA COLINA: EL VUELO KOREAN AIR 801",
        "palabraResaltada": "COLINA",
        "subtitulo": "Boeing 747 estrellado en Nimitz Hill durante aproximación nocturna con lluvia: colapso de CRM y senda ILS inoperativa.",
        "etiquetaImagen": "AVIACIÓN COMERCIAL · CFIT & CRM",
        "tipoRiesgo": "Vuelo Controlado contra el Terreno (CFIT) y Asertividad en Cabina",
        "parrafos": [
            "El 6 de agosto de 1997, el vuelo 801 de Korean Air, un Boeing 747-300 con 254 ocupantes, se estrelló en la ladera boscosa de Nimitz Hill durante una aproximación nocturna bajo lluvia torrencial al aeropuerto de Guam, cobrando la vida de 228 personas en un siniestro clásico de vuelo controlado contra el terreno.",
            "El transmisor de senda de planeo del ILS estaba fuera de servicio por mantenimiento, pero el capitán, severamente fatigado y confundido por señales parásitas de radiofaro, descendió a ciegas por debajo de las altitudes mínimas de seguridad. El copiloto advirtió el peligro pero no intervino con la firmeza requerida por sumisión jerárquica.",
            "El software de alerta de altitud mínima del radar de tierra había sido modificado incorrectamente bloqueando las alarmas acústicas. El desastre obligó a reformar radicalmente la cultura de mando en aerolíneas, adoptar CRM asertivo obligatorio e instalar sistemas EGPWS tridimensionales en flotas mundiales."
        ],
        "puntosClave": [
            "Descenso prematuro y continuado por debajo de la altitud mínima de descenso (MDA) sin referencias visuales de pista.",
            "Atenuación severa del cuestionamiento operativo (cockpit gradient) por cultura de respeto excesivo al comandante.",
            "Falla en la gestión del cambio técnico al deshabilitar incorrectamente alarmas sonoras de altitud mínima en el radar de tierra.",
            "Despliegue global obligatorio de sistemas de advertencia de proximidad al terreno mejorados (EGPWS) con mapas satelitales."
        ],
        "pregunta": "¿Fomenta su organización una cultura de seguridad donde cualquier subordinado puede frenar una maniobra crítica si detecta un desvío evidente de parámetros?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-00/01, Korean Air Flight 801 Aircraft Accident Report)"
    },
    {
        "id": "2027-219",
        "fecha": "07 AGOSTO",
        "fechaPublicacion": "2027-08-07",
        "expediente": "#219 (2027)",
        "carpeta": "1956-08-07-explosion-camiones-dinamita-cali-colombia",
        "titular": "DETONACIÓN EN LA CIUDAD: LA CATÁSTROFE DE CALI",
        "palabraResaltada": "DETONACIÓN",
        "subtitulo": "Estallido masivo de 42 toneladas de dinamita en camiones militares estacionados en el centro urbano con más de 1.000 muertos.",
        "etiquetaImagen": "SUSTANCIAS PELIGROSAS · TRANSPORTE DE EXPLOSIVOS",
        "tipoRiesgo": "Logística, Almacenamiento y Zonificación de Mercancías Peligrosas",
        "parrafos": [
            "El 7 de agosto de 1956, en Cali, Colombia, una caravana de siete camiones militares cargados con 42 toneladas de dinamita gelatinosa y municiones estacionados en la estación de trenes en pleno centro de la ciudad estalló en una detonación colosal que pulverizó 41 manzanas y dejó un cráter de 25 metros de profundidad.",
            "El convoy provenía del puerto de Buenaventura y en lugar de ser resguardado en polvorines periféricos seguros, fue parqueado en un área densamente poblada mientras los conductores descansaban. La inestabilidad térmica por el calor, el sobrecalentamiento mecánico o un disparo accidental detonaron la carga en masa.",
            "La catástrofe causó más de 1.200 muertos y 4.000 heridos. El siniestro marcó la creación de normativas estrictas para el transporte terrestre de explosivos, prohibiendo su circulación o detención en zonas urbanas y exigiendo polvorines subterráneos certificados con distancias de seguridad innegociables."
        ],
        "puntosClave": [
            "Estacionamiento negligente de vehículos con explosivos masivos en entramados urbanos de alta densidad demográfica.",
            "Inestabilidad química de dinamitas y nitrocelulosa expuestas a vibraciones mecánicas y altas temperaturas ambientales.",
            "Falta total de planes de contingencia, escolta técnica especializada y rutas perimetrales de transporte de materiales clase 1.",
            "Establecimiento de tablas de distancias de seguridad (Quantity-Distance) para almacenamiento y movilización de explosivos."
        ],
        "pregunta": "¿Se respeta estrictamente la prohibición de estacionar o transitar con vehículos que transportan sustancias peligrosas dentro de instalaciones no acondicionadas?",
        "fuente": "Alcaldía Mayor de Cali & Archivo Histórico de la Cruz Roja Colombiana (Memoria Técnica de la Tragedia del 7 de Agosto)"
    },
    {
        "id": "2027-220",
        "fecha": "08 AGOSTO",
        "fechaPublicacion": "2027-08-08",
        "expediente": "#220 (2027)",
        "carpeta": "1975-08-08-colapso-presa-banqiao-tifon-nina-catastrofe-hidraulica",
        "titular": "EL DIQUE ROTO POR EL TIFÓN: EL COLAPSO DE BANQIAO",
        "palabraResaltada": "DIQUE",
        "subtitulo": "Ruptura en cascada de 62 presas tras lluvias récord del tifón Nina: el mayor desastre estructural hidráulico de la historia.",
        "etiquetaImagen": "INGENIERÍA HIDRÁULICA · SEGURIDAD DE REPRESAS",
        "tipoRiesgo": "Cálculo Hidrológico, Capacidad de Aliviaderos y Resiliencia Estructural",
        "parrafos": [
            "El 8 de agosto de 1975, en la provincia de Henan, China, el tifón Nina descargó más de 1.000 milímetros de lluvia en tres días sobre las cuencas de los ríos Huai y Ru, provocando el colapso catastrófico de la presa de Banqiao y la de Shimantan, desencadenando la ruptura en cascada de 62 represas aguas abajo.",
            "La presa de Banqiao había sido construida reduciendo sus compuertas de aliviadero originales de doce a solo cinco por ahorros de coste. El agua superó la corona del dique erosionando el talud exterior de tierra hasta que la estructura colapsó, liberando una ola de 10 metros que borró del mapa decenas de condados.",
            "Murieron ahogadas 26.000 personas en el impacto inicial y más de 140.000 por epidemias y hambruna posteriores. La catástrofe consagró el estándar internacional de la Crecida Máxima Probable (CMP) y la exigencia de aliviaderos de emergencia redundantes capaces de resistir eventos hidrológicos milenarios."
        ],
        "puntosClave": [
            "Reducción antitécnica del número de compuertas de alivio durante la fase constructiva para reducir costes de obra.",
            "Caudal de entrada milenario que superó ampliamente la capacidad de diseño hidrológico y desbordó la corona del dique.",
            "Colapso por erosión regresiva externa en terraplenes de materiales sueltos desprovistos de protección contra sobrevertido.",
            "Adopción obligatoria de la Crecida Máxima Probable (PMF) y compuertas de descarga libre de emergencia en presas de embalse."
        ],
        "pregunta": "¿Están sus infraestructuras críticas diseñadas para resistir eventos climáticos extremos con períodos de retorno extraordinarios?",
        "fuente": "Ministry of Water Resources of the People's Republic of China & Hydrological Analysis of the August 1975 Flood Disaster"
    },
    {
        "id": "2027-221",
        "fecha": "09 AGOSTO",
        "fechaPublicacion": "2027-08-09",
        "expediente": "#221 (2027)",
        "carpeta": "2004-08-09-ruptura-tuberia-vapor-central-nuclear-mihama-3-japon",
        "titular": "VAPOR A PRESIÓN: LA RUPTURA TUBULAR DE MIHAMA 3",
        "palabraResaltada": "PRESIÓN",
        "subtitulo": "Ruptura violenta de tubería secundaria de condensado por corrosión-erosión FAC en central nuclear con 5 muertos.",
        "etiquetaImagen": "ENERGÍA NUCLEAR · CORROSIÓN ASISTIDA POR FLUJO",
        "tipoRiesgo": "Integridad Mecánica de Tuberías y Gestión de Activos Críticos",
        "parrafos": [
            "El 9 de agosto de 2004, en la central nuclear Mihama de Fukui, Japón, una tubería principal de condensado secundario de 55 centímetros de diámetro reventó súbitamente en la sala de turbinas de la Unidad 3, expulsando una nube letal de vapor a 140 grados centígrados y 10 bares de presión sobre operarios de mantenimiento.",
            "Cinco trabajadores murieron abrasados y seis sufrieron quemaduras graves. La pared de acero al carbono de 10 milímetros se había adelgazado por corrosión asistida por flujo (FAC) hasta apenas 1,4 milímetros. Debido a una omisión administrativa en el plan de mantenimiento, ese tramo jamás había sido medido en 28 años de servicio.",
            "El siniestro no liberó radiación al ser del circuito secundario, pero conmocionó a la industria energética mundial. Impuso modelos computacionales predictivos obligatorios de desgaste FAC, mapeos ultrasónicos sistemáticos de espesores en tuberías y el reemplazo de aceros al carbono por aleaciones de cromo-molibdeno."
        ],
        "puntosClave": [
            "Adelgazamiento extremo de la pared de acero por corrosión-erosión acelerada asistida por flujo turbulento (FAC).",
            "Falla administrativa en la base de datos de mantenimiento que dejó un tramo crítico sin inspeccionar durante 28 años.",
            "Expulsión instantánea de vapor saturado a alta presión en un recinto confinado ocupado por cuadrillas de contratistas.",
            "Programas predictivos obligatorios de medición de espesores con ultrasonido y sustitución por aleaciones resistentes al desgaste."
        ],
        "pregunta": "¿Garantiza su plan de inspección técnica que el cien por ciento de las líneas presurizadas críticas sean medidas periódicamente sin puntos ciegos?",
        "fuente": "Japan Nuclear and Industrial Safety Agency (NISA Investigation Report on the Pipe Rupture Accident at Mihama Unit 3)"
    },
    {
        "id": "2027-222",
        "fecha": "10 AGOSTO",
        "fechaPublicacion": "2027-08-10",
        "expediente": "#222 (2027)",
        "carpeta": "1903-08-10-incendio-metro-paris-estacion-couronnes-humo-asfixia",
        "titular": "ASFIXIA EN EL TÚNEL: EL INCENDIO DEL METRO DE PARÍS",
        "palabraResaltada": "ASFIXIA",
        "subtitulo": "Cortocircuito en tren de madera, corte total de iluminación y asfixia masiva en la estación Couronnes con 84 muertos.",
        "etiquetaImagen": "TRANSPORTE SUBTERRÁNEO · SEGURIDAD CONTRA HUMOS",
        "tipoRiesgo": "Sistemas Eléctricos, Materiales Ignífugos y Evacuación Subterránea",
        "parrafos": [
            "El 10 de agosto de 1903, en la red del metro de París, Francia, un convoy de madera de la Línea 2 sufrió un cortocircuito en su motor de tracción. En lugar de evacuarlo, se decidió empujarlo con otro tren hacia el final de la línea, propagando un incendio de proporciones dantescas dentro del túnel subterráneo.",
            "Al llegar a la estación Couronnes, el humo denso y tóxico inundó los andenes abarrotados. El cortocircuito provocó un fallo general en la red eléctrica, apagando las luces y sumiendo la estación en oscuridad total. Los viajeros buscaron la única escalera de salida, pero el tiro de chimenea los asfixió en masa.",
            "Ochenta y cuatro personas murieron sofocadas en los andenes. La catástrofe obligó a sustituir inmediatamente todos los vagones de madera por carrocerías metálicas ignífugas, separar de forma independiente los circuitos de tracción e iluminación de emergencia y construir al menos dos salidas por estación con ventilación forzada."
        ],
        "puntosClave": [
            "Decisión operativa errónea de remolcar un tren averiado con fuego activo a lo largo de túneles subterráneos transitados.",
            "Uso de vagones de madera barnizada altamente combustibles que generaron concentraciones letales de monóxido de carbono.",
            "Corte general de suministro eléctrico que anuló la iluminación de la estación y desató el pánico masivo en la penumbra.",
            "Sustitución universal por convoyes metálicos ignífugos, doble acometida eléctrica y ventilación reversible anti-humo."
        ],
        "pregunta": "¿Disponen sus instalaciones subterráneas o confinadas de circuitos de iluminación de emergencia independientes de la red principal de fuerza?",
        "fuente": "Régie Autonome des Transports Parisiens (RATP Historical Archive, Le Drame de la Station Couronnes de 1903)"
    },
    {
        "id": "2027-223",
        "fecha": "11 AGOSTO",
        "fechaPublicacion": "2027-08-11",
        "expediente": "#223 (2027)",
        "carpeta": "1979-08-11-colision-aerea-dniprodzerzhynsk-dos-tu134-controladores",
        "titular": "CRUCE CIEGO EN EL CIELO: LA COLISIÓN DE DNIPRODZERZHYNSK",
        "palabraResaltada": "CRUCE",
        "subtitulo": "Choque aéreo de dos Tupolev Tu-134 por error de cálculo de controladores aéreos novatos y frecuencias de radio saturadas.",
        "etiquetaImagen": "CONTROL DE TRÁNSITO AÉREO · FACTORES HUMANOS",
        "tipoRiesgo": "Gestión del Tráfico Aéreo (ATC), Saturación Operativa y Colación por Radio",
        "parrafos": [
            "El 11 de agosto de 1979, sobre Dniprodzerzhynsk, Unión Soviética (actual Ucrania), dos reactores Tupolev Tu-134 de Aeroflot con 178 ocupantes colisionaron en pleno vuelo a 8.400 metros de altitud en medio de nubes densas. Entre los pasajeros se encontraba el plantel completo del equipo de fútbol profesional Pakhtakor.",
            "El sector de radar estaba saturado por desvíos de ruta para un vuelo oficial. Un controlador en prácticas de 20 años cometió un error de cálculo de tiempos de cruce. Cuando el supervisor intentó intervenir para ordenar un ascenso, la confirmación verbal fue emitida por un tercer avión en la misma frecuencia sin que los pilotos en peligro se enteraran.",
            "Todos los ocupantes murieron. El siniestro impuso la exigencia estricta de colación (readback) mandatoria con número de vuelo, prohibió asignar sectores críticos a personal sin supervisión senior continua y sentó las bases operativas que motivaron el desarrollo universal del sistema anticolisión TCAS."
        ],
        "puntosClave": [
            "Asignación de un sector de radar extremadamente congestionado a un controlador novato sin acompañamiento directo.",
            "Saturación de frecuencias de radio que propició la interferencia y colación indebida por parte de otra aeronave no involucrada.",
            "Falta de lectura cruzada obligatoria y confirmación inequívoca del identificador de vuelo antes de autorizar maniobras.",
            "Necesidad de barreras automatizadas de seguridad a bordo independientes del factor humano en los centros de control terrestre."
        ],
        "pregunta": "¿Se verifica en sus comunicaciones operativas críticas la repetición obligatoria y exacta del mensaje antes de iniciar maniobras de alto riesgo?",
        "fuente": "Soviet Ministry of Civil Aviation (Gosaviaandzor Accident Investigation Dossier on the 1979 Dniprodzerzhynsk Mid-Air Collision)"
    },
    {
        "id": "2027-224",
        "fecha": "12 AGOSTO",
        "fechaPublicacion": "2027-08-12",
        "expediente": "#224 (2027)",
        "carpeta": "2000-08-12-explosion-torpedo-peroxido-submarino-kursk-mar-barents",
        "titular": "DETONACIÓN EN LA PROA: EL HUNDIMIENTO DEL KURSK",
        "palabraResaltada": "PROA",
        "subtitulo": "Fuga de peróxido de hidrógeno en torpedo, explosión en masa de ojivas y hundimiento del submarino nuclear Kursk con 118 tripulantes.",
        "etiquetaImagen": "INDUSTRIA NAVAL MILITAR · QUÍMICA DE PROPULSORES",
        "tipoRiesgo": "Incompatibilidad Química, Reacciones Exotérmicas y Salvamento Submarino",
        "parrafos": [
            "El 12 de agosto de 2000, durante maniobras de combate en el mar de Barents, el submarino nuclear ruso K-141 Kursk de 16.000 toneladas se hundió a 108 metros de profundidad tras registrar dos violentas explosiones submarinas que destrozaron la proa y mataron a sus 118 tripulantes.",
            "La investigación demostró que un torpedo de prueba presentó una fuga de peróxido de hidrógeno de alta concentración (HTP). Al entrar en contacto con catalizadores de cobre e impurezas metálicas, sufrió una descomposición violenta que desató un fuego feroz y detonó cinco ojivas de combate dos minutos después.",
            "Veintitrés tripulantes sobrevivieron horas en el noveno compartimento, pero retrasos burocráticos sellaron su destino. El desastre llevó a retirar definitivamente los torpedos impulsados por peróxido concentrado y aceleró los tratados internacionales de cooperación de rescate sin barreras de confidencialidad militar."
        ],
        "puntosClave": [
            "Inestabilidad química y descomposición exotérmica descontrolada del peróxido de hidrógeno ante impurezas metálicas.",
            "Falla de soldaduras por fatiga o corrosión en recipientes de alta presión sometidos a esfuerzos mecánicos navales.",
            "Detonación secundaria por simpatía de munición de guerra almacenada contigua a zonas de alto riesgo térmico.",
            "Retiro universal de agentes propulsores altamente reactivos en favor de químicas estables e inertes en sistemas submarinos."
        ],
        "pregunta": "¿Se evalúan rigurosamente las incompatibilidades químicas y riesgos de descomposición violenta de fluidos reactivos en sus procesos?",
        "fuente": "Office of the Prosecutor General of the Russian Federation & International Kursk Recovery Investigation Commission"
    },
    {
        "id": "2027-225",
        "fecha": "13 AGOSTO",
        "fechaPublicacion": "2027-08-13",
        "expediente": "#225 (2027)",
        "carpeta": "2007-08-13-colapso-puente-tuojiang-hunan-desencofrado-prematuro",
        "titular": "DESENCOFRADO PREMATURO: EL COLAPSO DEL PUENTE TUOJIANG",
        "palabraResaltada": "DESENCOFRADO",
        "subtitulo": "Derrumbe progresivo de puente de mampostería de 320 metros por retiro apresurado de cimbras y hormigón sin curar con 64 muertos.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · CONSTRUCCIÓN DE PUENTES",
        "tipoRiesgo": "Procedimientos Constructivos, Calidad de Materiales y Supervisión de Obra",
        "parrafos": [
            "El 13 de agosto de 2007, en Fenghuang, provincia de Hunan, China, un puente de cuatro arcos sobre el río Tuojiang de 320 metros de longitud colapsó en segundos mientras más de 100 obreros desmontaban los andamios y la cimbra de soporte bajo los arcos para acelerar la inauguración de la obra pública.",
            "Sesenta y cuatro trabajadores murieron aplastados por toneladas de escombros de mampostería. La investigación determinó que los contratistas utilizaron hormigón con áridos de mala calidad y retiraron las cimbras de apoyo antes de que el concreto alcanzara su resistencia de diseño, provocando la fractura por flexión del arco principal.",
            "La prisa política por inaugurar la estructura antes del Día Nacional llevó a omitir los controles técnicos elementales. La catástrofe derivó en condenas penales a 24 funcionarios e ingenieros y la prohibición estricta de desencofrar estructuras de arco sin ensayos certificados de probetas in situ."
        ],
        "puntosClave": [
            "Desencofrado y retiro asimétrico prematuro de cimbras de soporte sin verificar el fraguado completo del hormigón.",
            "Uso de materias primas deficientes y arena con alto contenido de finos de arcilla que degradaron la matriz aglomerante.",
            "Presión comercial y política por acortar cronogramas constructivos sacrificando la rigurosidad técnica de los ensayos.",
            "Exigencia de ensayos destructivos certificados in situ antes de autorizar la transferencia de cargas a la estructura propia."
        ],
        "pregunta": "¿Se respetan de forma estricta los tiempos técnicos de curado y secado en sus proyectos de ingeniería, sin ceder ante presiones de plazo?",
        "fuente": "State Administration of Work Safety of China (Investigation Report on the Fenghuang Bridge Collapse in Hunan Province)"
    },
    {
        "id": "2027-226",
        "fecha": "14 AGOSTO",
        "fechaPublicacion": "2027-08-14",
        "expediente": "#226 (2027)",
        "carpeta": "2018-08-14-colapso-viaducto-polcevera-puente-morandi-genova-corrosion",
        "titular": "CORROSIÓN BAJO EL HORMIGÓN: EL COLAPSO DEL PUENTE MORANDI",
        "palabraResaltada": "CORROSIÓN",
        "subtitulo": "Fractura súbita de tirante de hormigón pretensado degradado por corrosión oculta durante tormenta en Génova con 43 muertos.",
        "etiquetaImagen": "INGENIERÍA CIVIL · INTEGRIDAD ESTRUCTURAL DE PUENTES",
        "tipoRiesgo": "Mantenimiento Predictivo, Ensayos No Destructivos y Gestión Concesional",
        "parrafos": [
            "El 14 de agosto de 2018, en Génova, Italia, durante una tormenta de verano, el viaducto Polcevera (Puente Morandi) colapsó catastróficamente al fracturarse el tirante sur del pilar 9, arrojando 210 metros de autopista desde 45 metros de altura sobre vías de tren y naves fabriles, cobrando la vida de 43 personas.",
            "El diseño de Morandi de la década de 1960 ocultaba los cables de acero dentro de vainas de mortero pretensado. A lo largo de cinco décadas de tráfico pesado y exposición a aerosoles marinos, el agua con cloruros penetró por microfisuras corroyendo más del 70% de la sección de los alambres sin que se ejecutaran las reparaciones alertadas.",
            "La tragedia derivó en juicios penales masivos contra directivos de la concesionaria por anteponer los dividendos financieros a la seguridad estructural. Consagró la regla global de no diseñar elementos críticos no redundantes e impuso sensores de fibra óptica y reflectometría electromagnética en puentes atirantados."
        ],
        "puntosClave": [
            "Diseño estructural sin redundancia donde la falla de un solo tirante desencadena el colapso progresivo de la luz completa.",
            "Corrosión oculta severa de cables de acero de pretensado embebidos en hormigón que impedía la inspección visual directa.",
            "Aplazamiento sistemático de intervenciones de refuerzo estructural por parte de la empresa concesionaria privada.",
            "Adopción obligatoria de monitorización estructural continua mediante sensores de deformación y ensayos no destructivos avanzados."
        ],
        "pregunta": "¿Dispone su organización de un inventario de activos críticos no redundantes cuya falla pueda desencadenar un colapso catastrófico?",
        "fuente": "Procura della Repubblica di Genova & Commissione Ispettiva del Ministero delle Infrastrutture e dei Trasporti (Crollo Ponte Morandi)"
    },
    {
        "id": "2027-227",
        "fecha": "15 AGOSTO",
        "fechaPublicacion": "2027-08-15",
        "expediente": "#227 (2027)",
        "carpeta": "1985-08-15-choque-trenes-flaujac-via-unica-error-bloqueo",
        "titular": "VÍA ÚNICA SIN BLOQUEO: LA COLISIÓN DE FLAUJAC",
        "palabraResaltada": "BLOQUEO",
        "subtitulo": "Choque frontal de trenes en vía única por error humano en cantonamiento telefónico manual y falta de radioteléfono con 35 muertos.",
        "etiquetaImagen": "TRANSPORTE FERROVIARIO · SISTEMAS DE BLOQUEO",
        "tipoRiesgo": "Sistemas de Señalización Ferroviaria y Barreras de Ingeniería a Prueba de Fallos",
        "parrafos": [
            "El 15 de agosto de 1985, cerca de Flaujac, Francia, un tren correo nocturno y un autorrail de pasajeros de la SNCF chocaron de frente a 80 kilómetros por hora en una vía única cerrada por trincheras de roca. Treinta y cinco personas murieron y más de 120 sufrieron heridas graves al incrustarse los coches de cabeza.",
            "La investigación reveló que el jefe de estación de Assier despachó el autorrail sin recibir la confirmación telefónica de vía libre desde la estación contigua de Gramat, donde ya circulaba el tren correo en sentido contrario. Al percatarse de su error, no existía radio en cabina ni sistemas automáticos para detener los trenes en marcha.",
            "La tragedia demostró la inviabilidad de confiar la seguridad en vía única a la memoria humana sin barreras técnicas. Forzó a la SNCF a desterrar el bloqueo manual en favor del Bloqueo Automático Luminoso, equipar todas las locomotoras con radioteléfonos tierra-tren e implantar el frenado automático de emergencia KVB."
        ],
        "puntosClave": [
            "Dependencia exclusiva de la memoria y comunicaciones telefónicas verbales en la gestión de cruces en vía única.",
            "Inexistencia de sistemas de comunicación por radioteléfono entre los jefes de estación y las cabinas de tracción en marcha.",
            "Carencia de balizas o paradas automáticas de tren en vía para corregir despachos no autorizados en señales de peligro.",
            "Automatización total del cantonamiento e implantación universal de sistemas de control continuo de velocidad y frenado KVB."
        ],
        "pregunta": "¿Depende la seguridad de sus procesos críticos de la memoria y confirmación verbal entre operarios sin un enclavamiento físico automático?",
        "fuente": "Ministère des Transports de France (Rapport de la Commission d'Enquête sur la Collision Ferroviaire de Flaujac)"
    },
    {
        "id": "2027-228",
        "fecha": "16 AGOSTO",
        "fechaPublicacion": "2027-08-16",
        "expediente": "#228 (2027)",
        "carpeta": "1987-08-16-vuelo-northwest-255-despegue-sin-flaps-breaker-detroit",
        "titular": "DESPEGUE SIN FLAPS: LA TRAGEDIA DEL VUELO NORTHWEST 255",
        "palabraResaltada": "DESPEGUE",
        "subtitulo": "MD-82 estrellado tras despegue por omisión de flaps y desconexión eléctrica de la alarma TOWS en Detroit con 156 muertos.",
        "etiquetaImagen": "AVIACIÓN COMERCIAL · LISTAS DE CHEQUEO & TOWS",
        "tipoRiesgo": "Disciplina Operacional, Factores Humanos y Sistemas de Advertencia Crítica",
        "parrafos": [
            "El 16 de agosto de 1987, el vuelo 255 de Northwest Airlines, un McDonnell Douglas MD-82 que despegaba de Detroit hacia Phoenix con 155 ocupantes, no logró ganar sustentación al despegar de la pista, balanceó violentamente las alas, chocó contra luminarias y un paso sobre nivel y estalló en llamas.",
            "Fallecieron 156 personas (154 a bordo y dos en tierra), sobreviviendo milagrosamente una niña. La NTSB dictaminó que los pilotos, distraídos por cambios de pista, omitieron la lista de chequeo de rodaje y despegaron sin flaps ni slats. Para colmo, el disyuntor eléctrico de la alarma sonora TOWS estaba abierto y no sonó.",
            "La catástrofe consagró la regla de la cabina estéril durante el rodaje y la obligatoriedad de comprobaciones cruzadas y redundantes de la posición de los flaps antes de ingresar a pista, además de diseñar alarmas TOWS inviolables con chequeos previos mandatorios."
        ],
        "puntosClave": [
            "Omisión flagrante de la lista de verificación de rodaje por distracciones de cabina y cambios de asignación de pista.",
            "Despegue inadvertido en configuración aerodinámica limpia (sin flaps ni slats) que impidió la sustentación del avión.",
            "Inoperatividad del sistema de alarma sonora de despegue incorrecto (TOWS) debido a un interruptor de circuito desenergizado.",
            "Doctrina inquebrantable de cabina estéril y verificación física cruzada e independiente de superficies de hipersustentación."
        ],
        "pregunta": "¿Se ejecutan las listas de verificación en su trabajo con verificación física paso a paso, sin marcar casillas por mera rutina?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-88/05, Northwest Airlines Flight 255 Accident Report)"
    },
    {
        "id": "2027-229",
        "fecha": "17 AGOSTO",
        "fechaPublicacion": "2027-08-17",
        "expediente": "#229 (2027)",
        "carpeta": "1993-08-18-vuelo-american-international-808-fatiga-extrema-guantanamo",
        "titular": "FATIGA EN LA NOCHE: EL VUELO AIA 808 EN GUANTÁNAMO",
        "palabraResaltada": "FATIGA",
        "subtitulo": "Entrada en pérdida de un DC-8 de carga en viraje cerrado tras 24 horas continuas de servicio: reforma global de límites de fatiga FTL.",
        "etiquetaImagen": "FACTORES HUMANOS · GESTIÓN DEL RIESGO DE FATIGA",
        "tipoRiesgo": "Fatiga Laboral, Ritmos Circadianos y Límites de Tiempo de Servicio",
        "parrafos": [
            "El 18 de agosto de 1993, el vuelo 808 de American International Airways, un Douglas DC-8 de carga con tres tripulantes, se estrelló en aproximación visual a la base de Guantánamo, Cuba. Al intentar un viraje muy escarpado a baja cota para evitar el espacio aéreo cubano, el avión entró en pérdida y se destruyó.",
            "Los tres tripulantes sobrevivieron con heridas graves. La NTSB concluyó que la causa primaria fue la degradación cognitiva y psicomotora extrema de la tripulación provocada por fatiga severa: llevaban más de 24 horas continuas de servicio tras múltiples escalas sin descanso adecuado, perdiendo la noción de velocidad y alabeo.",
            "El capitán sufrió fijación de canal en la luz estroboscópica de pista mientras el copiloto, también agotado, no tomó los mandos. El siniestro marcó la reforma integral de las normativas de limitación del tiempo de vuelo y servicio (FTL) y el nacimiento de los Sistemas de Gestión del Riesgo de Fatiga (FRMS)."
        ],
        "puntosClave": [
            "Jornada laboral abusiva que superó las 24 horas de vigilia ininterrumpida con descanso fragmentado insuficiente.",
            "Fijación de canal cognitiva (efecto túnel) del comandante sobre una referencia visual exterior desatendiendo la instrumentación.",
            "Degradación del juicio crítico y de la capacidad de respuesta motora inducida por deudas acumuladas de sueño biológico.",
            "Establecimiento obligatorio de Sistemas de Gestión del Riesgo de Fatiga (FRMS) basados en biomodelos de ritmos circadianos."
        ],
        "pregunta": "¿Dispone su empresa de políticas formales que prohíban la realización de tareas críticas a trabajadores con turnos prolongados o deudas de sueño?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-94/04, American International Airways Flight 808 Accident Report)"
    },
    {
        "id": "2027-230",
        "fecha": "18 AGOSTO",
        "fechaPublicacion": "2027-08-18",
        "expediente": "#230 (2027)",
        "carpeta": "1968-08-18-alud-rio-hida-autobuses-tifon-terreno-inestable-japon",
        "titular": "EL ALUD EN LA CORRIENTE: EL DESASTRE DEL RÍO HIDA",
        "palabraResaltada": "CORRIENTE",
        "subtitulo": "Deslizamiento masivo de ladera que arrastró dos autobuses turísticos al río embravecido durante tifón con 104 muertos.",
        "etiquetaImagen": "GESTIÓN VIAL · RIESGOS GEOMORFOLÓGICOS",
        "tipoRiesgo": "Ingeniería de Taludes, Alertas Hidrometeorológicas y Clausura Preventiva de Vías",
        "parrafos": [
            "El 18 de agosto de 1968, en Gifu, Japón, el tifón número siete desató lluvias torrenciales récord sobre la cuenca del río Hida. En la Ruta 41, un convoy turístico de 15 autobuses quedó varado en la madrugada por deslizamientos menores. Súbitamente, una avalancha masiva arrastró a dos de los autobuses al río desbordado.",
            "Ciento cuatro personas murieron ahogadas o aplastadas al ser arrastrados los vehículos varios kilómetros por la corriente violenta. La investigación reveló la falta de protocolos de cierre preventivo de carreteras ante precipitaciones extremas, habiendo permitido circular en laderas inestables bajo 50 milímetros por hora de lluvia.",
            "La tragedia transformó la gestión vial y la defensa civil en Japón: se estableció la regla innegociable de clausurar de forma preventiva las carreteras de montaña cuando la lluvia supere umbrales críticos de seguridad y se construyeron muros anclados y mallas de alta resistencia en todos los taludes viales del país."
        ],
        "puntosClave": [
            "Falta total de criterios preventivos para suspender el tránsito en carreteras de montaña ante lluvias récord.",
            "Inestabilidad geomorfológica severa de laderas empinadas saturadas por agua que desencadenó el alud masivo.",
            "Detención del convoy en una zona de alto riesgo geológico sin plan de evacuación ni refugio en centros seguros.",
            "Institucionalización de umbrales milimétricos obligatorios de lluvia acumulada para el cierre automático de vías terrestres."
        ],
        "pregunta": "¿Cuenta su plan logístico o de transporte con umbrales climáticos objetivos que ordenen suspender rutas antes de quedar atrapados?",
        "fuente": "Ministry of Construction of Japan & Gifu Prefectural Police Historical Archive (Hida River Bus Disaster Report)"
    },
    {
        "id": "2027-231",
        "fecha": "19 AGOSTO",
        "fechaPublicacion": "2027-08-19",
        "expediente": "#231 (2027)",
        "carpeta": "1980-08-19-vuelo-saudia-163-fuego-carga-evacuacion-demorada-riad",
        "titular": "FUEGO EN LA CARGA: LA EVACUACIÓN TRUNCADA DEL VUELO SAUDIA 163",
        "palabraResaltada": "EVACUACIÓN",
        "subtitulo": "Lockheed L-1011 aterrizado con éxito tras fuego en vuelo: demora en parar motores y evacuar con 301 muertos por humo tóxico.",
        "etiquetaImagen": "SEGURIDAD DE CABINA · EVACUACIÓN DE EMERGENCIA",
        "tipoRiesgo": "Procedimientos de Evacuación en Tierra, Toxicidad de Humos y Tiempo Crítico",
        "parrafos": [
            "El 19 de agosto de 1980, el vuelo 163 de Saudia, un trirreactor Lockheed L-1011 con 301 ocupantes que despegó de Riad, sufrió un incendio en su bodega de carga trasera C-3. A pesar de que el fuego destruyó mandos de cola y llenó la cabina de humo, los pilotos regresaron y aterrizaron el avión de manera impecable sobre la pista.",
            "Sin embargo, en lugar de frenar de inmediato y ordenar la evacuación instantánea por toboganes, el capitán rodó lentamente hacia una calle lateral demorando casi tres minutos y no apagó los motores al detenerse. Para cuando los bomberos forzaron una puerta 23 minutos después, los 301 ocupantes habían muerto asfixiados.",
            "Todos fallecieron por inhalación de monóxido de carbono y cianuro emitidos por la combustión de plásticos interiores. La tragedia forzó a OACI a exigir materiales ignífugos en tapicerías, paradas de motor inmediatas sobre pista ante fuego y la autoridad autónoma de los tripulantes de cabina para evacuar sin esperar al piloto."
        ],
        "puntosClave": [
            "Demora injustificada en ordenar la evacuación de emergencia inmediata sobre pista tras un aterrizaje con fuego activo.",
            "No apagar los motores tras detener la aeronave, lo que impidió el despliegue de toboganes y el acceso de los bomberos.",
            "Toxicidad extrema y rápida de los humos producidos por plásticos sintéticos tradicionales en interiores de cabina.",
            "Empoderamiento y entrenamiento autónomo de tripulantes de cabina para iniciar la evacuación inmediata ante peligro vital."
        ],
        "pregunta": "¿Tienen sus brigadas y personal de piso la autoridad y claridad operativa para evacuar de inmediato sin esperar autorizaciones de gerencia?",
        "fuente": "Presidency of Civil Aviation of Saudi Arabia & U.S. NTSB (Aircraft Accident Report Saudia Flight 163, HZ-AHK)"
    },
    {
        "id": "2027-232",
        "fecha": "20 AGOSTO",
        "fechaPublicacion": "2027-08-20",
        "expediente": "#232 (2027)",
        "carpeta": "1989-08-20-abordaje-buque-marchioness-draga-bowbelle-rio-tamesis",
        "titular": "PUNTO CIEGO EN EL AGUA: LA COLISIÓN DEL MARCHIONESS",
        "palabraResaltada": "CIEGO",
        "subtitulo": "Abordaje nocturno entre draga con ángulo muerto de 300 metros y barco de recreo en el Támesis con 51 muertos ahogados.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · VISIBILIDAD & NAVEGACIÓN",
        "tipoRiesgo": "Reglamento de Abordajes (COLREGs), Puntos Ciegos Náuticos y Comunicaciones",
        "parrafos": [
            "El 20 de agosto de 1989, en el río Támesis en Londres, la draga comercial Bowbelle de 2.600 toneladas embistió por popa y arrolló al buque de recreo Marchioness, que celebraba una fiesta con más de 130 jóvenes. El barco fue arrastrado bajo el casco de la draga y se hundió en 30 segundos, cobrando la vida de 51 personas.",
            "La investigación oficial de Lord Clarke y el MAIB demostró que la draga tenía un puente retrasado que creaba un punto ciego hacia proa de más de 300 metros navegando lastrada. Pese a ello, no disponía de un vigía de proa en contacto con el puente, no se coordinaban maniobras por el canal 14 de VHF y el radar costero tenía zonas ciegas.",
            "El desastre transformó la seguridad fluvial británica: obligó a disponer vigías de proa certificados en naves con visibilidad restringida, cámaras de televisión hacia ángulos muertos, lanchas de salvamento permanente en el Támesis y disciplina estricta de comunicaciones radiales en aguas restringidas."
        ],
        "puntosClave": [
            "Punto ciego visual de diseño de más de 300 metros hacia la proa navegando en un río estrecho de alta densidad de tráfico.",
            "Omisión del deber reglamentario de mantener un vigía visual de proa con comunicación directa con el timonel.",
            "Falta total de comunicación por radio VHF entre buques para anunciar maniobras de adelantamiento y cruce de puentes.",
            "Instalación de cámaras de circuito cerrado para eliminar puntos ciegos y creación de estaciones permanentes de rescate rápido."
        ],
        "pregunta": "¿Se identifican y neutralizan los ángulos muertos de visibilidad en los equipos móviles y vehículos pesados de su faena?",
        "fuente": "UK Marine Accident Investigation Branch (MAIB Report into the Collision between Marchioness and Bowbelle)"
    },
    {
        "id": "2027-233",
        "fecha": "21 AGOSTO",
        "fechaPublicacion": "2027-08-21",
        "expediente": "#233 (2027)",
        "carpeta": "1945-08-21-criticidad-harry-daghlian-nucleo-demonio-los-alamos",
        "titular": "EL BLOQUE RESBALADO: LA CRITICIDAD DE HARRY DAGHLIAN",
        "palabraResaltada": "CRITICIDAD",
        "subtitulo": "Manipulación manual de bloques reflectores sobre el Núcleo del Demonio en Los Álamos: dosis letal de radiación y fin de ensayos manuales.",
        "etiquetaImagen": "FÍSICA NUCLEAR · ACCIDENTES DE CRITICIDAD",
        "tipoRiesgo": "Seguridad Radiológica, Manipulación de Material Fisionable y Factor Humano",
        "parrafos": [
            "El 21 de agosto de 1945, en Los Álamos, Nuevo México, el físico Harry Daghlian construía manualmente un reflector de neutrones con bloques de carburo de tungsteno alrededor de la esfera de plutonio de 6,2 kilos conocida como el Núcleo del Demonio. Al colocar el último bloque, los detectores sonaron y el bloque se le resbaló sobre el núcleo.",
            "En una fracción de segundo, el sistema alcanzó masa crítica, produciendo un destello azulado y una onda masiva de calor y radiación gamma y neutrones. Con enorme coraje para proteger al guardia exterior, Daghlian derribó el bloque caliente con sus manos, pero absorbió una dosis letal de 510 rems, muriendo 25 días después.",
            "Nueve meses después, el físico Louis Slotin fallecería con el mismo núcleo en un ensayo manual idéntico. La tragedia forzó la prohibición absoluta de experimentos manuales con masas críticas, estableciendo que todo ensamblaje debe operarse por control remoto a distancia detrás de muros de hormigón y plomo."
        ],
        "puntosClave": [
            "Manipulación manual directa con destreza física de materiales fisionables al borde del estado crítico de reacción en cadena.",
            "Caída accidental del bloque reflector de neutrones por resbalamiento que alteró instantáneamente la geometría del ensamble.",
            "Emisión masiva e invisible de radiación ionizante (neutrones y rayos gamma) que causó síndrome agudo por radiación letal.",
            "Prohibición universal de maniobras manuales con masas críticas: imposición de actuadores electromecánicos remotos y blindaje."
        ],
        "pregunta": "¿Existen en su organización procesos de alto riesgo que dependan exclusivamente del pulso o la destreza manual del operario sin salvaguardas mecánicas?",
        "fuente": "Los Alamos National Laboratory (LANL Report LA-13638, A Review of Criticality Accidents by Thomas P. McLaughlin et al.)"
    },
    {
        "id": "2027-234",
        "fecha": "22 AGOSTO",
        "fechaPublicacion": "2027-08-22",
        "expediente": "#234 (2027)",
        "carpeta": "1985-08-22-vuelo-british-airtours-28m-rotura-motor-fuego-manchester",
        "titular": "FUEGO EN LA PISTA: EL VUELO BRITISH AIRTOURS 28M",
        "palabraResaltada": "PISTA",
        "subtitulo": "Falla incontenida de motor en despegue, fuego penetrando en cabina en 40 segundos y bloqueo de salidas estrechas con 55 muertos.",
        "etiquetaImagen": "SEGURIDAD DE CABINA · EVACUACIÓN Y FUEGO",
        "tipoRiesgo": "Supervivencia en Cabina, Salidas de Emergencia y Materiales Ignífugos",
        "parrafos": [
            "El 22 de agosto de 1985, el vuelo 28M de British Airtours, un Boeing 737 con 137 ocupantes que despegaba de Mánchester a Corfú, sufrió una rotura incontenida de motor a 85 nudos. El capitán abortó la carrera, pero la carcasa incandescente perforó el tanque del ala izquierda, desatando un incendio masivo de queroseno.",
            "Al detenerse con viento de cola, las llamas fundieron las ventanillas y el humo letal invadió la cabina en 40 segundos. El pánico en la penumbra se agravó porque la puerta delantera derecha se trabó, el pasillo hacia salidas de ala era de solo 25 centímetros y una butaca obstruía la escotilla. Murieron 55 personas por asfixia.",
            "La investigación de la AAIB revolucionó los estándares internacionales: se ampliaron los pasillos frente a salidas sobre el ala, se impusieron tiras luminosas de suelo para evacuación bajo humo y se obligó al uso de espumas con bloqueo ignífugo en todos los asientos de aviación comercial del mundo."
        ],
        "puntosClave": [
            "Fractura de cámara de combustión por fatiga térmica con eyección de metralla metálica que perforó los tanques alares.",
            "Detención del avión con viento de cola que empujó el humo y fuego directamente contra el fuselaje y las vías de escape.",
            "Estrangulamiento del flujo de evacuación por pasillos excesivamente estrechos y butacas que obstruían la apertura de salidas.",
            "Exigencia de tiras luminosas fotoluminiscentes a nivel de suelo, espumas de asiento autoextinguibles y mayor holgura en salidas."
        ],
        "pregunta": "¿Están los pasillos y vías de evacuación de sus plantas libres de estrechamientos o mobiliario que reduzca el caudal de evacuación?",
        "fuente": "UK Air Accidents Investigation Branch (AAIB Aircraft Accident Report 8/88, Boeing 737-236 G-BGJL at Manchester Airport)"
    },
    {
        "id": "2027-235",
        "fecha": "23 AGOSTO",
        "fechaPublicacion": "2027-08-23",
        "expediente": "#235 (2027)",
        "carpeta": "2000-08-23-vuelo-gulf-air-072-ilusion-somatogravica-bahrein",
        "titular": "ILUSIÓN EN LA NOCHE: EL VUELO GULF AIR 072",
        "palabraResaltada": "ILUSIÓN",
        "subtitulo": "Airbus A320 estrellado en el golfo Pérsico durante aproximación visual por desorientación espacial e ilusión somatográvica.",
        "etiquetaImagen": "FACTORES HUMANOS · DESORIENTACIÓN ESPACIAL",
        "tipoRiesgo": "Fisiología de Vuelo, Ilusiones Sensoriales y Disciplina Instrumental",
        "parrafos": [
            "El 23 de agosto de 2000, el vuelo 072 de Gulf Air, un Airbus A320 con 143 personas que volaba de El Cairo a Bahréin, abortó un primer aterrizaje desestabilizado y realizó un viraje de 360 grados no estándar sobre el mar en noche cerrada. Al acelerar para frustrar, el capitán sufrió una severa ilusión somatográvica vestibular.",
            "El oído interno interpretó la aceleración hacia adelante como un cabeceo excesivo hacia arriba. Creyendo falsamente que el avión entraba en pérdida, el piloto empujó bruscamente la palanca picando el morro 15 grados hacia abajo a plena potencia. Pese a las alarmas ensordecedoras de GPWS, el avión se estrelló a 280 nudos en el mar sin supervivientes.",
            "La investigación dictaminó que la causa fue la desorientación espacial y la complacencia ante las alertas del GPWS. Consagró la regla indiscutible de confiar ciegamente en los instrumentos de vuelo y jamás en las sensaciones físicas, prohibiendo maniobras improvisadas en aproximación nocturna."
        ],
        "puntosClave": [
            "Ilusión somatográvica producida por aceleración longitudinal en vuelo nocturno sin referencias visuales de horizonte.",
            "Desconexión cognitiva con los instrumentos de cabina al actuar sobre percepciones falsas del sistema vestibular humano.",
            "Desestimación de las alarmas acústicas de advertencia de proximidad al terreno (GPWS) por sobrecarga de estrés.",
            "Doctrina mandatoria de vuelo instrumental: supremacía absoluta de las indicaciones electrónicas sobre el sentido kinestésico."
        ],
        "pregunta": "¿Capacita a su personal para confiar en lecturas instrumentadas certificadas cuando sus sentidos o intuición sugieren lo contrario?",
        "fuente": "Civil Aviation Affairs of the Kingdom of Bahrain & U.S. NTSB (Aircraft Accident Report on Gulf Air Flight 072, A4O-EK)"
    },
    {
        "id": "2027-236",
        "fecha": "24 AGOSTO",
        "fechaPublicacion": "2027-08-24",
        "expediente": "#236 (2027)",
        "carpeta": "2001-08-24-vuelo-air-transat-236-fuga-combustible-planeo-azores",
        "titular": "PLANEO SOBRE EL OCÉANO: EL VUELO AIR TRANSAT 236",
        "palabraResaltada": "PLANEO",
        "subtitulo": "A330 sin combustible por roce de tubería tras reemplazo incorrecto de motor (MOC): planeo histórico de 120 km hacia las Azores.",
        "etiquetaImagen": "MANTENIMIENTO AERONÁUTICO · GESTIÓN DEL CAMBIO",
        "tipoRiesgo": "Gestión del Cambio (MOC), Mantenimiento Mecánico y Gestión de Combustible",
        "parrafos": [
            "El 24 de agosto de 2001, el vuelo 236 de Air Transat, un Airbus A330-200 con 306 personas que volaba de Toronto a Lisboa, perdió ambos motores sobre el océano Atlántico tras vaciarse sus tanques por una fuga de combustible que la tripulación confundió con un desbalance, abriendo la válvula de alimentación cruzada.",
            "Sin motores ni hidráulica primaria, los pilotos planearon el pesado reactor durante 120 kilómetros a lo largo de 17 minutos guiados por la turbina ram air turbine de emergencia, logrando un aterrizaje sin víctimas en la base militar de Lajes en las Azores en el planeo más largo de la historia de la aviación comercial.",
            "La investigación reveló que en taller se instaló una bomba hidráulica antigua que rozaba contra una línea metálica de combustible por falta de holgura reglamentaria, fracturándola por fricción. Impuso rigurosos procedimientos de MOC en mantenimiento y software de detección de fugas activas en cabina."
        ],
        "puntosClave": [
            "Instalación en taller de una pieza de repuesto sin respetar las holguras mecánicas milimétricas prescritas por el fabricante.",
            "Fractura de tubería de combustible de alta presión por desgaste por fricción y vibración continua contra una línea hidráulica.",
            "Diagnóstico erróneo de la tripulación que abrió la válvula de interconexión bombeando combustible sano hacia la fuga activa.",
            "Reforma de los procedimientos de Gestión del Cambio (MOC) en mantenimiento aeronáutico y rediseño de alertas de combustible."
        ],
        "pregunta": "¿Cuenta su taller o planta con un control estricto de Gestión del Cambio que impida instalar componentes sin verificar holguras y tolerancias?",
        "fuente": "Gabinete de Prevenção e Investigação de Acidentes com Aeronaves (GPIAA Accident Report All Weather, Air Transat Flight 236)"
    },
    {
        "id": "2027-237",
        "fecha": "25 AGOSTO",
        "fechaPublicacion": "2027-08-25",
        "expediente": "#237 (2027)",
        "carpeta": "2012-08-25-fuga-glp-sello-bomba-explosion-refineria-amuay-falcon",
        "titular": "LA NUBE SILENCIOSA: LA EXPLOSIÓN DE AMUAY",
        "palabraResaltada": "SILENCIOSA",
        "subtitulo": "Fuga masiva de GLP por falla de sello mecánico de bomba, nube de vapor no confinado y detonación UVCE con 55 muertos.",
        "etiquetaImagen": "REFINACIÓN PETROLERA · EXPLOSIÓN DE GAS GLP",
        "tipoRiesgo": "Seguridad de Procesos Químicos, Integridad de Sellos y Zonificación Industrial",
        "parrafos": [
            "El 25 de agosto de 2012, en el Complejo Refinador de Paraguaná en Falcón, Venezuela, una fuga masiva de gas licuado de petróleo (GLP) se originó en el patio de tanques del bloque 23 de la refinería de Amuay tras fracturarse el sello mecánico de una bomba de olefinas. La nube inflamable se dispersó hacia el cuartel militar contiguo.",
            "Sin que se activaran sistemas de corte de emergencia ni alarmas perimetrales, la nube encontró ignición desatando una brutal explosión de vapor no confinado (UVCE). La onda de choque destruyó nueve tanques de almacenamiento, pulverizó el destacamento militar y causó graves daños en viviendas vecinas con 55 muertos y 150 heridos.",
            "El incendio ardió cuatro días. La catástrofe evidenció la degradación de los programas de mantenimiento predictivo, falta de repuestos originales en sellos mecánicos y la peligrosa carencia de zonas de amortiguamiento territorial entre plantas de alto riesgo de proceso y poblaciones e instalaciones civiles."
        ],
        "puntosClave": [
            "Falla catastrófica del sello mecánico de una bomba de trasvase de hidrocarburos ligeros con liberación masiva de GLP.",
            "Ausencia de sistemas automáticos independientes de aislamiento (SIS/SIL) y fallas en la red de detectores de gas combustible.",
            "Inexistencia de barreras de zonificación urbana y buffer zones entre instalaciones de alto inventario químico y áreas habitadas.",
            "Necesidad innegociable de mantenimiento predictivo riguroso y gestión de integridad mecánica en equipos rotativos de proceso."
        ],
        "pregunta": "¿Cuenta su patio de almacenamiento de hidrocarburos con detectores de gas calibrados y válvulas de corte rápido automáticas?",
        "fuente": "Centro de Investigaciones Técnicas Petroleras & Informes Periciales Independientes de la Catástrofe de Amuay"
    },
    {
        "id": "2027-238",
        "fecha": "26 AGOSTO",
        "fechaPublicacion": "2027-08-26",
        "expediente": "#238 (2027)",
        "carpeta": "1993-08-26-colapso-presa-gouhou-filtracion-nucleo-qinghai-china",
        "titular": "LA INFILTRACIÓN OCULTA: EL COLAPSO DE LA PRESA GOUHOU",
        "palabraResaltada": "INFILTRACIÓN",
        "subtitulo": "Ruptura de presa de pantalla de hormigón por tubificación interna en grava mal compactada con más de 200 muertos en Qinghai.",
        "etiquetaImagen": "INGENIERÍA DE PRESAS · TUBIFICACIÓN & EROSIÓN",
        "tipoRiesgo": "Mecánica de Suelos, Estanqueidad de Pantallas y Auscultación Piezométrica",
        "parrafos": [
            "El 26 de agosto de 1993, en la provincia de Qinghai, China, la presa de Gouhou de 71 metros de altura, construida con pantalla de hormigón sobre enrocado para abastecer de agua a regiones áridas, colapsó en pleine noche al abrirse una brecha de 60 metros, liberando tres millones de metros cúbicos de agua que borraron pueblos enteros.",
            "Más de 260 personas murieron en la inundación. La investigación demostró que los paneles de hormigón sufrieron fracturas por tracción debido a asentamientos diferenciales del terraplén de grava, que no había sido compactado debidamente. El agua a alta presión penetró lavando el material fino por tubificación (piping) hasta socavar el dique.",
            "La catástrofe llevó al gobierno a auditar todas las presas de pantalla de hormigón del país. Impuso filtros granulares de transición diseñados para resistir tubificación ante fracturas de losa, ensayos radiográficos en juntas de estanqueidad y monitoreo piezométrico satelital en tiempo real."
        ],
        "puntosClave": [
            "Asentamiento diferencial severo del terraplén de enrocado por compactación deficiente de los espaldones de grava.",
            "Fractura de la pantalla impermeable de hormigón por ausencia de juntas de dilatación flexibles en cañones estrechos.",
            "Erosión interna regresiva acelerada (piping) en gravas sin filtros granulares de transición diseñados para retener finos.",
            "Obligatoriedad de auscultación piezométrica continua y capas drenantes de seguridad bajo pantallas impermeables."
        ],
        "pregunta": "¿Están sus estructuras de retención de agua o residuos dotadas de filtros de drenaje diseñados para evitar la erosión interna si falla la capa impermeable?",
        "fuente": "Department of Water Resources of Qinghai Province & National Dam Safety Commission Analysis of Gouhou Dam Failure"
    },
    {
        "id": "2027-239",
        "fecha": "27 AGOSTO",
        "fechaPublicacion": "2027-08-27",
        "expediente": "#239 (2027)",
        "carpeta": "1955-08-27-explosion-hidrodesulfurador-refineria-standard-oil-whiting",
        "titular": "EL REACTOR QUE VOLÓ: LA EXPLOSIÓN DE WHITING",
        "palabraResaltada": "REACTOR",
        "subtitulo": "Detonación sónica interna de un reactor hidrodesulfurador de 800 toneladas en arranque por presencia de oxígeno en Indiana.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · DETONACIÓN EN RECIPIENTES",
        "tipoRiesgo": "Atmósferas Explosivas Confinadas, Puesta en Marcha y Purga de Oxígeno",
        "parrafos": [
            "El 27 de agosto de 1955, en la refinería Standard Oil de Whiting, Indiana, el reactor hidrodesulfurador de fluidos F-2 de 8 pisos de altura y 800 toneladas de peso estalló violentamente durante su puesta en marcha tras una parada de mantenimiento. La vasija se fragmentó en cientos de proyectiles que volaron a más de un kilómetro.",
            "El cuerpo superior del reactor voló por los aires como un cohete cayendo sobre edificios y tanques. La metralla perforó 70 tanques de almacenamiento desatando un incendio colosal de petróleo que ardió durante ocho días cubriendo de humo negro el área de Chicago, causando dos muertos y pérdidas multimillonarias.",
            "La investigación reveló que para purgar el reactor se usó gas reciclado con aire remanente; al calentar y presurizar con nafta, la mezcla detonó internamente. El desastre impuso la purga obligatoria con nitrógeno puro hasta cero por ciento de oxígeno antes de introducir hidrocarburos en cualquier planta de proceso."
        ],
        "puntosClave": [
            "Formación inadvertida de una mezcla detonante de nafta y oxígeno confinada en un reactor de alta presión.",
            "Uso de gas de purga contaminado con aire en lugar de gas inerte certificado durante las maniobras de puesta en marcha.",
            "Detonación sónica interna de alta energía con fragmentación frágil de recipientes de acero de gran espesor de pared.",
            "Doctrina mandatoria de inertización con nitrógeno verificada con análisis de oxígeno previo al ingreso de reactivos inflamables."
        ],
        "pregunta": "¿Se verifica mediante análisis analítico instrumental la ausencia total de oxígeno antes de presurizar o cargar inflamables en sus reactores?",
        "fuente": "American Petroleum Institute (API Historical Process Safety Study on the Standard Oil Whiting Hydroformer Detonation)"
    },
    {
        "id": "2027-240",
        "fecha": "28 AGOSTO",
        "fechaPublicacion": "2027-08-28",
        "expediente": "#240 (2027)",
        "carpeta": "1988-08-28-desastre-aereo-ramstein-frecce-tricolori-publico-alemania",
        "titular": "FUEGO SOBRE LA MULTITUD: EL DESASTRE DE RAMSTEIN",
        "palabraResaltada": "MULTITUD",
        "subtitulo": "Colisión aérea de tres reactores Frecce Tricolori en exhibición acrobática: caída sobre los espectadores con 70 muertos.",
        "etiquetaImagen": "ESPECTÁCULOS AÉREOS · SEGURIDAD EN EVENTOS MASIVOS",
        "tipoRiesgo": "Gestión de Riesgos en Eventos de Pública Concurrencia y Separación Espacial",
        "parrafos": [
            "El 28 de agosto de 1988, en la Base Aérea de Ramstein, Alemania, más de 300.000 personas presenciaban el festival aéreo Flugtag '88 cuando la patrulla acrobática Frecce Tricolori ejecutaba la maniobra del 'corazón perforado'. El reactor solitario cruzó antes de tiempo colisionando con dos aviones de la formación.",
            "Uno de los aviones en llamas cayó balísticamente como un proyectil sobre la multitud rodando en una bola de fuego que arrasó puestos y familias. Murieron 70 personas (tres pilotos y 67 civiles) y más de 500 sufrieron quemaduras extremas, en la peor tragedia en la historia de las exhibiciones aéreas europeas.",
            "El desastre transformó para siempre los eventos públicos masivos: se prohibieron terminantemente maniobras acrobáticas con trayectorias orientadas hacia el público, se impusieron distancias de seguridad mínimas de 400 metros a la línea de espectadores y se protocolizó el triage médico para catástrofes con múltiples víctimas."
        ],
        "puntosClave": [
            "Diseño de maniobras acrobáticas complejas con vectores de vuelo y cruces de alta velocidad apuntando hacia el público.",
            "Falta total de distancias mínimas de amortiguamiento y separación espacial entre la pista de exhibición y los espectadores.",
            "Colapso de las comunicaciones médicas y caos en el triage y evacuación hospitalaria de cientos de quemados graves.",
            "Prohibición internacional de maniobras hacia la multitud e imposición de perímetros de seguridad infranqueables en festivales."
        ],
        "pregunta": "¿Se garantiza en sus operaciones y eventos con público una distancia de seguridad física suficiente ante la pérdida de control de un equipo?",
        "fuente": "U.S. Air Forces in Europe (USAFE Investigation Board Report on the 1988 Ramstein Air Show Accident)"
    },
    {
        "id": "2027-241",
        "fecha": "29 AGOSTO",
        "fechaPublicacion": "2027-08-29",
        "expediente": "#241 (2027)",
        "carpeta": "2005-08-29-huracan-katrina-colapso-diques-muros-nueva-orleans",
        "titular": "EL COLAPSO DE LOS DIQUES: LA INUNDACIÓN DE NUEVA ORLEANS",
        "palabraResaltada": "DIQUES",
        "subtitulo": "Ruptura masiva en cadena de más de 50 diques y muros por falla geotécnica de corte tras el huracán Katrina con 1.836 muertos.",
        "etiquetaImagen": "DEFENSA CONTRA INUNDACIONES · INGENIERÍA GEOTÉCNICA",
        "tipoRiesgo": "Mecánica de Suelos, Resiliencia Estructural y Gestión de Desastres Mayores",
        "parrafos": [
            "El 29 de agosto de 2005, el huracán Katrina tocó tierra en Luisiana y provocó el mayor desastre de ingeniería civil en la historia de los Estados Unidos: el colapso masivo en cadena de más de 50 diques y muros de hormigón del sistema de protección de Nueva Orleans administrado por el Cuerpo de Ingenieros del Ejército (USACE).",
            "El 80% de la ciudad quedó bajo varios metros de agua, causando 1.836 muertes y pérdidas de 160.000 millones de dólares. El panel de la ASCE concluyó que los muros no fallaron solo por rebase superior, sino por colapso geotécnico: las tablestacas eran cortas y se anclaban en arcilla blanda de ciénaga que cedió por corte y subpresión.",
            "La catástrofe cambió la ingeniería de defensa costera mundial: se reconstruyó el sistema con compuertas contra marejadas ciclónicas en lagos, muros en T con pilotes inclinados de gran profundidad y la doctrina ineludible de resiliencia ante las peores combinaciones hidrodinámicas reales."
        ],
        "puntosClave": [
            "Falla por cizallamiento geotécnico profundo en estratos de arcilla de ciénaga compresible bajo muros de contención.",
            "Longitud insuficiente de tablestacas de acero de cimentación que no alcanzaron horizontes geológicos estables y competentes.",
            "Falta de redundancia y robustez sistémica en un esquema de defensa donde la rotura de una sección inundó toda la cuenca urbana.",
            "Diseño moderno con muros de hormigón en T sostenidos por pilotes profundos y compuertas móviles contra marejadas de tempestad."
        ],
        "pregunta": "¿Se diseñan las defensas críticas de su planta considerando las peores condiciones del subsuelo bajo empuje hidrostático máximo?",
        "fuente": "American Society of Civil Engineers (ASCE Independent Levee Investigation Team Report on Hurricane Katrina)"
    },
    {
        "id": "2027-242",
        "fecha": "30 AGOSTO",
        "fechaPublicacion": "2027-08-30",
        "expediente": "#242 (2027)",
        "carpeta": "1974-08-30-descarrilamiento-ferroviario-zagreb-fatiga-maquinistas",
        "titular": "VELOCIDAD Y SUEÑO: EL DESCARRILAMIENTO DE ZAGREB",
        "palabraResaltada": "SUEÑO",
        "subtitulo": "Descarrilamiento de tren expreso a 104 km/h en curva de 50 km/h por maquinistas dormidos tras 52 horas de servicio con 153 muertos.",
        "etiquetaImagen": "TRANSPORTE FERROVIARIO · FATIGA Y SISTEMAS ATP",
        "tipoRiesgo": "Jornadas Laborales Excesivas, Fatiga del Conductor y Protección Automática ATP",
        "parrafos": [
            "El 30 de agosto de 1974, en la estación central de Zagreb, Yugoslavia (actual Croacia), el tren expreso internacional Óstende-Atenas abarrotado con 400 pasajeros descarriló a 104 kilómetros por hora al ingresar a una curva con límite de 50 km/h. Nueve vagones volcaron comprimiéndose como fuelles con 153 muertos y 90 heridos.",
            "La investigación técnica y judicial destapó que el maquinista y su fogonero habían trabajado 52 horas en un período de tres días con descansos ínfimos. Ambos cayeron en un sueño profundo por fatiga extrema al aproximarse a Zagreb, ignorando las señales restrictivas y aplicando el freno demasiado tarde al despertar.",
            "La catástrofe conmocionó a Europa y forzó una regulación estricta de descansos mínimos obligatorios e inviolables entre turnos ferroviarios, además de acelerar la instalación masiva del sistema de protección automática de trenes (ATP), capaz de frenar el convoy si el operador excede la velocidad autorizada."
        ],
        "puntosClave": [
            "Exceso extremo de velocidad en curva y aparatos de vía por pérdida de control derivada de somnolencia severa.",
            "Jornadas laborales inhumanas acumuladas de más de 50 horas en tres días sin descanso reparador en turnos nocturnos.",
            "Ausencia de sistemas embarcados de supervisión continua de velocidad y parada automática por señal en peligro (ATP).",
            "Imposición de descansos mínimos legales no compensables y controles biomédicos del estado de vigilia de tripulaciones."
        ],
        "pregunta": "¿Monitorea su organización los turnos acumulados y descansos reales de los operadores de maquinaria pesada o transporte?",
        "fuente": "Yugoslav Railways Archive & Zagreb District Court Judicial Investigation File on the 1974 Train Disaster"
    },
    {
        "id": "2027-243",
        "fecha": "31 AGOSTO",
        "fechaPublicacion": "2027-08-31",
        "expediente": "#243 (2027)",
        "carpeta": "1986-08-31-colision-aerea-cerritos-aeromexico-498-tcas-california",
        "titular": "CRUCE EN EL ESPACIO AÉREO: LA COLISIÓN DE CERRITOS",
        "palabraResaltada": "ESPACIO",
        "subtitulo": "Colisión entre DC-9 y avioneta sin transpondedor de altitud en Los Ángeles con 82 muertos: TCAS obligatorio en aviación.",
        "etiquetaImagen": "CONTROL DE TRÁNSITO AÉREO · SISTEMA TCAS",
        "tipoRiesgo": "Gestión del Espacio Aéreo, Transpondedores Modo C y Prevención de Colisiones",
        "parrafos": [
            "El 31 de agosto de 1986, sobre Cerritos, California, el DC-9 del vuelo 498 de Aeroméxico con 64 personas descendía hacia Los Ángeles dentro del Área de Control Terminal cuando una avioneta privada Piper Archer ingresó inadvertidamente a su senda sin autorización de radio ni transpondedor de altitud Modo C.",
            "Ambas aeronaves chocaron en el aire a 3.300 metros; el DC-9 sin cola cayó sobre un barrio residencial destruyendo 16 casas. Murieron los 67 ocupantes de ambos aparatos y 15 vecinos en tierra (82 víctimas). En la pantalla del radar del controlador, la avioneta figuraba sin datos de altura y el software no emitió alerta acústica.",
            "La tragedia transformó la tecnología aérea: el Congreso de los Estados Unidos y la OACI obligaron a toda nave en áreas terminales a portar transpondedor de altitud Modo C y aceleraron la ley que impuso el sistema anticolisión TCAS II en todos los aviones de pasajeros, dotándolos de resolución autónoma de escape vertical."
        ],
        "puntosClave": [
            "Incursión no autorizada e inadvertida de una aeronave de aviación general en espacio aéreo terminal controlado (TCA).",
            "Falta de transpondedor con codificación de altitud (Modo C) en la avioneta privada que ocultó su cota en el radar de tierra.",
            "Deficiencia del software de radar de control de tránsito aéreo que no generó la alerta sonora automática de conflicto.",
            "Obligatoriedad mundial del Sistema de Alerta de Tráfico y Evasión de Colisión (TCAS II) en toda la aviación comercial de transporte."
        ],
        "pregunta": "¿Exige su planta que todo vehículo o contratista que ingrese a zonas restringidas cuente con sistemas activos de identificación y geolocalización?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-87/07, Collision of Aeromexico DC-9 and Piper PA-28 at Cerritos, CA)"
    }
]

code_lines = [
    "# -*- coding: utf-8 -*-",
    '"""',
    "Generador Maestro Edición 2027 - MES DE AGOSTO COMPLETO (Casos #213 al #243)",
    "31 días consecutivos con curaduría técnica, portadas Pillow, síntesis Kokoro y compilación única.",
    "SEGUNDO SEMESTRE S2 (243 DÍAS ACUMULADOS DE 2027).",
    '"""',
    "",
    "import os",
    "import sys",
    "import json",
    "import subprocess",
    "import soundfile as sf",
    "from PIL import Image, ImageDraw, ImageFont",
    "from kokoro_onnx import Kokoro",
    "",
    'BASE_DIR = r"C:\\D DCT\\programas\\hsefemeride"',
    'ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")',
    'SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")',
    'BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")',
    "",
    'MODEL_PATH = r"C:\\kokoro\\kokoro-v1.0.onnx"',
    'VOICES_PATH = r"C:\\kokoro\\voices-v1.0.bin"',
    'KOKORO_VOICE = "em_alex"',
    "KOKORO_SPEED = 0.86",
    'KOKORO_LANG = "es"',
    "",
    'FONTS_DIR = r"C:\\Windows\\Fonts"',
    'FONT_SANS_BOLD = os.path.join(FONTS_DIR, "arialbd.ttf") if os.path.exists(os.path.join(FONTS_DIR, "arialbd.ttf")) else os.path.join(FONTS_DIR, "segoeuib.ttf")',
    'FONT_SANS_REG = os.path.join(FONTS_DIR, "arial.ttf") if os.path.exists(os.path.join(FONTS_DIR, "arial.ttf")) else os.path.join(FONTS_DIR, "segoeui.ttf")',
    'FONT_MONO = os.path.join(FONTS_DIR, "consola.ttf") if os.path.exists(os.path.join(FONTS_DIR, "consola.ttf")) else os.path.join(FONTS_DIR, "cour.ttf")',
    "",
    f"AGOSTO_2027_DATA = {json.dumps(CASOS_AGOSTO, indent=4, ensure_ascii=False)}"
]

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(code_lines))

print(f"✓ Archivo {SCRIPT_PATH} creado exitosamente con {len(CASOS_AGOSTO)} casos.")
