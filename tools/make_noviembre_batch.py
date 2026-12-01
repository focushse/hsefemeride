# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_noviembre.py
Genera la estructura de metadatos completa para los 30 días de Noviembre 2027 (#305 al #334).
Incluye validación estricta de correspondencia exacta MM-DD entre slug, fecha y fechaPublicacion.
"""

import os
import re
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_noviembre.py"

CASOS_NOVIEMBRE = [
    {
        "id": "2027-305",
        "fecha": "01 NOVIEMBRE",
        "fechaPublicacion": "2027-11-01",
        "expediente": "#305 (2027)",
        "carpeta": "1755-11-01-gran-terremoto-tsunami-lisboa-gaiola-pombalina",
        "titular": "LA JAULA ANTISÍSMICA: EL TERREMOTO DE LISBOA",
        "palabraResaltada": "ANTISÍSMICA",
        "subtitulo": "Megaterremoto M8.5, tsunami e incendios en Lisboa (1755): nacimiento de la sismología y la estructura dúctil Gaiola Pombalina.",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · GAIOLA POMBALINA",
        "tipoRiesgo": "Diseño Sismorresistente Pionero, Tsunami y Planificación Urbana",
        "parrafos": [
            "El 1 de noviembre de 1755, un megaterremoto estimado en magnitud 8,5 sacudió Lisboa durante casi diez minutos, derribando iglesias y viviendas de mampostería mientras velas encendidas desataban incendios que ardieron cinco días. Cuarenta minutos después, tres olas de tsunami de 15 metros arrasaron los muelles.",
            "Entre 30.000 y 50.000 personas perecieron en el evento encadenado. Bajo el marqués de Pombal, Portugal estudió científicamente el fenómeno con encuestas nacionales fundando la sismología moderna y creó la 'Gaiola Pombalina': una jaula interna flexible de madera en cruces probada mediante marchas militares.",
            "Lisboa sustituyó callejones estrechos por avenidas cortafuegos y plazas abiertas de evacuación, legando a la ingeniería moderna el principio eterno de la resiliencia por diseño frente a amenazas encadenadas de terremoto, fuego y tsunami."
        ],
        "puntosClave": [
            "Conjunción catastrófica de sismo severo, incendios urbanos generalizados y tsunami sobre áreas portuarias.",
            "Desconocimiento de la retirada súbita del mar como señal natural inequívoca de tsunami inminente.",
            "Invención pionera de la estructura dúctil tridimensional 'Gaiola Pombalina' probada con ensayos dinámicos.",
            "Planificación urbana preventiva con avenidas cortafuegos anchas y encuestas científicas de amenaza sísmica."
        ],
        "pregunta": "¿Están diseñadas las instalaciones y rutas de evacuación de su organización para resistir emergencias encadenadas?",
        "fuente": "Instituto Português do Mar e da Atmosfera & European Seismological Commission (1755 Great Lisbon Earthquake Archive)"
    },
    {
        "id": "2027-306",
        "fecha": "02 NOVIEMBRE",
        "fechaPublicacion": "2027-11-02",
        "expediente": "#306 (2027)",
        "carpeta": "1988-11-02-accidente-vuelo-lot-703-hielo-motores-rzeszow-polonia",
        "titular": "ANTIHIELLO TARDÍO: EL VUELO LOT 703 EN RZESZÓW",
        "palabraResaltada": "ANTIHIELLO",
        "subtitulo": "Apagado doble de motores en Antonov An-24 por activar tarde el deshielo en nubes engelantes y aterrizaje forzoso en Polonia.",
        "etiquetaImagen": "OPERACIONES EN FRÍO · SISTEMAS ANTIHIELO",
        "tipoRiesgo": "Engelamiento de Motores, Activación Preventiva y Procedimientos Invernales",
        "parrafos": [
            "El 2 de noviembre de 1988, el Antonov An-24 del vuelo 703 de LOT con 29 personas descendía hacia Rzeszów, Polonia, en nubes frías saturadas cuando la acumulación de hielo en las tomas de aire provocó el apagado simultáneo de ambos motores turbohélice.",
            "Los pilotos omitieron activar preventivamente el sistema antihielo al ingresar en zona de engelamiento; al encenderlo tarde, grandes fragmentos de hielo desprendidos fueron ingeridos por ambas turbinas. Un aterrizaje forzoso en un campo salvó a 28 ocupantes, falleciendo una pasajera en el incendio posterior.",
            "El siniestro demostró una regla clave en aviación y operación térmica industrial: los sistemas antihielo deben encenderse de manera preventiva antes de ingresar en condiciones de congelamiento y jamás de forma reactiva."
        ],
        "puntosClave": [
            "Omisión de activar preventivamente la calefacción antihielo al ingresar en humedad visible con temperaturas gélidas.",
            "Activación tardía del sistema térmico que desprendió bloques sólidos de hielo ingeridos por ambos motores.",
            "Pérdida simultánea de tracción en baja altitud obligando a un aterrizaje de emergencia fuera de pista.",
            "Imposición de listas estrictas de activación preventiva de protección térmica antes de entrar en congelamiento."
        ],
        "pregunta": "¿Activa su personal las protecciones contra frío, congelamiento o sobrecalentamiento antes de entrar en la condición crítica?",
        "fuente": "Main Commission for Aircraft Accident Investigation of Poland (PKBWL Final Report, LOT Flight 703, An-24W SP-LTD)"
    },
    {
        "id": "2027-307",
        "fecha": "03 NOVIEMBRE",
        "fechaPublicacion": "2027-11-03",
        "expediente": "#307 (2027)",
        "carpeta": "1926-11-03-desastre-mina-barnes-hecker-michigan-inundacion-arenas",
        "titular": "EL PANTANO BAJO TIERRA: LA MINA BARNES-HECKER",
        "palabraResaltada": "PANTANO",
        "subtitulo": "Colapso del techo rocoso bajo arenas acuíferas inunda en 15 minutos toda la mina de hierro en Míchigan con 51 mineros muertos.",
        "etiquetaImagen": "HIDROGEOLOGÍA MINERA · PILARES DE PROTECCIÓN",
        "tipoRiesgo": "Inundaciones Subterráneas, Sondeos Piloto y Mamparos Estancos",
        "parrafos": [
            "El 3 de noviembre de 1926, en Ishpeming, Míchigan, una voladura rutinaria rompió el techo rocoso que separaba la mina subterránea de hierro Barnes-Hecker de un pantano superficial saturado de arenas movedizas, inundando toda la mina a 320 metros de profundidad en menos de 15 minutos.",
            "Solo un minero logró escalar desesperadamente las escaleras hasta superficie; 51 trabajadores murieron atrapados en el peor desastre industrial de Míchigan. La empresa había avanzado sin perforaciones piloto ni un pilar corona seguro certificado bajo el acuífero glacial.",
            "La catástrofe revolucionó la hidrogeología minera en Norteamérica: impuso sondeos exploratorios obligatorios por delante de todo frente bajo cuerpos de agua, espesores mínimos intocables de pilar corona y mamparos estancos de aislamiento sectorial."
        ],
        "puntosClave": [
            "Excavación subterránea demasiado próxima a un acuífero superficial saturado de agua y arena fina movediza.",
            "Ausencia de perforaciones piloto de reconocimiento para verificar el espesor real del pilar de roca protector.",
            "Inundación fulminante de 320 metros de pozo y galerías en menos de 15 minutos sin mamparos de contención.",
            "Obligatoriedad de sondeos hidrogeológicos previos y pilares de protección intangibles bajo cuerpos de agua."
        ],
        "pregunta": "¿Realiza su equipo sondeos exploratorios previos antes de excavar o perforar cerca de fuentes ocultas de agua o presión?",
        "fuente": "U.S. Bureau of Mines & Michigan State Mine Inspector Archive (Barnes-Hecker Iron Mine Disaster Report, 1926)"
    },
    {
        "id": "2027-308",
        "fecha": "04 NOVIEMBRE",
        "fechaPublicacion": "2027-11-04",
        "expediente": "#308 (2027)",
        "carpeta": "2010-11-04-incidente-vuelo-qantas-32-falla-motor-a380-calidad-crm",
        "titular": "CINCUENTA Y CUATRO ALARMAS: EL VUELO QANTAS 32",
        "palabraResaltada": "ALARMAS",
        "subtitulo": "Falla incontenida de motor en Airbus A380 por error de mecanizado de tubo de aceite y cátedra magistral de CRM que salvó 469 vidas.",
        "etiquetaImagen": "CONTROL DE CALIDAD · GESTIÓN DE CRISIS CRM",
        "tipoRiesgo": "Manufactura de Componentes Críticos, Saturación de Alarmas y Trabajo en Equipo",
        "parrafos": [
            "El 4 de noviembre de 2010, tras despegar de Singapur, el Airbus A380 del vuelo 32 de Qantas con 469 personas sufrió el estallido incontenido de su motor izquierdo Rolls-Royce Trent 900, perforando tanques de combustible, cortando 600 cables y disparando 54 mensajes simultáneos de falla crítica.",
            "Cinco pilotos en cabina aplicaron una disciplina ejemplar de CRM: priorizaron controlar el avión, dividieron tareas metódicamente durante dos horas y ejecutaron un aterrizaje perfecto salvando a todos sin heridos graves.",
            "La ATSB descubrió que un tubo de aceite había sido mecanizado descentrado en fábrica, dejando una pared delgada que se agrietó por fatiga e incendió el disco de turbina. El caso impulsó auditorías estrictas de calidad en manufactura crítica y gestión serena de saturación de alarmas."
        ],
        "puntosClave": [
            "Error de tolerancia de mecanizado en fábrica en una tubería de aceite que provocó fatiga e incendio interno de turbina.",
            "Proyección de fragmentos de alta energía cortando múltiples sistemas redundantes y disparando 54 alertas simultáneas.",
            "Respuesta modélica de Gestión de Recursos de Cabina priorizando estabilidad y verificación metódica paso a paso.",
            "Auditoría rigurosa de control de calidad en proveedores críticos y entrenamiento contra saturación de alarmas."
        ],
        "pregunta": "¿Está entrenada su sala de control para priorizar y gestionar con serenidad una cascada simultánea de decenas de alarmas?",
        "fuente": "Australian Transport Safety Bureau (ATSB Report AO-2010-089, In-flight Uncontained Engine Failure, Qantas Flight 32, A380)"
    },
    {
        "id": "2027-309",
        "fecha": "05 NOVIEMBRE",
        "fechaPublicacion": "2027-11-05",
        "expediente": "#309 (2027)",
        "carpeta": "1967-11-05-descarrilamiento-hither-green-londres-fatiga-riel",
        "titular": "LA GRIETA EN LA JUNTA: HITHER GREEN 1967",
        "palabraResaltada": "GRIETA",
        "subtitulo": "Fractura por fatiga en riel empernado descarrila un expreso en Londres a 110 km/h (49 muertos): transición al riel continuo soldado.",
        "etiquetaImagen": "INTEGRIDAD DE VÍAS · FATIGA Y ULTRASONIDO",
        "tipoRiesgo": "Fatiga Metalúrgica en Juntas, Ensayos No Destructivos y Riel Soldado",
        "parrafos": [
            "El 5 de noviembre de 1967, un tren expreso de British Rail que circulaba a 110 km/h descarriló violentamente al pasar por Hither Green en Londres, empotrando siete coches contra un muro de hormigón y un puente peatonal con 49 muertos y 78 heridos graves.",
            "La investigación metalúrgica demostró la rotura súbita de una cuña de 20 cm en el extremo de un riel de acero en una junta empernada tradicional. Una grieta interna por fatiga iniciada en un orificio de perno por el golpeteo diario de trenes pesados no fue vista en inspecciones visuales.",
            "El desastre aceleró la sustitución definitiva de rieles cortos empernados por riel continuo soldado sin juntas en líneas troncales y multiplicó la flota de trenes auscultadores con ensayos ultrasónicos periódicos obligatorios."
        ],
        "puntosClave": [
            "Concentración de tensiones dinámicas cíclicas (golpeteo de junta) en uniones empernadas tradicionales de rieles.",
            "Propagación interna invisible de una grieta por fatiga originada en el orificio del perno bajo la cabeza del carril.",
            "Limitación absoluta de las inspecciones visuales para detectar fallas metalúrgicas subsuperficiales críticas.",
            "Adopción generalizada del riel continuo soldado y auscultación ultrasónica periódica automatizada de vías."
        ],
        "pregunta": "¿Combina su plan de mantenimiento ensayos ultrasónicos no destructivos para detectar grietas internas invisibles al ojo?",
        "fuente": "UK Ministry of Transport (Report on the Derailment at Hither Green on 5th November 1967, Colonel D. McMullen)"
    },
    {
        "id": "2027-310",
        "fecha": "06 NOVIEMBRE",
        "fechaPublicacion": "2027-11-06",
        "expediente": "#310 (2027)",
        "carpeta": "1977-11-06-colapso-presa-kelly-barnes-toccoa-georgia-inspeccion",
        "titular": "LA PRESA SIN INSPECCIÓN: KELLY BARNES EN TOCCOA",
        "palabraResaltada": "INSPECCIÓN",
        "subtitulo": "Colapso nocturno de presa de tierra envejecida arrasa un campus universitario en Georgia (39 muertos): Programa Nacional de Presas.",
        "etiquetaImagen": "SEGURIDAD DE PRESAS · INVENTARIO E INSPECCIÓN",
        "tipoRiesgo": "Activos Privados Sin Supervisión, Recrecimientos Empíricos y Alerta Temprana",
        "parrafos": [
            "El 6 de noviembre de 1977, de madrugada tras cuatro días de lluvias en Toccoa, Georgia, la antigua presa de tierra Kelly Barnes colapsó repentinamente lanzando una ola de 10 metros sobre el campus universitario Toccoa Falls situado aguas abajo, matando a 39 personas dormidas.",
            "La presa privada había sido recrecida durante 80 años sin planos ni ingeniería geotécnica, sufría filtraciones crónicas, tenía árboles en los taludes y jamás había sido inspeccionada por ninguna autoridad estatal ni federal.",
            "La catástrofe detonó la ejecución inmediata del Programa Nacional de Inspección de Presas de Estados Unidos, auditando cerca de 9.000 presas de alto riesgo aguas arriba de poblaciones e imponiendo planes de acción de emergencia obligatorios."
        ],
        "puntosClave": [
            "Recrecimientos sucesivos sin diseño geotécnico ni planos aprobados durante ocho décadas de operación.",
            "Ausencia total de inspecciones regulatorias periódicas por tratarse de una represa privada de pequeña escala.",
            "Degradación crónica por filtraciones, taludes demasiado empinados y penetración de raíces arbóreas en el dique.",
            "Lanzamiento del Programa Nacional de Inspección de Presas y clasificación obligatoria por riesgo de pérdida de vidas."
        ],
        "pregunta": "¿Están incluidas las instalaciones antiguas o auxiliares de su empresa en un programa formal de inspección estructural periódica?",
        "fuente": "Federal Investigative Board (Report on Failure of Kelly Barnes Dam, Toccoa Falls, Georgia, December 1977)"
    },
    {
        "id": "2027-311",
        "fecha": "07 NOVIEMBRE",
        "fechaPublicacion": "2027-11-07",
        "expediente": "#311 (2027)",
        "carpeta": "1940-11-07-colapso-puente-tacoma-narrows-flameo-aeroelastico",
        "titular": "EL PUENTE QUE BAILÓ CON EL VIENTO: TACOMA NARROWS",
        "palabraResaltada": "VIENTO",
        "subtitulo": "Flameo aeroelástico autoexcitado retuerce y destruye el puente colgante Galloping Gertie bajo un viento de apenas 68 km/h.",
        "etiquetaImagen": "INGENIERÍA AEROELÁSTICA · TÚNELES DE VIENTO",
        "tipoRiesgo": "Dinámica Estructural, Flameo Aeroelástico y Criterios de Esbeltez Extrema",
        "parrafos": [
            "El 7 de noviembre de 1940, apenas cuatro meses tras su inauguración en el estado de Washington, el puente colgante de Tacoma Narrows ('Galloping Gertie') entró en una torsión lateral de 45 grados bajo un viento moderado de 68 km/h hasta partir sus tirantes y desplomarse al mar, sin víctimas tras cerrarse a tiempo.",
            "La comisión liderada por Theodore von Kármán probó que el colapso se debió a un flameo aeroelástico autoexcitado: sustituir celosías abiertas por vigas macizas de alma llena creó un perfil romo que absorbía energía del viento sin rigidez torsional suficiente.",
            "El colapso más filmado de la ingeniería cambió para siempre el diseño de grandes puentes: impuso ensayos obligatorios en túnel de viento aerodinámico y análisis dinámico aeroelástico para toda estructura colgante o esbelta."
        ],
        "puntosClave": [
            "Sustitución de vigas de celosía abiertas por vigas macizas de alma llena buscando estética ultradelgada y ahorro.",
            "Inestabilidad dinámica por flameo aeroelástico autoexcitado bajo vientos muy inferiores a la carga estática de diseño.",
            "Insuficiente rigidez torsional del tablero para disipar la energía transmitida por los vórtices del viento.",
            "Imposición universal de ensayos en túnel de viento y perfiles aerodinámicos estables en puentes de gran luz."
        ],
        "pregunta": "¿Se evalúan los efectos dinámicos de vibración y viento en sus estructuras esbeltas, torres y chimeneas además de la carga estática?",
        "fuente": "Federal Works Agency Board of Engineers (The Failure of the Tacoma Narrows Bridge, O.H. Ammann, T. von Kármán & G.B. Woodruff)"
    },
    {
        "id": "2027-312",
        "fecha": "08 NOVIEMBRE",
        "fechaPublicacion": "2027-11-08",
        "expediente": "#312 (2027)",
        "carpeta": "2018-11-08-incendio-camp-fire-paradise-california-torre-electrica",
        "titular": "UN GANCHO DE 99 AÑOS: EL CAMP FIRE EN CALIFORNIA",
        "palabraResaltada": "GANCHO",
        "subtitulo": "Rotura por desgaste de un herraje centenario en línea de 115 kV de PG&E desata el incendio más letal de California (85 muertos).",
        "etiquetaImagen": "REDES ELÉCTRICAS · INTEGRIDAD DE ACTIVOS",
        "tipoRiesgo": "Obsolescencia de Herrajes Críticos, Inspección de Líneas e Incendio Forestal",
        "parrafos": [
            "El 8 de noviembre de 2018, en el norte de California, el Camp Fire arrasó la ciudad de Paradise en cuatro horas bajo vientos secos de 80 km/h, destruyendo 19.000 edificios y cobrando 85 vidas en el incendio forestal más destructivo de la historia del estado.",
            "CAL FIRE determinó que la ignición provino de la torre 2222 de la línea de 115 kV de PG&E: un gancho C de acero instalado en 1919 —con 99 años de servicio— se desgastó por fricción hasta romperse, soltando el conductor energizado que proyectó metal fundido sobre la hierba seca.",
            "Las inspecciones desde tierra o helicóptero omitieron la revisión detallada de herrajes desgastados. La tragedia forzó inspecciones con drones de alta resolución, reemplazo preventivo de activos centenarios, soterramiento de redes y cortes preventivos ante viento extremo."
        ],
        "puntosClave": [
            "Operación continua durante 99 años de un herraje de suspensión crítico sin reemplazo preventivo por vida útil.",
            "Inspecciones visuales a distancia incapaces de detectar el desgaste avanzado de pasadores y ganchos metálicos.",
            "Caída de conductor energizado de 115 kV sobre vegetación seca en alerta meteorológica extrema de vientos.",
            "Adopción de inspección cercana con drones, soterramiento de redes y desconexiones preventivas de seguridad (PSPS)."
        ],
        "pregunta": "¿Tiene inventariados su empresa los componentes críticos envejecidos que llevan décadas operando sin inspección cercana?",
        "fuente": "California Department of Forestry and Fire Protection (CAL FIRE Camp Fire Investigation Report & Butte County DA Report)"
    },
    {
        "id": "2027-313",
        "fecha": "09 NOVIEMBRE",
        "fechaPublicacion": "2027-11-09",
        "expediente": "#313 (2027)",
        "carpeta": "1963-11-09-explosion-polvo-carbon-mina-mitsui-miike-japon",
        "titular": "POLVO Y MONÓXIDO: LA MINA MITSUI MIIKE EN JAPÓN",
        "palabraResaltada": "MONÓXIDO",
        "subtitulo": "Explosión de polvo de carbón por vagoneta descarrilada mata a 458 mineros y deja 839 sobrevivientes con daño cerebral por CO.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · POLVO COMBUSTIBLE Y CO",
        "tipoRiesgo": "Explosión de Polvo de Carbón, Intoxicación por Monóxido y Autorrescatadores",
        "parrafos": [
            "El 9 de noviembre de 1963, durante el cambio de turno en la mina submarina Mitsui Miike en Kyushu, Japón, un tren de vagonetas desenganchado descarriló en la galería principal levantando una nube densa de polvo fino de carbón que detonó violentamente.",
            "Cuatrocientos cincuenta y ocho mineros murieron —casi el 95% por intoxicación aguda de monóxido de carbono— y 839 sobrevivientes sufrieron secuelas neurológicas crónicas permanentes. La empresa había recortado limpieza y riego del túnel para priorizar cuotas de extracción.",
            "El peor desastre minero de la posguerra japonesa prohibió acumular polvo seco en galerías troncales, impuso autorrescatadores individuales con filtro de monóxido de carbono para cada minero y barreras pasivas de agua o caliza."
        ],
        "puntosClave": [
            "Explosión masiva propagada exclusivamente por polvo de carbón acumulado en la galería principal de transporte.",
            "Recortes en cuadrillas de limpieza, riego e inspección de cadenas de acarreo para reducir costos operativos.",
            "Mortalidad masiva y secuelas cerebrales permanentes causadas por la nube silenciosa de monóxido de carbono.",
            "Dotación obligatoria de equipos autorrescatadores personales de CO y barreras pasivas contra explosiones de polvo."
        ],
        "pregunta": "¿Cuenta cada trabajador expuesto a posibles incendios confinados con un equipo autorrescatador personal calibrado?",
        "fuente": "Ministry of International Trade and Industry of Japan & Medical Studies on the 1963 Mitsui Miike Coal Dust Explosion"
    },
    {
        "id": "2027-314",
        "fecha": "10 NOVIEMBRE",
        "fechaPublicacion": "2027-11-10",
        "expediente": "#314 (2027)",
        "carpeta": "1979-11-10-descarrilamiento-cloro-mississauga-evacuacion-masiva",
        "titular": "EL COJINETE AL ROJO: EL DESASTRE DE MISSISSAUGA",
        "palabraResaltada": "EVACUACIÓN",
        "subtitulo": "Eje fundido por cojinete seco descarrila vagones de propano y cloro en Canadá: 3 BLEVE y evacuación ejemplar de 200.000 personas sin muertes.",
        "etiquetaImagen": "GESTIÓN DE EMERGENCIAS · TRANSPORTE HAZMAT",
        "tipoRiesgo": "Integridad de Ejes Ferroviarios, BLEVE, Gas Cloro y Evacuación Comunitaria",
        "parrafos": [
            "El 10 de noviembre de 1979, en Mississauga, Canadá, un cojinete de fricción sin lubricación se recalentó al rojo vivo fundiendo el eje del vagón 33 de un tren de carga, descarrilando 24 cisternas con propano, solventes y 90 toneladas de gas cloro en plena zona urbana.",
            "Tres explosiones BLEVE lanzaron bolas de fuego a 1.500 metros mientras una cisterna de cloro fisurada amenazaba a toda la ciudad. Una respuesta ejemplar liderada por la alcaldesa Hazel McCallion y bomberos evacuó pacíficamente a más de 200.000 personas en 24 horas logrando cero fallecidos.",
            "Mississauga impulsó el reemplazo global de viejos cojinetes de fricción por rodamientos sellados, detectores infrarrojos de ejes calientes en vía y escudos térmicos reforzados en cisternas ferroviarias de sustancias peligrosas."
        ],
        "puntosClave": [
            "Sobrecalentamiento severo de un cojinete de fricción sin lubricación que fundió el eje provocando el descarrilamiento.",
            "Tres explosiones BLEVE de propano adyacentes a una cisterna de 90 toneladas de gas cloro con fuga activa.",
            "Coordinación modélica de mando de incidentes logrando evacuar 200.000 habitantes con cero víctimas mortales.",
            "Implantación obligatoria de rodamientos de rodillos, detectores infrarrojos en vía y escudos protectores de cabezal."
        ],
        "pregunta": "¿Está coordinado y ensayado su plan de evacuación externa con bomberos y municipio ante una fuga tóxica mayor?",
        "fuente": "Grange Royal Commission Inquiry (Report of the Mississauga Railway Accident Inquiry, Government of Canada, 1980)"
    },
    {
        "id": "2027-315",
        "fecha": "11 NOVIEMBRE",
        "fechaPublicacion": "2027-11-11",
        "expediente": "#315 (2027)",
        "carpeta": "1977-11-11-explosion-estacion-ferroviaria-iri-dinamita-corea",
        "titular": "UNA VELA SOBRE DINAMITA: LA ESTACIÓN DE IRI",
        "palabraResaltada": "VELA",
        "subtitulo": "Guardia ebrio enciende velas dentro de vagón con 40 toneladas de dinamita detenido en estación urbana de Corea del Sur (59 muertos).",
        "etiquetaImagen": "MERCANCÍAS PELIGROSAS · CUSTODIA Y ZONIFICACIÓN",
        "tipoRiesgo": "Transporte Ferroviario de Explosivos, Llamas Abiertas y Control de Alcohol",
        "parrafos": [
            "El 11 de noviembre de 1977, en la estación de Iri (hoy Iksan), Corea del Sur, un vagón de carga con 40 toneladas de dinamita y detonadores estacionado durante horas en medio de barrios humildes detonó abriendo un cráter de 30 metros, dañando 7.500 viviendas y matando a 59 personas.",
            "La investigación destapó una negligencia extrema: el escolta del vagón había bebido alcohol y, ante la falta de luz segura, encendió velas sobre cajas encima de la dinamita para alumbrarse antes de dormirse, iniciando el fuego que detonó toda la carga.",
            "La catástrofe prohibió estacionar convoyes con explosivos en estaciones urbanas, impuso separación estricta entre detonadores y cargas principales, tolerancia cero de llamas abiertas o alcohol y custodia profesional supervisada."
        ],
        "puntosClave": [
            "Estacionamiento prolongado de 40 toneladas de explosivos en una estación rodeada de viviendas urbanas.",
            "Presencia simultánea en el mismo vagón de dinamita industrial y detonadores sin separación reglamentaria.",
            "Encendido de velas abiertas por un custodio alcoholizado dentro de un depósito cerrado de explosivos.",
            "Regulación estricta de rutas periféricas, iluminación intrínsecamente segura y tolerancia cero al alcohol en escoltas."
        ],
        "pregunta": "¿Se aplica control estricto de cero llamas abiertas, iluminación segura y alcohol cero en el manejo de materiales peligrosos?",
        "fuente": "National Archives of Korea & Korea Railroad Safety Studies (1977 Iri Station Dynamite Explosion Inquiry)"
    },
    {
        "id": "2027-316",
        "fecha": "12 NOVIEMBRE",
        "fechaPublicacion": "2027-11-12",
        "expediente": "#316 (2027)",
        "carpeta": "1996-11-12-colision-aerea-charkhi-dadri-india-idioma-tcas",
        "titular": "BARRERA EN EL IDIOMA: CHARKHI DADRI 1996",
        "palabraResaltada": "IDIOMA",
        "subtitulo": "Peor colisión aérea de la historia (349 muertos) sobre India por malentendido en inglés aeronáutico, radar primario y falta de TCAS.",
        "etiquetaImagen": "COMUNICACIÓN OPERATIVA · TCAS Y RADAR SECUNDARIO",
        "tipoRiesgo": "Competencia Lingüística, Corredores Segregados y Sistemas Anticolisión",
        "parrafos": [
            "El 12 de noviembre de 1996, sobre Charkhi Dadri cerca de Nueva Delhi, un Boeing 747 de Saudia y un Ilyushin Il-76 kazajo chocaron frontalmente a 14.000 pies dentro de nubes, causando la muerte de las 349 personas a bordo en la colisión en vuelo más mortífera de la historia.",
            "El piloto kazajo tenía dominio deficiente del inglés aeronáutico y confundió la conversión de metros a pies, descendiendo hacia el nivel del 747. El viejo radar primario de Nueva Delhi carecía de lectura de altitud y ningún avión llevaba sistema anticolisión TCAS.",
            "La catástrofe llevó a India a exigir TCAS y radar secundario obligatorios, separar corredores de entrada y salida, e impulsó los exámenes mundiales de competencia lingüística en inglés aeronáutico establecidos por la OACI."
        ],
        "puntosClave": [
            "Dominio insuficiente del idioma operativo común que provocó un error fatal en la altitud autorizada.",
            "Confusión adicional de unidades entre el sistema métrico en altímetros soviéticos y pies internacionales.",
            "Ausencia simultánea de radar secundario de altitud en tierra y de sistema anticolisión electrónico TCAS a bordo.",
            "Imposición global de certificación lingüística OACI, corredores unidireccionales y obligatoriedad del TCAS."
        ],
        "pregunta": "¿Asegura su empresa comprensión lingüística verificada y estandarización de unidades cuando trabajan equipos multinacionales?",
        "fuente": "Court of Inquiry Government of India (Justice R.C. Lahoti Report, Mid-Air Collision at Charkhi Dadri, 1997)"
    },
    {
        "id": "2027-317",
        "fecha": "13 NOVIEMBRE",
        "fechaPublicacion": "2027-11-13",
        "expediente": "#317 (2027)",
        "carpeta": "1985-11-13-tragedia-armero-nevado-del-ruiz-lahar-alertas",
        "titular": "EL MAPA EN EL ESCRITORIO: LA TRAGEDIA DE ARMERO",
        "palabraResaltada": "MAPA",
        "subtitulo": "Lahar volcánico del Nevado del Ruiz sepulta la ciudad colombiana de Armero (>23.000 muertos) pese a mapas exactos entregados un mes antes.",
        "etiquetaImagen": "GESTIÓN DEL RIESGO · ALERTAS TEMPRANAS",
        "tipoRiesgo": "Comunicación del Riesgo, Evacuación Oportuna y Ordenamiento Territorial",
        "parrafos": [
            "El 13 de noviembre de 1985, una erupción moderada del volcán Nevado del Ruiz fundió parte de su glaciar desatando avalanchas volcánicas (lahares) de 40 metros que a las 11:30 de la noche sepultaron sin sirenas ni evacuación la ciudad de Armero, matando a más de 23.000 personas.",
            "Exactamente un mes antes, geólogos habían entregado un mapa oficial de amenaza que marcaba en rojo la destrucción total de Armero. Sin embargo, el temor al impacto económico y la falta de protocolos impidieron transformar la ciencia en una orden de evacuación oportuna.",
            "Armero transformó la gestión de desastres en América Latina, creando el Sistema Nacional de Prevención de Desastres y probando que un mapa de riesgo guardado en un escritorio jamás salva vidas sin sirenas, educación y decisión oportuna."
        ],
        "puntosClave": [
            "Emplazamiento urbano consolidado directamente sobre el abanico aluvial histórico de avalanchas volcánicas.",
            "Pronóstico científico exacto entregado con un mes de antelación que no se tradujo en evacuación preventiva.",
            "Ausencia de sirenas comunitarias, rutas de escape hacia zonas altas y cadena clara de autoridad de evacuación.",
            "Creación de sistemas nacionales de gestión del riesgo y redes telemétricas volcánicas de alerta temprana."
        ],
        "pregunta": "¿Se traducen los mapas de riesgo de su planta en sirenas, simulacros y autoridad clara para evacuar sin demoras?",
        "fuente": "Servicio Geológico Colombiano & UNESCO / UNDRO (Technical Assessment of the 1985 Nevado del Ruiz Eruption and Armero Lahars)"
    },
    {
        "id": "2027-318",
        "fecha": "14 NOVIEMBRE",
        "fechaPublicacion": "2027-11-14",
        "expediente": "#318 (2027)",
        "carpeta": "1990-11-14-vuelo-alitalia-404-receptor-ils-zurich-crm",
        "titular": "LA FRUSTRADA ANULADA: EL VUELO ALITALIA 404",
        "palabraResaltada": "ANULADA",
        "subtitulo": "Receptor ILS defectuoso sin bandera de alerta y capitán que revoca la frustrada del copiloto causan impacto en Zúrich (46 muertos).",
        "etiquetaImagen": "FACTORES HUMANOS · CRM Y COMPARADORES",
        "tipoRiesgo": "Fallas Silenciosas de Instrumentos y Respeto a la Voz de Parada",
        "parrafos": [
            "El 14 de noviembre de 1990, el DC-9 del vuelo 404 de Alitalia con 46 personas aproximaba de noche a Zúrich cuando voló 1.300 pies bajo la senda segura e impactó la ladera boscosa del monte Stadlerberg sin sobrevivientes.",
            "El receptor ILS del capitán tenía una falla interna que congeló la aguja en el centro sin bandera roja e inhibió la alarma GPWS. El panel sano del copiloto sí mostraba el peligro: este inició correctamente una aproximación frustrada, pero el capitán la anuló autoritariamente empujando el avión hacia la montaña.",
            "La tragedia obligó a reemplazar los receptores defectuosos por sistemas con comparador automático entre paneles y consagró la regla inviolable de CRM: cualquier orden de frustrada o parada por seguridad se ejecuta primero sin discusión."
        ],
        "puntosClave": [
            "Falla silenciosa en el receptor ILS que mostró indicación centrada falsa sin bandera de advertencia e inhibió el GPWS.",
            "Ausencia de un comparador automático que alertara la discrepancia entre el panel del capitán y el del copiloto.",
            "Revocación autoritaria por el comandante de una maniobra de escape correctamente iniciada por el primer oficial.",
            "Doctrina innegociable: ante una orden de parada o frustrada por seguridad, se ejecuta el escape y se analiza después."
        ],
        "pregunta": "¿Respeta toda jefatura en su empresa la regla de que una voz de 'alto' por seguridad se acata primero y se discute después?",
        "fuente": "Swiss Federal Aircraft Accidents Investigation Bureau (FOCA Final Report No. 1457, Alitalia Flight 404, Stadlerberg)"
    },
    {
        "id": "2027-319",
        "fecha": "15 NOVIEMBRE",
        "fechaPublicacion": "2027-11-15",
        "expediente": "#319 (2027)",
        "carpeta": "1987-11-15-vuelo-continental-1713-hielo-alas-deshielo-denver",
        "titular": "VEINTISIETE MINUTOS EN LA NIEVE: CONTINENTAL 1713",
        "palabraResaltada": "NIEVE",
        "subtitulo": "Espera prolongada tras el deshielo contamina las alas de un DC-9 en Denver con tripulación novata (28 muertos): tablas holdover.",
        "etiquetaImagen": "OPERACIONES INVERNALES · CONCEPTO DE ALA LIMPIA",
        "tipoRiesgo": "Tiempos de Retención Antihielo, Contaminación Alar y Emparejamiento de Tripulaciones",
        "parrafos": [
            "El 15 de noviembre de 1987, durante una nevada húmeda en Denver, el DC-9 del vuelo 1713 de Continental Airlines con 82 personas esperó 27 minutos en fila tras el deshielo por confusiones de rodaje. Al despegar, el ala contaminada entró en pérdida asimétrica volcando el avión con 28 fallecidos.",
            "La NTSB señaló la falta de tiempos máximos certificados tras el deshielo sin reinspección y una programación temeraria que emparejó a un capitán reciente con un copiloto de apenas 36 horas en el modelo.",
            "El desastre impuso las tablas obligatorias de tiempos de retención de fluidos antihielo ('holdover times'), el principio inviolable de 'ala limpia' antes del despegue y la prohibición de emparejar personal sin experiencia consolidada en la misma cabina."
        ],
        "puntosClave": [
            "Superación del tiempo efectivo del fluido glicol durante una demora de 27 minutos bajo nevada continua.",
            "Ausencia de verificación visual externa de superficies antes del despegue ('Clean Aircraft Concept').",
            "Emparejamiento inadecuado de dos pilotos con muy poca experiencia en el modelo de aeronave.",
            "Creación de tablas mandatorias de holdover times y restricciones estrictas de emparejamiento de novatos."
        ],
        "pregunta": "¿Evita su empresa asignar tareas críticas a dos operadores novatos juntos sin acompañamiento de personal experimentado?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-88/09, Continental Airlines Flight 1713, DC-9-14, Denver, CO)"
    },
    {
        "id": "2027-320",
        "fecha": "16 NOVIEMBRE",
        "fechaPublicacion": "2027-11-16",
        "expediente": "#320 (2027)",
        "carpeta": "2023-11-16-incendio-edificio-vestuarios-mina-yongju-luliang-china",
        "titular": "FUEGO EN EL VESTUARIO: YONGJU COAL EN LULIANG",
        "palabraResaltada": "VESTUARIO",
        "subtitulo": "Incendio en edificio auxiliar de duchas y vestuarios mineros en Shanxi con ropa impregnada de carbón y sin rociadores (26 muertos).",
        "etiquetaImagen": "INSTALACIONES AUXILIARES · CARGA DE FUEGO",
        "tipoRiesgo": "Seguridad contra Incendios en Edificios de Superficie, Vestuarios y Evacuación",
        "parrafos": [
            "El 16 de noviembre de 2023, durante el relevo matutino en Luliang, China, un incendio estalló en el vestuario de la segunda planta del edificio de servicios de la minera Yongju Coal Industry, donde colgaban cientos de uniformes impregnados de polvo de carbón y aceites cerca de cableado sobrecargado.",
            "El humo tóxico inundó instantáneamente las escaleras abiertas sin rociadores ni extracción mecánica, atrapando a trabajadores en duchas y pisos superiores con un saldo de 26 muertos y 38 hospitalizados.",
            "El siniestro expuso un sesgo peligroso en la industria: concentrar los controles solo en la zona productiva descuidando vestuarios, oficinas y campamentos. Impulsó inspecciones nacionales exigiendo cableado seguro, separación de ropa contaminada y rociadores en edificios auxiliares."
        ],
        "puntosClave": [
            "Alta carga de fuego por cientos de uniformes laborales impregnados de polvo de carbón y grasas cerca de calor.",
            "Instalaciones eléctricas sobrecargadas en un edificio auxiliar de superficie carente de rociadores automáticos.",
            "Escaleras interiores sin presurización ni compartimentación que propagaron humo letal a duchas y oficinas.",
            "Extensión obligatoria de los mismos estándares HSE de planta productiva hacia vestuarios, comedores y campamentos."
        ],
        "pregunta": "¿Reciben los vestuarios, comedores y oficinas administrativas de su empresa las mismas auditorías contra incendios que la planta?",
        "fuente": "State Council Work Safety Committee of China (Investigation Report on the Yongju Coal Industry Building Fire, Luliang, 2023)"
    },
    {
        "id": "2027-321",
        "fecha": "17 NOVIEMBRE",
        "fechaPublicacion": "2027-11-17",
        "expediente": "#321 (2027)",
        "carpeta": "2013-11-17-vuelo-tatarstan-363-frustrada-desorientacion-kazan",
        "titular": "ATROFIA DEL VUELO MANUAL: TATARSTAN 363 EN KAZÁN",
        "palabraResaltada": "MANUAL",
        "subtitulo": "Pérdida de control durante aproximación frustrada en Boeing 737 por falta de entrenamiento real y licencias cuestionadas (50 muertos).",
        "etiquetaImagen": "COMPETENCIA OPERACIONAL · AUTOMATIZACIÓN",
        "tipoRiesgo": "Degradación de Destrezas Manuales, Auditoría de Licencias y Simulación",
        "parrafos": [
            "El 17 de noviembre de 2013, al frustrar una aproximación nocturna desalineada en Kazán, Rusia, el Boeing 737-500 del vuelo 363 de Tatarstan Airlines se desconectó del piloto automático, elevó bruscamente la nariz y cayó luego en picado vertical de 75 grados contra la pista matando a las 50 personas a bordo.",
            "El comité MAK descubrió que el capitán —antiguo navegante— nunca había ejecutado satisfactoriamente una frustrada manual completa en vuelo real y se hallaron deficiencias graves y adulteraciones en centros de entrenamiento y licencias.",
            "El accidente revocó la licencia de la aerolínea e impuso la práctica obligatoria de frustradas manuales en simuladores certificados, recordando que la dependencia ciega de la automatización atrofia las destrezas manuales esenciales."
        ],
        "puntosClave": [
            "Desconexión del piloto automático en canal único que exigió vuelo manual inmediato durante una maniobra dinámica.",
            "Desorientación espacial severa del comandante llevándolo a empujar la nariz del avión en picado casi vertical.",
            "Deficiencias sistémicas en la validación de licencias y ausencia de práctica real en simuladores certificados.",
            "Reincorporación obligatoria del entrenamiento en destrezas manuales para contrarrestar la dependencia tecnológica."
        ],
        "pregunta": "¿Entrena periódicamente a sus operadores para controlar manualmente un proceso crítico si falla el sistema automático?",
        "fuente": "Interstate Aviation Committee (MAK Final Report, Boeing 737-500 VQ-BBN, Tatarstan Airlines Flight 363, Kazan)"
    },
    {
        "id": "2027-322",
        "fecha": "18 NOVIEMBRE",
        "fechaPublicacion": "2027-11-18",
        "expediente": "#322 (2027)",
        "carpeta": "1996-11-18-incendio-eurotunel-canal-de-la-mancha-galeria-servicio",
        "titular": "LA GALERÍA QUE SALVÓ 34 VIDAS: EUROTÚNEL 1996",
        "palabraResaltada": "GALERÍA",
        "subtitulo": "Incendio a 1.000 °C en tren lanzadera de camiones bajo el Canal de la Mancha: 0 muertos gracias al túnel central presurizado.",
        "etiquetaImagen": "INGENIERÍA DE TÚNELES · ESCAPE PRESURIZADO",
        "tipoRiesgo": "Incendios en Túneles Submarinos, Presión Positiva y Estaciones Seguras",
        "parrafos": [
            "El 18 de noviembre de 1996, a 19 kilómetros de Francia bajo el Canal de la Mancha, un camión de poliestireno ardió sobre un tren lanzadera dentro del Eurotúnel. Una falla eléctrica detuvo el convoy a 40 metros bajo el mar con temperaturas superiores a 1.000 °C que fundieron 500 metros de bóveda.",
            "A diferencia de tragedias en túneles simples, las 34 personas a bordo sobrevivieron sin pérdidas fatales gracias al tercer túnel central de servicio independiente bajo presión positiva de aire limpio, conectado cada 375 metros mediante puertas cortafuegos estancas por donde accedieron los bomberos.",
            "La investigación confirmó el éxito de la galería presurizada e impulsó vagones cerrados con detección temprana en terminal y sistemas automáticos de niebla de agua a alta presión en túneles de gran longitud."
        ],
        "puntosClave": [
            "Propagación feroz de fuego en camión de poliestireno sobre vagón semiabierto superando 1.000 °C bajo el mar.",
            "Falla eléctrica de tracción que impidió al tren incendiado completar su salida del túnel hacia el exterior.",
            "Éxito salvador del tercer túnel central independiente con presión positiva y compuertas cortafuegos cada 375 m.",
            "Adopción mundial de galerías de escape presurizadas y estaciones de supresión por niebla de agua en túneles largos."
        ],
        "pregunta": "¿Disponen sus salas de control o refugios de emergencia de presión positiva de aire limpio para resistir una invasión de humo?",
        "fuente": "Channel Tunnel Safety Authority (Inquiry Report into the Fire on Heavy Goods Vehicle Shuttle 7539, November 1996)"
    },
    {
        "id": "2027-323",
        "fecha": "19 NOVIEMBRE",
        "fechaPublicacion": "2027-11-19",
        "expediente": "#323 (2027)",
        "carpeta": "2010-11-19-explosion-metano-mina-pike-river-nueva-zelanda",
        "titular": "VEINTIÚN ALERTAS IGNORADAS: LA MINA PIKE RIVER",
        "palabraResaltada": "ALERTAS",
        "subtitulo": "Explosión de metano atrapa a 29 mineros en Nueva Zelanda tras ignorar 21 reportes críticos y colocar el ventilador bajo tierra.",
        "etiquetaImagen": "GOBERNANZA HSE · RESPONSABILIDAD DIRECTIVA",
        "tipoRiesgo": "Cultura de Producción sobre Seguridad, Ventilación Subterránea y Debida Diligencia",
        "parrafos": [
            "El 19 de noviembre de 2010, en Nueva Zelanda, una explosión de gas metano recorrió el túnel principal de la mina de carbón Pike River atrapando a 29 trabajadores; solo dos obreros cerca de la boca sobrevivieron antes de que una segunda detonación sellara la mina.",
            "La Comisión Real descubrió que el ventilador principal había sido instalado irresponsablemente bajo tierra quedando destruido al instante, no había segunda salida practicable y el directorio ignoró 21 reportes de metano explosivo en siete semanas presionado por deudas y metas de embarque.",
            "Pike River transformó la legislación laboral neozelandesa: creó el regulador independiente WorkSafe e impuso responsabilidad personal legal directa a los directores corporativos en la diligencia debida preventiva."
        ],
        "puntosClave": [
            "Instalación antitécnica del ventilador principal dentro del subsuelo, destruido en la primera explosión.",
            "Ausencia de una segunda vía de escape practicable y mantenimiento deficiente de sensores de metano.",
            "Desatención ejecutiva de 21 alertas explosivas de gas en siete semanas por presión de metas de producción.",
            "Reforma legal estableciendo deber fiduciario personal de diligencia debida en salud y seguridad para directores."
        ],
        "pregunta": "¿Analiza la alta dirección de su organización los reportes críticos de alertas e incidentes con la misma prioridad que los financieros?",
        "fuente": "Royal Commission on the Pike River Coal Mine Tragedy (Government of New Zealand Final Report, October 2012)"
    },
    {
        "id": "2027-324",
        "fecha": "20 NOVIEMBRE",
        "fechaPublicacion": "2027-11-20",
        "expediente": "#324 (2027)",
        "carpeta": "1968-11-20-desastre-mina-farmington-west-virginia-ley-msha",
        "titular": "LA LEY NACIDA DEL DOLOR: FARMINGTON N.º 9",
        "palabraResaltada": "LEY",
        "subtitulo": "Explosión de metano y polvo de carbón sepulta a 78 mineros en Virginia Occidental: origen directo de la Ley de Minas de 1969 y MSHA.",
        "etiquetaImagen": "LEGISLACIÓN PREVENTIVA · DERECHO A RECHAZAR",
        "tipoRiesgo": "Fiscalización Estatal Coercitiva, Polvo Respirable y Seguridad Minera",
        "parrafos": [
            "El 20 de noviembre de 1968, en Farmington, Virginia Occidental, una explosión colosal de metano y polvo sacudió la mina Consol n.º 9 cuando trabajaban 99 mineros. Solo 21 lograron salir antes de que incendios continuos obligaran a sellar los pozos con hormigón dejando sepultados a 78 hombres.",
            "La mina acumulaba decenas de citaciones por ventilación deficiente y polvo seco sin inertizar, pero la ley vigente carecía de multas coercitivas reales y límites de polvo respirable.",
            "Trece meses después, el Congreso promulgó la histórica Ley Federal de Seguridad y Salud en Minas de Carbón de 1969: inspecciones federales trimestrales, límites estrictos de polvo y metano, derecho a rechazar trabajo inseguro y la base directa para crear MSHA y OSHA."
        ],
        "puntosClave": [
            "Historial documentado de violaciones reiteradas en ventilación e inertización de polvo sin sanciones coercitivas.",
            "Propagación continua de incendios subterráneos que impidió el rescate obligando al sellado hermético de pozos.",
            "Ausencia previa de regulación federal estricta contra el polvo respirable causante del pulmón negro.",
            "Promulgación de la Coal Act de 1969 consagrando inspecciones obligatorias y el derecho a rechazar tareas inseguras."
        ],
        "pregunta": "¿Se garantiza y protege efectivamente en su empresa el derecho de todo trabajador a negarse a ejecutar una tarea insegura?",
        "fuente": "U.S. Bureau of Mines & MSHA Historical Archive (Consol No. 9 Mine Explosion, Farmington, West Virginia, 1968)"
    },
    {
        "id": "2027-325",
        "fecha": "21 NOVIEMBRE",
        "fechaPublicacion": "2027-11-21",
        "expediente": "#325 (2027)",
        "carpeta": "1980-11-21-incendio-hotel-mgm-grand-las-vegas-rociadores-humo",
        "titular": "HUMO POR LOS CONDUCTOS: EL HOTEL MGM GRAND",
        "palabraResaltada": "CONDUCTOS",
        "subtitulo": "Falla eléctrica sin rociadores en casino de Las Vegas bombea humo letal por el aire acondicionado a 26 pisos (85 muertos).",
        "etiquetaImagen": "EDIFICIOS EN ALTURA · CONTROL DE HUMOS",
        "tipoRiesgo": "Rociadores Automáticos, Compuertas Cortahumo HVAC y Escaleras de Escape",
        "parrafos": [
            "El 21 de noviembre de 1980, un cortocircuito en una cocina de planta baja del Hotel MGM Grand en Las Vegas encendió el casino carente de rociadores por una laguna legal. Aunque el fuego jamás llegó a los pisos altos, el aire acondicionado sin compuertas cortahumo bombeó gases letales a toda la torre de 26 pisos.",
            "Las puertas de escaleras se cerraban con traba impidiendo reingresar a los pisos si se llenaban de humo y las alarmas no sonaron arriba. Murieron 85 personas —75 por inhalación de humo lejos del fuego— y 650 resultaron heridas.",
            "El desastre revolucionó los códigos hoteleros y de edificios en altura: impuso rociadores automáticos totales sin exenciones, compuertas cortahumo en HVAC, escaleras presurizadas con reingreso seguro y alarmas respaldadas en cada recinto."
        ],
        "puntosClave": [
            "Exención legal antitécnica que dejó la enorme planta baja del casino desprovista de rociadores automáticos.",
            "Propagación vertical masiva de humo tóxico y CO por conductos de climatización sin compuertas cortahumo.",
            "Puertas de escaleras de emergencia con bloqueo automático que impidieron el reingreso al llenarse de humo.",
            "Imposición global de rociadores integrales, control automático de HVAC y escaleras presurizadas en torres."
        ],
        "pregunta": "¿Se detiene automáticamente su sistema de aire acondicionado y cierran las compuertas cortahumo al activarse un detector?",
        "fuente": "National Fire Protection Association (NFPA Investigation Report on the MGM Grand Hotel Fire, Las Vegas, Nevada, 1980)"
    },
    {
        "id": "2027-326",
        "fecha": "22 NOVIEMBRE",
        "fechaPublicacion": "2027-11-22",
        "expediente": "#326 (2027)",
        "carpeta": "1950-11-22-colision-ferroviaria-kew-gardens-nueva-york-frenado",
        "titular": "ALCANCE EN HORA PUNTA: KEW GARDENS 1950",
        "palabraResaltada": "ALCANCE",
        "subtitulo": "Choque por alcance de trenes suburbanos en Queens tras acelerar después de señal restrictiva (78 muertos): control automático ASC.",
        "etiquetaImagen": "FERROCARRIL SUBURBANO · CONTROL DE VELOCIDAD",
        "tipoRiesgo": "Rebase de Señales Restrictivas, Efecto Telescópico y Frenado Automático ASC",
        "parrafos": [
            "El 22 de noviembre de 1950, en hora punta en Queens, Nueva York, un tren suburbano de Long Island Rail Road abarrotado con 1.200 viajeros aceleró a 65 km/h tras rebasar una señal restrictiva que limitaba a 24 km/h, embistiendo por detrás a otro convoy detenido por falla de frenos.",
            "El coche delantero montó telescópicamente 18 metros dentro del último vagón del tren detenido, causando 78 muertos y más de 360 heridos. La ICC determinó la insuficiencia de depender únicamente de la obediencia visual del conductor.",
            "La tragedia forzó la implantación del Control Automático de Velocidad en cabina (ASC), capaz de aplicar frenado de emergencia autónomo ante excesos tras señales restrictivas, sentando estándares para cercanías de alta densidad."
        ],
        "puntosClave": [
            "Aceleración inadmisible tras superar una señal de precaución y parada que obligaba a circular a velocidad reducida.",
            "Ausencia de supervisión automática de velocidad en cabina capaz de corregir el desvío del maquinista.",
            "Efecto telescópico severo por impacto trasero a alta velocidad en coches de cercanías abarrotados.",
            "Implantación obligatoria del sistema de Control Automático de Velocidad (ASC) y refuerzo estructural antiescalamiento."
        ],
        "pregunta": "¿Cuenta la maquinaria móvil o los vehículos de su flota con limitadores automáticos de velocidad en zonas de alto riesgo?",
        "fuente": "Interstate Commerce Commission (ICC Investigation Report No. 3369, Long Island Rail Road Collision, Kew Gardens, NY)"
    },
    {
        "id": "2027-327",
        "fecha": "23 NOVIEMBRE",
        "fechaPublicacion": "2027-11-23",
        "expediente": "#327 (2027)",
        "carpeta": "1980-11-23-terremoto-irpinia-italia-proteccion-civil-sismica",
        "titular": "CUARENTA Y OCHO HORAS DE SILENCIO: IRPINIA 1980",
        "palabraResaltada": "SILENCIO",
        "subtitulo": "Sismo M6.9 en el sur de Italia deja 2.483 muertos y expone la falta de comunicaciones y mando unificado: nace la Protección Civil.",
        "etiquetaImagen": "GESTIÓN DE CRISIS · MANDO UNIFICADO Y RADIO",
        "tipoRiesgo": "Comunicaciones de Emergencia, Vulnerabilidad Sísmica y Respuesta Coordinada",
        "parrafos": [
            "El 23 de noviembre de 1980, un terremoto de magnitud 6,9 sacudió durante 90 segundos la región montañosa de Irpinia en Italia, derrumbando pueblos de piedra y bloques modernos sin normas sísmicas con 2.483 muertos y 280.000 desplazados.",
            "El colapso total de las líneas telefónicas y la ausencia de un mando nacional unificado dejaron a cientos de localidades aisladas durante casi 48 horas sin rescate ni atención médica mientras sobrevivientes aguardaban bajo los escombros.",
            "La autocrítica impulsada por el presidente Pertini creó en 1981 el moderno Departamento de Protección Civil de Italia, actualizó los mapas sísmicos nacionales y profesionalizó las comunicaciones radiales y satelitales redundantes."
        ],
        "puntosClave": [
            "Construcción de edificios modernos y viviendas rurales sin criterios sismorresistentes ni control de calidad.",
            "Dependencia absoluta de telefonía fija convencional que colapsó en el primer minuto de la emergencia.",
            "Ausencia de un comando unificado de incidentes retrasando dos días el despliegue de maquinaria de rescate.",
            "Creación institucional del Departamento de Protección Civil y redes de comunicación redundantes independientes."
        ],
        "pregunta": "¿Dispone su comité de crisis de radios independientes o telefonía satelital si colapsa la red celular y eléctrica?",
        "fuente": "Dipartimento della Protezione Civile Italia & INGV (Memoria Tecnica del Terremoto dell'Irpinia, 23 Novembre 1980)"
    },
    {
        "id": "2027-328",
        "fecha": "24 NOVIEMBRE",
        "fechaPublicacion": "2027-11-24",
        "expediente": "#328 (2027)",
        "carpeta": "2012-11-24-incendio-fabrica-textil-tazreen-fashions-daca",
        "titular": "LA ALARMA QUE MANDARON IGNORAR: TAZREEN FASHIONS",
        "palabraResaltada": "ALARMA",
        "subtitulo": "Supervisores retienen a obreros tras sonar sirena de incendio en fábrica de 9 pisos sin escaleras exteriores en Daca (117 muertos).",
        "etiquetaImagen": "SEGURIDAD HUMANA · EVACUACIÓN INMEDIATA",
        "tipoRiesgo": "Cultura de Evacuación, Escaleras Interiores Sin Salida y Almacenes Ilegales",
        "parrafos": [
            "El 24 de noviembre de 2012, en Daca, Bangladés, un cortocircuito en un almacén ilegal de algodón en la planta baja de la textil Tazreen Fashions de nueve pisos bloqueó las tres escaleras interiores, que descargaban adentro del mismo piso incendiado.",
            "Cuando sonaron oportunamente las alarmas de fuego, varios supervisores aseguraron que era un falso simulacro y cerraron salidas para no detener las cuotas de costura. Al invadir el humo negro los pisos altos, 117 trabajadores murieron asfixiados o al saltar al vacío.",
            "Tazreen grabó dos reglas inviolables en la seguridad laboral global: toda alarma de incendio obliga a evacuar de inmediato sin que ningún jefe pueda retener al personal, y todo edificio multipiso requiere escaleras estancas con descarga directa al exterior."
        ],
        "puntosClave": [
            "Almacenamiento ilegal de alta carga combustible (algodón e hilos) en la planta baja bloqueando la salida.",
            "Diseño mortal de escaleras interiores que desembocaban en medio de la planta incendiada en lugar de salir a calle.",
            "Orden temeraria de supervisores de ignorar la alarma de incendio para mantener la producción en marcha.",
            "Principio absoluto de evacuación inmediata ante toda alarma e instalación de escaleras exteriores seguras."
        ],
        "pregunta": "¿Tiene claro todo su personal que ante una alarma de incendio se evacúa de inmediato sin esperar permiso del jefe de turno?",
        "fuente": "International Labour Organization (ILO) & Bangladesh Ministry of Home Affairs Inquiry (Tazreen Fashions Fire, 2012)"
    },
    {
        "id": "2027-329",
        "fecha": "25 NOVIEMBRE",
        "fechaPublicacion": "2027-11-25",
        "expediente": "#329 (2027)",
        "carpeta": "2021-11-25-explosion-metano-mina-listvyazhnaya-kemerovo-rusia",
        "titular": "DETECTORES MANIPULADOS: LA MINA LISTVYAZHNAYA",
        "palabraResaltada": "MANIPULADOS",
        "subtitulo": "Explosión de metano mata a 51 mineros y rescatistas en Siberia tras falsificar lecturas de gas y silenciar alertas laborales.",
        "etiquetaImagen": "ÉTICA PREVENTIVA · INTEGRIDAD DE MONITOREO",
        "tipoRiesgo": "Manipulación de Sensores de Gas, Presión Productiva y Auditoría Corrupta",
        "parrafos": [
            "El 25 de noviembre de 2021, en la cuenca de Kuzbass, Rusia, una explosión de gas metano en la mina de carbón Listvyazhnaya cobró la vida de 46 mineros y 5 rescatistas en medio de densas nubes de monóxido de carbono.",
            "La investigación judicial destapó que para evitar paradas de maquinaria, la gerencia había manipulado sensores de metano, falsificado registros digitales e intimidado con descuentos salariales a obreros que reportaron humo y mareos días antes, mientras inspectores firmaban actas sin bajar a la mina.",
            "El arresto penal de directivos e inspectores reafirmó una verdad innegociable: adulterar detectores de gas, castigar reportes de riesgo y firmar inspecciones falsas convierte una operación en una trampa criminal."
        ],
        "puntosClave": [
            "Manipulación deliberada de detectores de metano y falsificación digital de registros atmosféricos de control.",
            "Represalias salariales y coerción contra mineros que alertaron sobre fuego latente y concentraciones explosivas.",
            "Corrupción en la fiscalización externa con actas favorables emitidas sin inspección presencial en los frentes.",
            "Necesidad de telemetría inviolable, canales anónimos protegidos de denuncia y responsabilidad penal efectiva."
        ],
        "pregunta": "¿Cuenta su empresa con canales protegidos y auditables para reportar riesgos graves sin temor a represalias laborales?",
        "fuente": "Rostekhnadzor & Investigative Committee of the Russian Federation (Listvyazhnaya Coal Mine Explosion Report, Kemerovo, 2021)"
    },
    {
        "id": "2027-330",
        "fecha": "26 NOVIEMBRE",
        "fechaPublicacion": "2027-11-26",
        "expediente": "#330 (2027)",
        "carpeta": "1979-11-26-incendio-cabina-vuelo-pia-740-estufa-portatil-yeda",
        "titular": "COMBUSTIBLE EN EL EQUIPAJE: EL VUELO PIA 740",
        "palabraResaltada": "EQUIPAJE",
        "subtitulo": "Incendio incontrolable en cabina de Boeing 707 atribuido a estufa portátil de queroseno en equipaje de mano (156 muertos).",
        "etiquetaImagen": "MERCANCÍAS PELIGROSAS · CONTROL DE ACCESO",
        "tipoRiesgo": "Artículos Prohibidos Inflamables, Despresurización de Envases e Incendio en Cabina",
        "parrafos": [
            "El 26 de noviembre de 1979, 21 minutos después de despegar de Yeda, Arabia Saudita, un incendio voraz estalló en la parte trasera de la cabina de pasajeros del Boeing 707 del vuelo 740 de Pakistan International Airlines con 156 personas a bordo.",
            "En menos de diez minutos el fuego y el humo denso inutilizaron los controles o incapacitaron a los pilotos durante el retorno de emergencia, estrellándose la nave en montañas al norte de Taif sin sobrevivientes. La causa más probable fue una estufa portátil de queroseno en equipaje de mano que fugó al bajar la presión en ascenso.",
            "La catástrofe endureció drásticamente las normas internacionales de la OACI y controles de rayos X contra hornillos portátiles, combustibles líquidos y cilindros inflamables en equipaje de pasajeros."
        ],
        "puntosClave": [
            "Ingreso no detectado de artículos domésticos con combustible inflamable dentro de un espacio cerrado presurizado.",
            "Fuga de líquido inflamable provocada por el diferencial de presión durante el ascenso en cabina.",
            "Propagación vertiginosa de fuego y humo tóxico inutilizando la aeronave en menos de diez minutos.",
            "Refuerzo estricto de controles de acceso y escaneo de mercancías peligrosas prohibidas en transporte."
        ],
        "pregunta": "¿Controla su planta el ingreso de combustibles, aerosoles o baterías dañadas no autorizadas en vehículos o bolsos?",
        "fuente": "Presidency of Civil Aviation of Saudi Arabia & ICAO Circular (Aircraft Accident Digest, PIA Flight 740, AP-AWZ, 1979)"
    },
    {
        "id": "2027-331",
        "fecha": "27 NOVIEMBRE",
        "fechaPublicacion": "2027-11-27",
        "expediente": "#331 (2027)",
        "carpeta": "1983-11-27-vuelo-avianca-011-mejorada-del-campo-madrid-gpws",
        "titular": "BUENO, BUENO ANTE EL PULL UP: AVIANCA 011",
        "palabraResaltada": "PULL UP",
        "subtitulo": "Error de carta de aproximación y desatención a 14 segundos de alarmas GPWS en un Boeing 747 en Madrid (181 fallecidos).",
        "etiquetaImagen": "FACTORES HUMANOS · RESPUESTA A ALARMAS GPWS",
        "tipoRiesgo": "Vuelo Controlado contra el Terreno (CFIT), Modelo Mental Erróneo y Alarmas",
        "parrafos": [
            "El 27 de noviembre de 1983, el Boeing 747 del vuelo 011 de Avianca con 192 personas aproximaba de noche a Madrid-Barajas cuando descendió más de mil pies bajo el perfil seguro y rozó tres colinas en Mejorada del Campo, cobrando 181 vidas con 11 sobrevivientes.",
            "Apurado por recuperar retraso, el comandante ingresó erróneamente coordenadas y malinterpretó la carta de aproximación. Durante los últimos 14 segundos la alarma GPWS gritó insistentemente 'Pull Up', pero el capitán respondió con calma 'bueno, bueno' sin jalar el avión hacia arriba por un modelo mental erróneo.",
            "El siniestro consagró la doctrina férrea de la aviación civil: frente a una alarma crítica Pull Up nocturna o en nubes, jamás se duda ni se verifica el mapa; se ejecuta reflejamente el escape inmediato a máxima potencia."
        ],
        "puntosClave": [
            "Prisa operativa por recuperar retraso que indujo errores en el ingreso de coordenadas y lectura de carta.",
            "Modelo mental erróneo consolidado haciendo creer al piloto que se encontraba sobre terreno despejado.",
            "Respuesta pasiva ('bueno, bueno') ante 14 segundos de alarmas sonoras perentorias Pull Up del sistema GPWS.",
            "Entrenamiento reflejo obligatorio de escape inmediato a máxima potencia ante toda alerta crítica de terreno."
        ],
        "pregunta": "¿Responden sus operadores de manera inmediata y estandarizada ante una alarma roja crítica sin dudar ni silenciarla?",
        "fuente": "Comisión de Investigación de Accidentes de Aviación Civil de España (CIAIAC Informe A-042/1983, Avianca 011, HK-2910)"
    },
    {
        "id": "2027-332",
        "fecha": "28 NOVIEMBRE",
        "fechaPublicacion": "2027-11-28",
        "expediente": "#332 (2027)",
        "carpeta": "1942-11-28-incendio-club-cocoanut-grove-boston-nfpa-101",
        "titular": "LA PUERTA GIRATORIA TRABADA: COCOANUT GROVE",
        "palabraResaltada": "GIRATORIA",
        "subtitulo": "Incendio en club nocturno abarrotado de Boston mata a 492 personas: nacimiento del código moderno NFPA 101 de Seguridad Humana.",
        "etiquetaImagen": "SEGURIDAD HUMANA · CÓDIGO NFPA 101",
        "tipoRiesgo": "Puertas Batientes hacia el Exterior, Aforo Máximo y Decoración Ignífuga",
        "parrafos": [
            "El 28 de noviembre de 1942, en Boston, más de mil clientes —más del doble del aforo legal— llenaban el club Cocoanut Grove cuando un fósforo encendió decoraciones artificiales altamente inflamables, propagando una bola de fuego por todo el local en menos de dos minutos.",
            "La multitud empujó desde ambos lados la única puerta giratoria principal hasta trabarla en un tapón humano impenetrable, mientras las salidas alternas estaban cerradas con candados, ocultas o abrían hacia adentro. Murieron 492 personas en el incendio de club más letal de Estados Unidos.",
            "La catástrofe reformó para siempre el código NFPA 101: exigió puertas batientes hacia el exterior junto a toda puerta giratoria, barras antipánico, iluminación de emergencia con baterías, decoraciones ignífugas, rociadores y control estricto de aforos."
        ],
        "puntosClave": [
            "Aforo superior al doble del límite legal combinado con telas y palmeras decorativas altamente inflamables.",
            "Traba mecánica inmediata de la puerta giratoria única bajo el empuje simultáneo de una multitud en pánico.",
            "Salidas secundarias cerradas con candado, disimuladas o con hojas abriendo hacia el interior del recinto.",
            "Transformación histórica del código NFPA 101: puertas exteriores batientes, barras antipánico y luces de emergencia."
        ],
        "pregunta": "¿Abren siempre hacia el exterior en el sentido de la evacuación todas las puertas de emergencia de sus instalaciones?",
        "fuente": "National Fire Protection Association & Boston Fire Department (Report on the Cocoanut Grove Fire, November 28, 1942)"
    },
    {
        "id": "2027-333",
        "fecha": "29 NOVIEMBRE",
        "fechaPublicacion": "2027-11-29",
        "expediente": "#333 (2027)",
        "carpeta": "1973-11-29-incendio-grandes-almacenes-taiyo-kumamoto-japon",
        "titular": "OBRAS CON ROCIADORES APAGADOS: ALMACENES TAIYO",
        "palabraResaltada": "ROCIADORES",
        "subtitulo": "Incendio durante remodelación en tienda de 9 pisos en Kumamoto con rociadores desconectados y escaleras bloqueadas (104 muertos).",
        "etiquetaImagen": "GESTIÓN DE OBRAS · PROTECCIÓN CONTRA INCENDIOS",
        "tipoRiesgo": "Sistemas Contra Incendios Fuera de Servicio, Compartimentación y Acopios",
        "parrafos": [
            "El 29 de noviembre de 1973, en Kumamoto, Japón, un incendio en cajas junto a una escalera de los grandes almacenes Taiyo de nueve pisos —con 1.400 personas adentro durante obras de ampliación— mató a 104 personas y dejó 124 heridos, mayormente por monóxido de carbono.",
            "Para facilitar la reforma se habían desconectado los rociadores automáticos sin medidas compensatorias, las persianas cortafuegos estaban obstruidas por estanterías y las escaleras de escape se hallaban bloqueadas por mercancía y materiales de obra.",
            "La tragedia llevó a Japón a reformar retroactivamente su Ley de Servicios contra Incendios, exigiendo rociadores en todos los comercios existentes, prohibiendo obras con sistemas desconectados en presencia de público y garantizando pasillos despejados."
        ],
        "puntosClave": [
            "Desconexión del sistema de rociadores automáticos por remodelación sin guardia de fuego ni medidas compensatorias.",
            "Obstrucción de persianas cortafuegos automáticas con mercancías anulando la compartimentación entre pisos.",
            "Bloqueo de escaleras y rutas de evacuación con cajas, bultos y materiales de construcción en horario abierto.",
            "Reforma legal retroactiva prohibiendo operar locales con sistemas contra incendios inhabilitados durante obras."
        ],
        "pregunta": "¿Aplica su empresa un permiso formal de deshabilitación con guardia permanente si desconecta temporalmente un rociador?",
        "fuente": "Fire and Disaster Management Agency of Japan (FDMA Report on the Taiyo Department Store Fire, Kumamoto, 1973)"
    },
    {
        "id": "2027-334",
        "fecha": "30 NOVIEMBRE",
        "fechaPublicacion": "2027-11-30",
        "expediente": "#334 (2027)",
        "carpeta": "2004-11-30-vuelo-lion-air-538-aquaplaning-cizalladura-solo",
        "titular": "HIDROPLANEO SIN REVERSA: EL VUELO LION AIR 538",
        "palabraResaltada": "HIDROPLANEO",
        "subtitulo": "MD-82 rebasa pista inundada en Solo, Indonesia, por aquaplaning, viento de cola e inversor de empuje averiado (25 muertos).",
        "etiquetaImagen": "FRENADO Y SUPERFICIES · PISTAS CONTAMINADAS",
        "tipoRiesgo": "Aquaplaning Dinámico, Viento de Cola y Equipos Diferidos en Mantenimiento",
        "parrafos": [
            "El 30 de noviembre de 2004, bajo tormenta tropical intensa en Solo, Indonesia, el MD-82 del vuelo 538 de Lion Air con 163 ocupantes tocó pista inundada con velocidad excesiva y viento de cola, sufriendo un severo hidroplaneo (aquaplaning) que anuló la eficacia de los frenos.",
            "Además, el inversor de empuje del motor izquierdo tenía una falla no resuelta y no desplegó, impidiendo frenar a tiempo. El avión rebasó la pista, atravesó el terraplén y se partió en dos sobre un cementerio vecino, causando 25 muertos y 142 heridos.",
            "El siniestro impulsó el ranurado transversal de pistas tropicales para drenar agua, reforzó la prohibición de aterrizar con viento de cola sobre agua estancada y exigió calcular estrictamente las penalizaciones de frenado cuando hay equipos diferidos."
        ],
        "puntosClave": [
            "Hidroplaneo dinámico sobre una pista sin ranurado de drenaje cubierta de agua estancada bajo lluvia tropical.",
            "Aproximación continuada con exceso de velocidad y viento de cola sobre una pista corta contaminada.",
            "Falla no resuelta del inversor de empuje izquierdo que redujo drásticamente la capacidad de desaceleración.",
            "Ranurado obligatorio de pistas y cálculo estricto de márgenes de frenado con equipos diferidos en MEL."
        ],
        "pregunta": "¿Evalúa su equipo cómo se combinan el piso resbaladizo y un fallo menor diferido antes de autorizar una maniobra pesada?",
        "fuente": "Komite Nasional Keselamatan Transportasi Indonesia (KNKT Final Report, Lion Air Flight 538, MD-82 PK-LMN, Solo)"
    }
]

# VALIDACIÓN ESTRICTA PRE-GENERACIÓN DE FECHAS EXACTAS (0 DESCALCES)
assert len(CASOS_NOVIEMBRE) == 30, f"Se esperaban 30 casos, se encontraron {len(CASOS_NOVIEMBRE)}"
for idx, c in enumerate(CASOS_NOVIEMBRE, 1):
    expected_fp = f"2027-11-{idx:02d}"
    expected_ft = f"{idx:02d} NOVIEMBRE"
    assert c["fechaPublicacion"] == expected_fp, f"Error fp en {c['id']}: {c['fechaPublicacion']} != {expected_fp}"
    assert c["fecha"] == expected_ft, f"Error fecha en {c['id']}: {c['fecha']} != {expected_ft}"
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-", c["carpeta"])
    assert m is not None, f"Slug inválido en {c['id']}: {c['carpeta']}"
    _, s_mes, s_dia = m.groups()
    assert s_mes == "11" and s_dia == f"{idx:02d}", f"DESCALCE EN {c['id']}: slug tiene {s_mes}-{s_dia} pero debe ser 11-{idx:02d}"

code_lines = [
    "# -*- coding: utf-8 -*-",
    '"""',
    "Generador Maestro Edición 2027 - MES DE NOVIEMBRE COMPLETO (Casos #305 al #334)",
    "30 días consecutivos con curaduría técnica, fechas 100% exactas, portadas Pillow y síntesis Kokoro.",
    "CUARTO TRIMESTRE Q4 (334 DÍAS ACUMULADOS DE 2027).",
    '"""',
    "",
    "import os",
    "import sys",
    "import json",
    "",
    f"NOVIEMBRE_2027_DATA = {json.dumps(CASOS_NOVIEMBRE, indent=4, ensure_ascii=False)}"
]

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(code_lines))

print(f"✓ Archivo {SCRIPT_PATH} creado y validado con 30 casos (0 descalces de fecha).")
