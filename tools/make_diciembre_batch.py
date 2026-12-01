# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_diciembre.py
Genera la estructura de metadatos completa para los 31 días de Diciembre 2027 (#335 al #365).
CIERRE ANUAL EDICIÓN OFICIAL 2027 (365/365 DÍAS).
Incluye validación estricta de correspondencia exacta MM-DD entre slug, fecha y fechaPublicacion.
"""

import os
import re
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_diciembre.py"

CASOS_DICIEMBRE = [
    {
        "id": "2027-335",
        "fecha": "01 DICIEMBRE",
        "fechaPublicacion": "2027-12-01",
        "expediente": "#335 (2027)",
        "carpeta": "1958-12-01-incendio-escuela-our-lady-of-the-angels-chicago-codigos",
        "titular": "ESCALERAS ABIERTAS AL HUMO: OUR LADY OF THE ANGELS",
        "palabraResaltada": "HUMO",
        "subtitulo": "Incendio escolar en Chicago (1958) con 95 fallecidos que impuso el código NFPA 101, puertas cortafuegos y rociadores obligatorios en escuelas.",
        "etiquetaImagen": "PROTECCIÓN CONTRA INCENDIOS · COMPARTIMENTACIÓN",
        "tipoRiesgo": "Propagación Vertical de Humo, Códigos de Vida y Simulacros Escolares",
        "parrafos": [
            "El 1 de diciembre de 1958, un incendio en un depósito de basura en el sótano de la escuela Our Lady of the Angels en Chicago ascendió velozmente por una escalera abierta sin puertas cortafuegos hasta el segundo piso, atrapando a decenas de alumnos y docentes en aulas con pasillos inundados de humo tóxico.",
            "El edificio de 1910 había quedado exento de códigos modernos mediante cláusulas de antigüedad: carecía de rociadores automáticos, detectores de humo y alarma conectada directamente a bomberos. Fallecieron 92 niños y 3 religiosas, exponiendo brutalmente el costo de diferir actualizaciones de seguridad de vida.",
            "La tragedia detonó la reforma más profunda de códigos escolares en la historia de Estados Unidos: la NFPA impuso puertas cortafuegos con cierre automático en escaleras, alarmas enlazadas a bomberos, simulacros mensuales obligatorios y la eliminación progresiva de exenciones por antigüedad."
        ],
        "puntosClave": [
            "Escaleras interiores abiertas sin puertas cortafuegos que actuaron como chimenea directa hacia el segundo piso.",
            "Almacenamiento de residuos combustibles junto a la base de una ruta principal de evacuación vertical.",
            "Exención normativa por antigüedad que mantuvo un edificio de alta ocupación sin rociadores ni detectores.",
            "Reforma global del código NFPA 101 imponiendo compartimentación vertical, alarmas directas y simulacros periódicos."
        ],
        "pregunta": "¿Mantiene su instalación edificios antiguos exentos de protecciones modernas contra humo, compartimentación o detección temprana?",
        "fuente": "National Fire Protection Association (NFPA Investigation Report, Our Lady of the Angels School Fire, Chicago, 1958)"
    },
    {
        "id": "2027-336",
        "fecha": "02 DICIEMBRE",
        "fechaPublicacion": "2027-12-02",
        "expediente": "#336 (2027)",
        "carpeta": "1959-12-02-colapso-presa-malpasset-frejus-francia-geologia-apoyo",
        "titular": "LA ROCA QUE CEDIÓ: COLAPSO DE LA PRESA MALPASSET",
        "palabraResaltada": "ROCA",
        "subtitulo": "Rotura súbita de presa de arco delgado en Fréjus, Francia (1959), con 423 muertos por subpresión en falla geológica no detectada en el estribo.",
        "etiquetaImagen": "INGENIERÍA GEOTÉCNICA · SEGURIDAD DE PRESAS",
        "tipoRiesgo": "Mecánica de Rocas, Subpresión Hidrostática y Caracterización Geológica",
        "parrafos": [
            "La noche del 2 de diciembre de 1959, tras lluvias torrenciales que completaron el primer llenado total del embalse, la presa de arco delgado de Malpasset en el sur de Francia estalló instantáneamente liberando 50 millones de metros cúbicos de agua sobre el valle de Fréjus.",
            "Una ola de 40 metros de altura arrasó aldeas, autopistas y granjas causando 423 muertes. La investigación demostró que el diseño de hormigón no había fallado: cedió el macizo rocoso del estribo izquierdo debido a una falla arcillosa impermeable que acumuló subpresión hidrostática subterránea.",
            "El colapso de Malpasset fundó la mecánica de rocas moderna como disciplina obligatoria en ingeniería civil y minera, imponiendo ensayos geotécnicos profundos de permeabilidad, drenaje profundo de estribos y monitoreo piezométrico permanente en toda gran presa."
        ],
        "puntosClave": [
            "Desplazamiento del estribo izquierdo sobre una falla geológica arcillosa oculta no caracterizada antes de construir.",
            "Acumulación de presión intersticial subterránea que redujo drásticamente la resistencia al corte de la roca de apoyo.",
            "Omitir ensayos geotécnicos exhaustivos y piezometría en profundidad durante el primer llenado completo del embalse.",
            "Nacimiento de la mecánica de rocas moderna y protocolos obligatorios de instrumentación geotécnica de presas."
        ],
        "pregunta": "¿Se monitorean de forma continua las presiones ocultas del terreno, cimientos y apoyos críticos antes de llevar una estructura a carga máxima?",
        "fuente": "International Commission on Large Dams (ICOLD) & Ministère de l'Agriculture de France (Commission d'Enquête Malpasset, 1960)"
    },
    {
        "id": "2027-337",
        "fecha": "03 DICIEMBRE",
        "fechaPublicacion": "2027-12-03",
        "expediente": "#337 (2027)",
        "carpeta": "1979-12-03-estampida-concierto-the-who-cincinnati-aforo-puertas",
        "titular": "EMPUJE MORTAL EN ACCESOS: CINCINNATI 1979",
        "palabraResaltada": "ACCESOS",
        "subtitulo": "Aplastamiento de multitudes en el Riverfront Coliseum de Cincinnati (11 muertos) que transformó la ingeniería de gestión de masas y entradas.",
        "etiquetaImagen": "GESTIÓN DE MULTITUDES · CONTROL DE ACCESOS",
        "tipoRiesgo": "Dinámica de Masas, Cuellos de Botella y Control de Aforo",
        "parrafos": [
            "El 3 de diciembre de 1979, miles de asistentes se agolparon bajo el frío invernal frente a las puertas del Riverfront Coliseum de Cincinnati antes de un concierto de The Who con entradas sin asiento asignado, compitiendo por correr hacia las primeras filas.",
            "Con solo un puñado de puertas abiertas para más de 18.000 personas, el sonido de una prueba de audio hizo creer a la multitud que el espectáculo había comenzado. La presión acumulativa generó una avalancha humana irreversible en el cuello de botella que provocó 11 muertes por asfixia compresiva.",
            "La tragedia dio origen a estándares profesionales de ingeniería de multitudes: prohibición de ingresos masivos sin canalización, apertura escalonada y total de accesos, barreras rompe-olas de presión y comunicación acústica directa con el exterior."
        ],
        "puntosClave": [
            "Sistema de acceso sin asiento asignado que incentivó la aglomeración competitiva horas antes de la apertura.",
            "Apertura insuficiente de puertas creando un cuello de botella extremo frente a miles de personas presionando detrás.",
            "Ausencia de vallas canalizadoras, comunicación exterior y personal entrenado para detectar densidad crítica de público.",
            "Creación de estándares modernos de gestión de multitudes, barreras rompe-presión y control escalonado de flujos."
        ],
        "pregunta": "¿Cuenta su organización con diseño canalizado y control de densidad para evitar cuellos de botella en accesos masivos o evacuaciones?",
        "fuente": "City of Cincinnati Crowd Safety Task Force Final Report (Riverfront Coliseum Incident, December 1979)"
    },
    {
        "id": "2027-338",
        "fecha": "04 DICIEMBRE",
        "fechaPublicacion": "2027-12-04",
        "expediente": "#338 (2027)",
        "carpeta": "1957-12-04-colision-ferroviaria-lewisham-londres-niebla-aws",
        "titular": "CIEGOS EN LA NIEBLA: EL CHOQUE DE LEWISHAM",
        "palabraResaltada": "NIEBLA",
        "subtitulo": "Colisión ferroviaria bajo niebla densa y colapso de puente en Londres (1957, 90 muertos) que aceleró el sistema de alerta automática AWS.",
        "etiquetaImagen": "SEÑALIZACIÓN FERROVIARIA · SISTEMA AWS",
        "tipoRiesgo": "Visibilidad Nula, Error de Percepción Visual y Frenado Automático",
        "parrafos": [
            "La tarde del 4 de diciembre de 1957, una niebla densísima envolvió el sureste de Londres reduciendo la visibilidad ferroviaria a pocos metros. Un tren expreso de vapor superó inadvertidamente dos señales de advertencia en amarillo y rojo sin reducir velocidad, embistiendo a un tren eléctrico detenido cerca de Lewisham.",
            "El impacto descarriló los vagones contra los pilares metálicos de un viaducto ferroviario superior, provocando el colapso de 350 toneladas de acero sobre los coches llenos de pasajeros en hora pico y causando 90 muertes y 173 heridos graves.",
            "El informe británico aceleró el despliegue masivo del Sistema Automático de Alerta en Cabina (AWS), que emite avisos acústicos y visuales al cruzar señales restrictivas y aplica los frenos de emergencia automáticamente si el maquinista no confirma en segundos."
        ],
        "puntosClave": [
            "Operación a alta velocidad en niebla severa confiando exclusivamente en la observación visual directa de señales externas.",
            "Rebasamiento inadvertido de señales restrictivas que desembocó en una colisión trasera y el derribo de un puente superior.",
            "Ausencia de un sistema embarcado de alerta en cabina capaz de intervenir automáticamente ante un descuido humano.",
            "Implantación acelerada del sistema AWS (Automatic Warning System) con frenado automático ante falta de acuse."
        ],
        "pregunta": "¿Dependen sus maniobras críticas con baja visibilidad únicamente del ojo humano o cuentan con alertas activas y frenado automático?",
        "fuente": "UK Ministry of Transport and Civil Aviation (Report on the Collision near St. Johns Station, Lewisham, 1958)"
    },
    {
        "id": "2027-339",
        "fecha": "05 DICIEMBRE",
        "fechaPublicacion": "2027-12-05",
        "expediente": "#339 (2027)",
        "carpeta": "1952-12-05-gran-niebla-londres-inversion-termica-clean-air-act",
        "titular": "AIRE IRRESPIRABLE: LA GRAN NIEBLA DE LONDRES",
        "palabraResaltada": "AIRE",
        "subtitulo": "Cinco días de inversión térmica y humo sulfuroso en Londres (1952) con más de 4.000 muertes directas que originaron la Ley de Aire Limpio.",
        "etiquetaImagen": "HIGIENE AMBIENTAL · CONTROL DE EMISIONES",
        "tipoRiesgo": "Contaminación Atmosférica Severa, Inversión Térmica y Salud Respiratoria",
        "parrafos": [
            "El 5 de diciembre de 1952, un anticiclón frío y sin viento atrapó sobre Londres una inversión térmica que impidió la dispersión del humo de millones de chimeneas domésticas de carbón de baja calidad y centrales térmicas, cubriendo la ciudad con una niebla ácida amarilla durante cinco días.",
            "La visibilidad cayó a menos de un metro y las partículas finas junto al dióxido de azufre formaron ácido sulfúrico en el aire respirado por millones de habitantes. Más de 4.000 personas fallecieron en la primera semana y hasta 12.000 en los meses siguientes por afecciones respiratorias y cardíacas.",
            "El desastre transformó la salud pública ambiental del siglo XX al promulgar la histórica Clean Air Act de 1956, que creó zonas libres de humo, obligó a combustibles limpios, reguló emisiones industriales y cimentó el monitoreo continuo de calidad del aire."
        ],
        "puntosClave": [
            "Inversión térmica prolongada que atrapó a nivel del suelo millones de toneladas de hollín y dióxido de azufre.",
            "Combustión masiva sin control de carbón con alto contenido de azufre en hogares, locomotoras e industrias urbanas.",
            "Subestimación inicial de la toxicidad aguda del smog industrial sobre poblaciones vulnerables y trabajadores.",
            "Promulgación de la Clean Air Act de 1956, monitoreo continuo de calidad del aire y límites obligatorios de emisión."
        ],
        "pregunta": "¿Monitorea su organización la calidad del aire interior y las emisiones atmosféricas especialmente durante condiciones meteorológicas adversas?",
        "fuente": "UK Ministry of Health (Mortality and Morbidity during the London Fog of December 1952) & Clean Air Act 1956 Archive"
    },
    {
        "id": "2027-340",
        "fecha": "06 DICIEMBRE",
        "fechaPublicacion": "2027-12-06",
        "expediente": "#340 (2027)",
        "carpeta": "1907-12-06-desastre-minero-monongah-west-virginia-bureau-of-mines",
        "titular": "EL DICIEMBRE NEGRO: DESASTRE MINERO DE MONONGAH",
        "palabraResaltada": "MONONGAH",
        "subtitulo": "Explosión devastadora de metano y polvo de carbón en Virginia Occidental (1907, 362 muertos) que dio origen al U.S. Bureau of Mines.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · CONTROL DE POLVO Y GAS",
        "tipoRiesgo": "Explosiones de Metano y Polvo de Carbón, Ventilación y Legislación Minera",
        "parrafos": [
            "El 6 de diciembre de 1907, una explosión colosal sacudió las minas interconectadas números 6 y 8 de Monongah en Virginia Occidental, destruyendo ventiladores en superficie, derrumbando galerías subterráneas y dejando un saldo oficial de 362 mineros fallecidos en el peor desastre minero de Estados Unidos.",
            "La ignición de grisú o una chispa eléctrica encendió una nube propagadora de polvo fino de carbón que barrió kilómetros de galerías conectadas entre sí, seguida de un frente mortal de monóxido de carbono que impidió el escape de casi toda la dotación subterránea.",
            "La conmoción nacional causada por Monongah y otras explosiones del mismo mes impulsó al Congreso estadounidense a crear en 1910 el U.S. Bureau of Mines, dedicado a la investigación científica de explosivos permisibles, inertización con polvo de roca, ventilación y rescate minero."
        ],
        "puntosClave": [
            "Interconexión subterránea de dos grandes minas que permitió a la onda explosiva devastar ambas operaciones simultáneamente.",
            "Propagación catastrófica alimentada por polvo fino de carbón seco acumulado en galerías sin inertización.",
            "Falta de control riguroso de registro de ingreso de trabajadores, impidiendo saber con exactitud cuántos entraron.",
            "Creación del U.S. Bureau of Mines en 1910 para estandarizar investigación, ventilación y equipos de rescate."
        ],
        "pregunta": "¿Cuenta su instalación con control exacto en tiempo real de cada persona que ingresa a zonas confinadas o de atmósfera explosiva?",
        "fuente": "U.S. Bureau of Mines & West Virginia Department of Mines (Monongah Mines No. 6 and No. 8 Disaster Report, 1907)"
    },
    {
        "id": "2027-341",
        "fecha": "07 DICIEMBRE",
        "fechaPublicacion": "2027-12-07",
        "expediente": "#341 (2027)",
        "carpeta": "1988-12-07-terremoto-spitak-armenia-hormigon-prefabricado-calidad",
        "titular": "CASTILLOS DE NAIPES: EL TERREMOTO DE SPITAK",
        "palabraResaltada": "CALIDAD",
        "subtitulo": "Sismo M6.8 en Armenia (1988, ~25.000 muertos) que expuso colapsos masivos por hormigón adulterado y malas uniones en edificios prefabricados.",
        "etiquetaImagen": "CALIDAD ESTRUCTURAL · DISEÑO SÍSMICO",
        "tipoRiesgo": "Construcción Prefabricada Deficiente, Corrupción en Materiales y Sismorresistencia",
        "parrafos": [
            "El 7 de diciembre de 1988, un terremoto de magnitud 6,8 golpeó el norte de Armenia destruyendo la ciudad de Spitak y gran parte de Leninakan en menos de un minuto, provocando cerca de 25.000 muertes y dejando a medio millón de personas sin hogar en pleno invierno.",
            "Las auditorías técnicas internacionales revelaron un contraste demoledor: edificios antiguos de mampostería resistieron mejor que modernos bloques residenciales prefabricados de nueve pisos que se desplomaron como castillos de naipes por mezclas pobres de cemento, soldaduras defectuosas y subestimación de la amenaza sísmica.",
            "Spitak demostró ante la ingeniería global que un código sísmico solo protege vidas cuando existe control independiente de calidad de materiales en obra, supervisión estricta de uniones dúctiles y cero tolerancia a atajos constructivos."
        ],
        "puntosClave": [
            "Colapso frágil masivo de edificios de paneles prefabricados por uniones mal soldadas y falta de ductilidad estructural.",
            "Adulteración de hormigón con exceso de arena y baja proporción de cemento que destruyó la resistencia de diseño.",
            "Mapas de zonificación sísmica desactualizados que subestimaron la aceleración real del suelo en la región.",
            "Refuerzo global del control independiente de calidad de materiales, ensayos de probetas e inspección técnica de obra."
        ],
        "pregunta": "¿Audita su organización de forma independiente la calidad real de materiales y soldaduras críticas ejecutadas por contratistas en obra?",
        "fuente": "Earthquake Engineering Research Institute (EERI Special Supplement: Armenia Earthquake Reconnaissance Report, 1989)"
    },
    {
        "id": "2027-342",
        "fecha": "08 DICIEMBRE",
        "fechaPublicacion": "2027-12-08",
        "expediente": "#342 (2027)",
        "carpeta": "1963-12-08-vuelo-pan-am-214-rayo-tanque-combustible-elkton",
        "titular": "CHISPA EN EL TANQUE: EL VUELO PAN AM 214",
        "palabraResaltada": "TANQUE",
        "subtitulo": "Explosión en vuelo de Boeing 707 por impacto de rayo en tanque de reserva (1963, 81 muertos) que originó descargadores estáticos y supresión de ignición.",
        "etiquetaImagen": "PROTECCIÓN CONTRA RAYOS · ATMÓSFERAS EXPLOSIVAS",
        "tipoRiesgo": "Descargas Atmosféricas, Vapores Inflamables en Tanques y Puesta a Tierra",
        "parrafos": [
            "El 8 de diciembre de 1963, el Boeing 707 del vuelo 214 de Pan Am se encontraba en circuito de espera bajo una intensa tormenta eléctrica cerca de Elkton, Maryland, cuando un rayo impactó el ala izquierda provocando la explosión catastrófica del tanque de combustible de reserva.",
            "El estallido arrancó la punta del ala e incendió la aeronave, causando la muerte de las 81 personas a bordo. La investigación del Civil Aeronautics Board descubrió que los vapores inflamables en el espacio vacío del tanque habían sido encendidos a través de las rejillas de ventilación por la descarga eléctrica.",
            "El accidente revolucionó la protección contra rayos en aeronáutica e industria de hidrocarburos: impuso descargadores de estática en alas, arrestallamas en venteos, recubrimientos más gruesos en zonas de impacto y restricciones al uso de mezclas de combustible de alta volatilidad."
        ],
        "puntosClave": [
            "Impacto directo de rayo sobre un ala penetrando o transfiriendo ignición hacia vapores explosivos del tanque de reserva.",
            "Uso de combustible de alta volatilidad que mantenía el espacio de vapor dentro del rango inflamable a temperatura ambiente.",
            "Ausencia de arrestallamas adecuados en los sistemas de ventilación de tanques y continuidad eléctrica reforzada.",
            "Implementación obligatoria de descargadores estáticos, arrestallamas y criterios estrictos contra ignición por rayos."
        ],
        "pregunta": "¿Cuentan los tanques y venteos inflamables de su planta con arrestallamas certificados, equipotencialidad y protección integral contra rayos?",
        "fuente": "U.S. Civil Aeronautics Board (CAB Aircraft Accident Report, Pan American World Airways Flight 214, Boeing 707, Elkton MD, 1965)"
    },
    {
        "id": "2027-343",
        "fecha": "09 DICIEMBRE",
        "fechaPublicacion": "2027-12-09",
        "expediente": "#343 (2027)",
        "carpeta": "2019-12-09-erupcion-volcan-whakaari-white-island-nueva-zelanda",
        "titular": "EXCURSIÓN EN ALERTA VOLCÁNICA: WHAKAARI 2019",
        "palabraResaltada": "ALERTA",
        "subtitulo": "Erupción hidrotermal súbita en White Island, Nueva Zelanda (22 muertos), con 47 visitantes en el cráter pese a nivel elevado de alerta volcánica.",
        "etiquetaImagen": "GESTIÓN DE RIESGO NATURAL · DEBER DE CUIDADO",
        "tipoRiesgo": "Peligros Geológicos Activos, Evaluación de Riesgo y Toma de Decisiones",
        "parrafos": [
            "El 9 de diciembre de 2019, el volcán marino Whakaari (White Island) en Nueva Zelanda entró súbitamente en erupción freática lanzando vapor sobrecalentado, gases ácidos y ceniza incandescente mientras 47 turistas y guías caminaban dentro del cráter activo.",
            "La nube piroclástica causó quemaduras extremas y dejó 22 fallecidos y 25 sobrevivientes con secuelas graves. Semanas antes, la agencia geocientífica había elevado la alerta volcánica al nivel 2 por aumento de actividad sísmica y emisión de gases, pero las excursiones comerciales continuaron sin restricciones.",
            "El proceso judicial de WorkSafe New Zealand marcó un precedente mundial sobre el deber de diligencia: ningún operador comercial ni gestor de sitios peligrosos puede trasladar un riesgo catastrófico impredecible al visitante mediante simples avisos verbales o descargos de responsabilidad."
        ],
        "puntosClave": [
            "Continuidad de visitas dentro de un cráter volcánico activo pese a la elevación previa de la alerta geocientífica al nivel 2.",
            "Imposibilidad física de evacuar o proteger a personas expuestas en una isla remota ante una erupción súbita sin preaviso.",
            "Dependencia de descargos informativos en lugar de aplicar el principio de eliminación de la exposición ante peligro extremo.",
            "Precedente legal de WorkSafe sobre debida diligencia obligatoria de propietarios y operadores frente a amenazas naturales."
        ],
        "pregunta": "¿Detiene su organización automáticamente el acceso a zonas de peligro natural elevado o confía en advertencias informales al personal?",
        "fuente": "WorkSafe New Zealand Investigation & District Court Judgment (Whakaari / White Island Eruption, December 2019)"
    },
    {
        "id": "2027-344",
        "fecha": "10 DICIEMBRE",
        "fechaPublicacion": "2027-12-10",
        "expediente": "#344 (2027)",
        "carpeta": "2005-12-10-vuelo-sosoliso-1145-cizalladura-bomberos-port-harcourt",
        "titular": "TORMENTA SIN BOMBEROS: EL VUELO SOSOLISO 1145",
        "palabraResaltada": "TORMENTA",
        "subtitulo": "DC-9 impacta contra el terreno por cizalladura de viento en Port Harcourt (2005, 108 muertos) agravado por falta de respuesta contra incendios.",
        "etiquetaImagen": "RESPUESTA A EMERGENCIAS · CIZALLADURA DE VIENTO",
        "tipoRiesgo": "Cizalladura Meteorológica, Aproximación Inestable y Rescate en Pista",
        "parrafos": [
            "El 10 de diciembre de 2005, el McDonnell Douglas DC-9 del vuelo 1145 de Sosoliso Airlines con 110 personas —incluidos 60 estudiantes que regresaban a casa por Navidad— intentó aterrizar en medio de una tormenta eléctrica con cizalladura severa en Port Harcourt, Nigeria.",
            "Al descender por debajo de la altitud de decisión sin referencia visual clara de la pista, la tripulación inició tarde una maniobra de motor y al aire siendo abatida por una microrráfaga descendente. El impacto fracturó el fuselaje e inició un incendio devastador mientras los camiones de bomberos carecían de agua y espuma operativa.",
            "Solo sobrevivieron dos personas. El desastre forzó reformas drásticas en la aviación africana: radares meteorológicos operativos, cumplimiento estricto de mínimos de aproximación estabilizada y auditorías rigurosas de disponibilidad permanente de brigadas de rescate."
        ],
        "puntosClave": [
            "Descenso por debajo de la altitud mínima de decisión sin contacto visual efectivo de pista en medio de una tormenta severa.",
            "Inicio tardío de la maniobra de frustrada al encontrarse atrapados en una corriente descendente de cizalladura de viento.",
            "Deficiencia crítica en los equipos de extinción de incendios del aeropuerto que impidió sofocar las llamas a tiempo.",
            "Imposición de estándares obligatorios de aproximación estabilizada y disponibilidad verificada de respuesta a emergencias."
        ],
        "pregunta": "¿Se audita periódicamente la operatividad real (agua, espuma, presión y personal) de las brigadas y equipos de emergencia de su sitio?",
        "fuente": "Accident Investigation Bureau Nigeria (AIB Final Report, Sosoliso Airlines Flight 1145, DC-9-32 5N-BFD, Port Harcourt, 2006)"
    },
    {
        "id": "2027-345",
        "fecha": "11 DICIEMBRE",
        "fechaPublicacion": "2027-12-11",
        "expediente": "#345 (2027)",
        "carpeta": "1998-12-11-vuelo-thai-airways-261-perdida-tormenta-surat-thani",
        "titular": "TERCER INTENTO FATAL: EL VUELO THAI AIRWAYS 261",
        "palabraResaltada": "FATIGA",
        "subtitulo": "Airbus A310 entra en pérdida en su tercer intento de aterrizaje bajo tormenta monzónica en Surat Thani (1998, 101 muertos).",
        "etiquetaImagen": "FACTORES HUMANOS · PRESIÓN Y FATIGA",
        "tipoRiesgo": "Desorientación Espacial, Persistencia en el Plan y Aproximación Frustrada",
        "parrafos": [
            "La noche del 11 de diciembre de 1998, el Airbus A310 del vuelo 261 de Thai Airways con 146 ocupantes enfrentó lluvias torrenciales monzónicas y oscuridad cerrada al aproximarse al aeropuerto de Surat Thani, Tailandia, donde ya había frustrado dos intentos previos de aterrizaje.",
            "Presionada por completar la llegada en el tercer intento y afectada por fatiga y estrés acumulado, la tripulación perdió conciencia de la actitud del avión durante una nueva maniobra de ascenso frustrado: el morro se elevó en exceso, la velocidad cayó bruscamente y la aeronave entró en pérdida precipitándose en una plantación de caucho.",
            "Fallecieron 101 personas. El accidente consolidó en la seguridad operacional la regla de limitar intentos repetidos bajo meteorología degradada, privilegiar el desvío oportuno a un alterno seguro y entrenar la recuperación ante desorientación espacial nocturna."
        ],
        "puntosClave": [
            "Persistencia en realizar un tercer intento de aterrizaje bajo lluvia monzónica intensa en lugar de desviar a un aeropuerto alterno.",
            "Pérdida de conciencia situacional y elevación excesiva del morro durante una frustrada nocturna con estrés elevado.",
            "Desorientación espacial agravada por visibilidad nula y fatiga acumulada en cabina durante maniobras críticas repetidas.",
            "Reglas operativas que limitan reintentos consecutivos bajo condiciones marginales y refuerzan la decisión de desvío seguro."
        ],
        "pregunta": "¿Establecen sus procedimientos un límite claro de reintentos fallidos tras el cual es obligatorio detener o desviar la operación?",
        "fuente": "Aircraft Accident Investigation Committee of Thailand (AAIC Report, Thai Airways International Flight 261, A310-204, 1999)"
    },
    {
        "id": "2027-346",
        "fecha": "12 DICIEMBRE",
        "fechaPublicacion": "2027-12-12",
        "expediente": "#346 (2027)",
        "carpeta": "1917-12-12-descarrilamiento-saint-michel-de-maurienne-frenos-alpes",
        "titular": "SIN FRENOS EN LOS ALPES: SAINT-MICHEL-DE-MAURIENNE",
        "palabraResaltada": "FRENOS",
        "subtitulo": "Descarrilamiento de tren militar sobrecargado por falla de frenado en pendiente alpina (1917, ~700 muertos), el peor siniestro ferroviario de Francia.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · CAPACIDAD DE FRENADO",
        "tipoRiesgo": "Sobrecarga Operativa, Pendientes Pronunciadas y Presión Jerárquica",
        "parrafos": [
            "La noche del 12 de diciembre de 1917, un tren militar que transportaba a casi mil soldados franceses de permiso desde el frente italiano inició el descenso por la empinada línea alpina de Modane hacia Saint-Michel-de-Maurienne con 19 coches de madera remolcados por una sola locomotora.",
            "Apenas tres de los diecinueve vagones disponían de freno neumático continuo; el resto dependía de guardafrenos manuales. Pese a las objeciones técnicas del maquinista, un oficial ordenó partir. En la pendiente del 3,3%, el tren superó los 130 kilómetros por hora, descarriló en una curva e incendió los vagones causando cerca de 700 muertes.",
            "El desastre permanece como una de las lecciones más crudas sobre la autoridad técnica frente a la presión jerárquica: nunca debe autorizarse la partida de un convoy o vehículo pesado sin la capacidad de frenado continuo certificada para el peso total y la pendiente."
        ],
        "puntosClave": [
            "Composición sobrecargada de 19 vagones con freno neumático operativo únicamente en los tres primeros coches.",
            "Imposición jerárquica que anuló la advertencia técnica del maquinista sobre la imposibilidad de controlar el descenso.",
            "Aceleración descontrolada en una pendiente alpina pronunciada seguida de descarrilamiento e incendio en vagones de madera.",
            "Obligatoriedad de freno continuo en el 100% de la composición y respaldo a la negativa técnica ante sobrepeso o falta de frenos."
        ],
        "pregunta": "¿Tiene el operador de su equipo autoridad real e incuestionable para negarse a partir si la capacidad de frenado no cubre la carga?",
        "fuente": "Archives Nationales de France & SNCF Historical Safety Archive (Catastrophe Ferroviaire de Saint-Michel-de-Maurienne, 1917)"
    },
    {
        "id": "2027-347",
        "fecha": "13 DICIEMBRE",
        "fechaPublicacion": "2027-12-13",
        "expediente": "#347 (2027)",
        "carpeta": "2018-12-13-colision-ferroviaria-marsandiz-ankara-alta-velocidad",
        "titular": "ALTA VELOCIDAD SIN SEÑALIZACIÓN: MARŞANDİZ 2018",
        "palabraResaltada": "SEÑALIZACIÓN",
        "subtitulo": "Choque frontal entre tren de alta velocidad y locomotora de inspección en Ankara (9 muertos) en un tramo inaugurado sin señalización ETCS.",
        "etiquetaImagen": "GESTIÓN DEL CAMBIO · PUESTA EN MARCHA SEGURA",
        "tipoRiesgo": "Arranque Prematuro sin Barreras Automáticas, Despacho Manual y Alta Velocidad",
        "parrafos": [
            "El 13 de diciembre de 2018, a pocos minutos de salir de la estación de Ankara, un tren de alta velocidad que circulaba a unos 90 kilómetros por hora chocó frontalmente contra una locomotora guía de inspección en la estación de Marşandiz, derribando un paso peatonal y provocando 9 muertes y 84 heridos.",
            "La línea había sido puesta en servicio comercial apenas unos meses antes sin que el sistema automático de señalización y control de trenes ETCS estuviera operativo, dependiendo de cambios de agujas y comunicaciones verbales por radio entre operadores humanos.",
            "Un error al posicionar un desvío envió ambos vehículos a la misma vía sin barrera tecnológica alguna que lo impidiera. El siniestro subrayó un principio inviolable de Gestión del Cambio: jamás se debe inaugurar una operación de alta energía antes de comisionar todas sus salvaguardas automáticas."
        ],
        "puntosClave": [
            "Habilitación comercial de un corredor ferroviario de alta velocidad antes de terminar e instalar la señalización automática ETCS.",
            "Dependencia exclusiva de despacho verbal por radio y accionamiento manual de cambios de vía sin enclavamiento automático.",
            "Fallo único humano en la configuración de agujas que permitió la ocupación simultánea de la misma vía en sentidos opuestos.",
            "Regla estricta de revisión de seguridad previa al arranque (PSSR): prohibido operar sin barreras críticas comisionadas."
        ],
        "pregunta": "¿Se permite en su organización poner en marcha un proyecto nuevo usando controles manuales temporales mientras faltan sus sistemas automáticos de seguridad?",
        "fuente": "Ministry of Transport and Infrastructure of Turkey & European Union Agency for Railways Safety Analysis (Marşandiz 2018)"
    },
    {
        "id": "2027-348",
        "fecha": "14 DICIEMBRE",
        "fechaPublicacion": "2027-12-14",
        "expediente": "#348 (2027)",
        "carpeta": "1963-12-14-colapso-presa-baldwin-hills-los-angeles-subsidencia",
        "titular": "DETECCIÓN QUE SALVÓ A 16.500: BALDWIN HILLS",
        "palabraResaltada": "EVACUACIÓN",
        "subtitulo": "Rotura de presa urbana en Los Ángeles (1963) por subsidencia petrolera donde una alerta temprana a tiempo permitió evacuar a 16.500 vecinos.",
        "etiquetaImagen": "MONITOREO GEOTÉCNICO · ALERTA TEMPRANA",
        "tipoRiesgo": "Subsidencia del Terreno, Erosión Interna de Presas y Evacuación Preventiva",
        "parrafos": [
            "El 14 de diciembre de 1963, un vigilante de turno en el embalse urbano de Baldwin Hills, en Los Ángeles, escuchó un sonido inusual de agua fluyendo en las galerías de drenaje y descubrió filtraciones lodosas que delataban erosión interna acelerada en el dique de tierra.",
            "En apenas horas, la grieta creció hasta abrir una brecha catastrófica que vació casi mil millones de litros sobre un barrio densamente poblado. Sin embargo, gracias a la alerta inmediata y al despliegue policial coordinado, 16.500 personas fueron evacuadas antes del colapso, limitando las víctimas a cinco fallecidos.",
            "La investigación vinculó el rompimiento con la subsidencia del suelo causada por la extracción petrolera vecina sobre una falla activa. Baldwin Hills es estudiado hoy como un modelo de vigilancia en terreno y evacuación temprana sin vacilación."
        ],
        "puntosClave": [
            "Subsidencia del terreno provocada por extracción de petróleo e inyección cercana que reactivó movimientos sobre una falla bajo el dique.",
            "Erosión interna progresiva detectada de forma temprana por el sonido anómalo y turbidez del agua en los drenajes de inspección.",
            "Activación inmediata del plan de emergencia y evacuación masiva de 16.500 habitantes antes de la rotura total de la presa.",
            "Validación del monitoreo rutinario en campo y la autoridad para dar alerta temprana sin esperar confirmaciones burocráticas."
        ],
        "pregunta": "¿Están capacitados sus operadores de ronda para detectar señales tempranas de fuga o deformación y activar la evacuación sin demora?",
        "fuente": "California Department of Water Resources (Investigation of Failure, Baldwin Hills Reservoir, Los Angeles, April 1964)"
    },
    {
        "id": "2027-349",
        "fecha": "15 DICIEMBRE",
        "fechaPublicacion": "2027-12-15",
        "expediente": "#349 (2027)",
        "carpeta": "1967-12-15-colapso-puente-silver-bridge-ohio-barra-ojo-corrosion",
        "titular": "UN SOLO ESLABÓN SIN REDUNDANCIA: SILVER BRIDGE",
        "palabraResaltada": "REDUNDANCIA",
        "subtitulo": "Colapso súbito del puente colgante sobre el río Ohio (1967, 46 muertos) por fisura de 3 mm en barra de ojo única; nació el programa nacional NBIS.",
        "etiquetaImagen": "INTEGRIDAD ESTRUCTURAL · ELEMENTOS CRÍTICOS",
        "tipoRiesgo": "Fractura Frágil por Corrosión bajo Tensión, Falta de Redundancia e Inspección",
        "parrafos": [
            "En la hora punta navideña del 15 de diciembre de 1967, el puente colgante Silver Bridge entre Virginia Occidental y Ohio se desplomó repentinamente en menos de un minuto con 37 vehículos sobre la calzada, precipitando autos y camiones a las aguas heladas y causando 46 muertes.",
            "La NTSB descubrió que una grieta microscópica de apenas 2,5 milímetros por corrosión bajo tensión en la barra de ojo número 330 se fracturó de golpe. Como el puente carecía de redundancia estructural —dos barras por cadena en lugar de múltiples cables—, el fallo de una sola pieza colapsó toda la estructura.",
            "El colapso de Silver Bridge dio nacimiento a las Normas Nacionales de Inspección de Puentes (NBIS) en Estados Unidos, imponiendo inspecciones bienales obligatorias, ensayos no destructivos y diseño tolerante a fallos con redundancia en elementos críticos."
        ],
        "puntosClave": [
            "Diseño no redundante basado en pares de barras de ojo de acero de alta resistencia donde el fallo de un elemento era catastrófico.",
            "Grieta oculta de 2,5 milímetros por corrosión bajo tensión en una zona inaccesible a la inspección visual convencional.",
            "Incremento progresivo del peso del tráfico moderno muy superior al proyectado originalmente en 1928.",
            "Creación del programa federal NBIS de inspección periódica y prohibición de diseños críticos sin redundancia estructural."
        ],
        "pregunta": "¿Tiene su planta identificados los elementos críticos sin redundancia cuya falla única provocaría un colapso catastrófico inmediato?",
        "fuente": "National Transportation Safety Board (NTSB Report HAR-71-01, Collapse of U.S. 35 Highway Bridge, Point Pleasant WV, 1970)"
    },
    {
        "id": "2027-350",
        "fecha": "16 DICIEMBRE",
        "fechaPublicacion": "2027-12-16",
        "expediente": "#350 (2027)",
        "carpeta": "1907-12-16-explosion-mina-carbon-yolande-alabama-ventilacion",
        "titular": "VENTILACIÓN DEFICIENTE EN CADENA: MINA YOLANDE",
        "palabraResaltada": "VENTILACIÓN",
        "subtitulo": "Segunda gran explosión minera del Diciembre Negro de 1907 en Alabama (57 muertos) por acumulación de grisú y uso de pólvora negra en galería seca.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · CONTROL DE GRISÚ",
        "tipoRiesgo": "Atmósferas Explosivas, Ventilación Inadecuada y Voladura Segura",
        "parrafos": [
            "Apenas diez días después de Monongah, el 16 de diciembre de 1907, una violenta explosión de metano y polvo de carbón sacudió la mina número 1 de Yolande en Alabama, matando a 57 mineros que trabajaban en las galerías profundas durante el turno matutino.",
            "La investigación reveló una combinación letal de ventilación deficiente en frentes ciegos, acumulación de gas grisú y el uso de pólvora negra tradicional que generaba llamas largas capaces de detonar el gas y levantar una onda secundaria de polvo combustible.",
            "Junto con Monongah y Darr en el mismo mes de diciembre de 1907, Yolande demostró que las explosiones no eran fatalidades aisladas sino fallas sistémicas que exigían explosivos permisibles de llama corta, ventilación forzada continua e inspección previa de gases antes de cada disparo."
        ],
        "puntosClave": [
            "Ventilación insuficiente en frentes de avance profundos permitiendo la acumulación de bolsas explosivas de metano.",
            "Uso de pólvora negra de llama prolongada en presencia de polvo seco de carbón altamente combustible.",
            "Ausencia de humectación o inertización con polvo de roca para frenar la propagación de la onda explosiva.",
            "Sustitución obligatoria de pólvora común por explosivos permisibles y verificación previa de atmósfera antes de volar."
        ],
        "pregunta": "¿Se verifica con medidor calibrado la ausencia de gases inflamables y polvos combustibles antes de autorizar cualquier fuente de ignición?",
        "fuente": "Alabama State Mine Inspector Report & U.S. Geological Survey Bulletin 333 (Yolande Mine No. 1 Explosion, December 1907)"
    },
    {
        "id": "2027-351",
        "fecha": "17 DICIEMBRE",
        "fechaPublicacion": "2027-12-17",
        "expediente": "#351 (2027)",
        "carpeta": "1983-12-17-incendio-discoteca-alcala-20-madrid-puertas-cortocircuito",
        "titular": "TRAMPA EN EL SÓTANO: DISCOTECA ALCALÁ 20",
        "palabraResaltada": "SALIDAS",
        "subtitulo": "Incendio por cortocircuito en sótano de Madrid (1983, 81 muertos) con materiales inflamables y salidas bloqueadas que reformó el reglamento español.",
        "etiquetaImagen": "SEGURIDAD EN EDIFICIOS · EVACUACIÓN EN SÓTANOS",
        "tipoRiesgo": "Instalaciones Eléctricas Defectuosas, Humo Tóxico y Salidas Obstruidas",
        "parrafos": [
            "La madrugada del 17 de diciembre de 1983, un cortocircuito eléctrico detrás del escenario desató un incendio fulminante en la discoteca Alcalá 20 de Madrid, ubicada en un sótano profundo al que solo se accedía por escaleras estrechas.",
            "Las cortinas y revestimientos altamente inflamables ardieron en segundos generando un humo negro letal y cortando el suministro eléctrico sin iluminación de emergencia adecuada. Varias salidas de socorro estaban cerradas o bloqueadas, atrapando a decenas de jóvenes y causando 81 muertes.",
            "La tragedia transformó profundamente la normativa española de espectáculos públicos y edificación: impuso alumbrado autónomo de emergencia, materiales ignífugos certificados, puertas con barras antipánico libres de candados y control riguroso de aforos en locales subterráneos."
        ],
        "puntosClave": [
            "Instalación eléctrica defectuosa en contacto con telones y revestimientos sintéticos altamente inflamables y tóxicos.",
            "Local de alta ocupación ubicado en sótano con rutas de escape estrechas, confusas y salidas de emergencia bloqueadas.",
            "Fallo del alumbrado de emergencia dejando a cientos de personas a oscuras en medio de humo denso irrespirable.",
            "Reforma española de protección contra incendios exigiendo materiales ignífugos, luces autónomas y salidas siempre practicables."
        ],
        "pregunta": "¿Se inspeccionan diariamente todas las puertas de emergencia y luces autónomas de su instalación para asegurar apertura libre e inmediata?",
        "fuente": "Cuerpo de Bomberos del Ayuntamiento de Madrid & Sentencia Tribunal Supremo de España (Caso Alcalá 20, 1983)"
    },
    {
        "id": "2027-352",
        "fecha": "18 DICIEMBRE",
        "fechaPublicacion": "2027-12-18",
        "expediente": "#352 (2027)",
        "carpeta": "2017-12-18-descarrilamiento-amtrak-501-dupont-velocidad-ptc",
        "titular": "CURVA SIN PTC ACTIVO: EL DESCARRILAMIENTO AMTRAK 501",
        "palabraResaltada": "PTC",
        "subtitulo": "Viaje inaugural de tren de pasajeros descarrila a 125 km/h en curva de 48 km/h en Washington (2017, 3 muertos) por falta de Control Positivo de Trenes.",
        "etiquetaImagen": "AUTOMATIZACIÓN DE SEGURIDAD · CONTROL POSITIVO PTC",
        "tipoRiesgo": "Exceso de Velocidad en Curva, Entrenamiento Insuficiente y Barreras Inactivas",
        "parrafos": [
            "El 18 de diciembre de 2017, en el viaje inaugural de una nueva ruta ferroviaria rápida cerca de DuPont, estado de Washington, el tren Amtrak Cascades 501 ingresó a una curva cerrada limitada a 48 kilómetros por hora circulando a 125 kilómetros por hora, descarrilando sobre la autopista interestatal I-5.",
            "Tres pasajeros fallecieron y más de 60 personas resultaron heridas. La NTSB determinó que el maquinista perdió conciencia situacional en un tramo nuevo donde había recibido entrenamiento práctico insuficiente, mientras el sistema de Control Positivo de Trenes (PTC) instalado en la vía aún no había sido activado.",
            "El accidente confirmó que inaugurar una ruta o equipo sin sus defensas automáticas activas y sin familiarización suficiente del operador expone el sistema a un único error humano catastrófico, impulsando la activación obligatoria del PTC en toda la red ferroviaria estadounidense."
        ],
        "puntosClave": [
            "Inauguración de servicio comercial de pasajeros sin haber activado el sistema de Control Positivo de Trenes (PTC) ya instalado.",
            "Entrenamiento práctico insuficiente del maquinista en un corredor nuevo con transición abrupta de 127 km/h a 48 km/h.",
            "Ausencia de señalización anticipada suficientemente visible para advertir el cambio brusco de velocidad antes de la curva.",
            "Aceleración del mandato federal de PTC activo obligatorio capaz de frenar automáticamente el tren ante exceso de velocidad."
        ],
        "pregunta": "¿Se garantiza que toda nueva ruta, máquina o proceso arranque únicamente con su entrenamiento completo y sus protecciones automáticas activas?",
        "fuente": "National Transportation Safety Board (NTSB Report RAR-19-01, Amtrak Passenger Train 501 Derailment, DuPont WA, 2019)"
    },
    {
        "id": "2027-353",
        "fecha": "19 DICIEMBRE",
        "fechaPublicacion": "2027-12-19",
        "expediente": "#353 (2027)",
        "carpeta": "1907-12-19-desastre-mina-darr-pensilvania-lampara-abierta-metano",
        "titular": "LLAMA ABIERTA EN ZONA PROHIBIDA: LA MINA DARR",
        "palabraResaltada": "LLAMA",
        "subtitulo": "Explosión de metano y polvo de carbón en Pensilvania (1907, 239 muertos) por ingreso con lámparas de llama abierta en sección gaseosa clausurada.",
        "etiquetaImagen": "CONTROL DE IGNICIÓN · SEGREGACIÓN DE ÁREAS",
        "tipoRiesgo": "Lámparas de Llama Abierta, Ingreso a Zonas Clausuradas y Control de Gas",
        "parrafos": [
            "El 19 de diciembre de 1907, apenas trece días después de Monongah, una explosión colosal sacudió la mina de carbón Darr en Jacobs Creek, Pensilvania, matando a 239 trabajadores —en su mayoría inmigrantes centroeuropeos— en el peor desastre minero en la historia del estado.",
            "La investigación concluyó que el estallido se originó cuando trabajadores ingresaron portando lámparas de aceite de llama abierta en un sector abandonado y acordonado donde se había acumulado metano, pese a que el día anterior el inspector de gases había marcado advertencias de peligro.",
            "La tragedia cerró el trágico 'Diciembre Negro' de 1907 e impulsó el uso obligatorio de lámparas de seguridad cerradas y posteriormente eléctricas intrínsecamente seguras, además del sellado físico hermético de zonas mineras abandonadas con gas."
        ],
        "puntosClave": [
            "Uso cotidiano de lámparas de aceite de llama abierta dentro de una mina con bolsillos activos de gas metano.",
            "Falta de barreras físicas sólidas y sellado efectivo en galerías abandonadas marcadas únicamente con señales rudimentarias.",
            "Barreras idiomáticas que dificultaban que trabajadores inmigrantes comprendieran advertencias escritas solo en inglés.",
            "Adopción obligatoria de iluminación intrínsecamente segura, sellado físico de áreas clausuradas y señalización comprensible."
        ],
        "pregunta": "¿Se sellan físicamente las áreas peligrosas clausuradas y se asegura que todo el personal comprenda las señales sin barreras de idioma?",
        "fuente": "Pennsylvania Department of Mines (Report of the Department of Mines 1907: Darr Mine Explosion, Jacobs Creek)"
    },
    {
        "id": "2027-354",
        "fecha": "20 DICIEMBRE",
        "fechaPublicacion": "2027-12-20",
        "expediente": "#354 (2027)",
        "carpeta": "1987-12-20-naufragio-ferri-mv-dona-paz-filipinas-sobrecarga",
        "titular": "NAUFRAGIO EN LLAMAS: EL FERRI MV DOÑA PAZ",
        "palabraResaltada": "SOBRECARGA",
        "subtitulo": "Colisión e incendio del ferri MV Doña Paz con el petrolero Vector en Filipinas (1987, >4.386 muertos): el peor desastre marítimo en tiempos de paz.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · CONTROL DE PASAJEROS",
        "tipoRiesgo": "Sobrecarga Extrema, Guardia de Puente Deficiente y Rescate Marítimo",
        "parrafos": [
            "La noche del 20 de diciembre de 1987, el ferri filipino MV Doña Paz navegaba hacia Manila abarrotado de familias que viajaban por Navidad cuando chocó en el estrecho de Tablas contra el buque tanque MT Vector, cargado con 8.800 barriles de gasolina y derivados inflamables.",
            "El combustible derramado cubrió el mar con un muro de llamas que envolvió ambas naves en minutos. El ferri tenía licencia para 1.518 pasajeros, pero llevaba más de 4.300 personas sin registrar en el manifiesto; los chalecos salvavidas estaban bajo llave y ninguno de los buques mantenía una guardia de puente calificada.",
            "Solo sobrevivieron 24 pasajeros y dos tripulantes. Con más de 4.386 muertos, el naufragio del Doña Paz forzó auditorías internacionales de la OMI sobre manifiestos reales de embarque, control estricto de estabilidad, tripulación licenciada en puente y chalecos accesibles al instante."
        ],
        "puntosClave": [
            "Sobrecarga brutal cercana al triple de la capacidad legal del buque sin registro real de pasajeros en el manifiesto.",
            "Colisión nocturna en mar calmo atribuida a vigilancia deficiente en puente, falta de licencias vigentes y sin alerta por radio.",
            "Chalecos salvavidas almacenados bajo llave e imposibilidad de organizar evacuación al propagarse el fuego de gasolina en el mar.",
            "Refuerzo de controles OMI/SOLAS sobre manifiestos nominales, vigilancia en puente y accesibilidad de equipos de salvamento."
        ],
        "pregunta": "¿Se controla estrictamente la capacidad máxima autorizada y el acceso sin candados a todos los equipos de salvamento de su operación?",
        "fuente": "International Maritime Organization (IMO) & Philippine Board of Marine Inquiry (MV Doña Paz / MT Vector Collision, 1988)"
    },
    {
        "id": "2027-355",
        "fecha": "21 DICIEMBRE",
        "fechaPublicacion": "2027-12-21",
        "expediente": "#355 (2027)",
        "carpeta": "1910-12-21-desastre-minero-pretoria-pit-hulton-lampara-seguridad",
        "titular": "UNA LÁMPARA DAÑADA: LA MINA PRETORIA PIT",
        "palabraResaltada": "INSPECCIÓN",
        "subtitulo": "Explosión subterránea en Lancashire, Inglaterra (1910, 344 muertos) atribuida a una lámpara de seguridad defectuosa en un frente con fuga de metano.",
        "etiquetaImagen": "EQUIPOS EX · MANTENIMIENTO DE SEGURIDAD",
        "tipoRiesgo": "Integridad de Equipos Antiexplosión, Ventilación y Ley Minera Británica",
        "parrafos": [
            "La mañana del 21 de diciembre de 1910, una explosión devastadora destruyó la veta Yard de la mina Pretoria Pit en Westhoughton, Lancashire, matando a 344 mineros de los 345 que trabajaban en el sector apenas cuatro días antes de Navidad.",
            "Un desprendimiento de techo el día anterior había liberado grandes cantidades de metano; la investigación oficial de la Corona determinó que una lámpara de seguridad dañada o mal ensamblada permitió que la llama interna encendiera el gas, propagando una explosión de polvo de carbón por toda la mina.",
            "La catástrofe impulsó directamente la histórica Coal Mines Act de 1911 en el Reino Unido, que impuso inspecciones estrictas de lámparas antes de bajar al pozo, estándares obligatorios de ventilación y brigadas permanentes de rescate minero."
        ],
        "puntosClave": [
            "Desprendimiento de techo que liberó metano acumulado en una galería sin evacuar preventivamente al turno siguiente.",
            "Fallo en la integridad física de una lámpara de seguridad cuya malla defectuosa perdió su capacidad antichispa.",
            "Propagación masiva de la onda explosiva al levantar polvo fino de carbón depositado a lo largo de las galerías.",
            "Promulgación de la Coal Mines Act de 1911 exigiendo inspección individual de equipos Ex y brigadas de rescate."
        ],
        "pregunta": "¿Se inspecciona formalmente la integridad de sellos y certificaciones de cada equipo eléctrico antiexplosión antes de ingresar a zona clasificada?",
        "fuente": "UK Home Office Official Inquiry Report by Sir Richard Redmayne (Hulton Colliery Pretoria Pit Explosion, 1911)"
    },
    {
        "id": "2027-356",
        "fecha": "22 DICIEMBRE",
        "fechaPublicacion": "2027-12-22",
        "expediente": "#356 (2027)",
        "carpeta": "1999-12-22-vuelo-korean-air-cargo-8509-stansted-horizonte-crm",
        "titular": "JERARQUÍA CONTRA INSTRUMENTOS: KOREAN AIR CARGO 8509",
        "palabraResaltada": "JERARQUÍA",
        "subtitulo": "Boeing 747 carguero se estrella tras despegar de Stansted (1999, 4 muertos) por horizonte artificial averiado y falta de asertividad del copiloto.",
        "etiquetaImagen": "CULTURA DE SEGURIDAD · GESTIÓN DE CABINA CRM",
        "tipoRiesgo": "Instrumentación Defectuosa, Gradiente de Autoridad y Mantenimiento Incompleto",
        "parrafos": [
            "El 22 de diciembre de 1999, el Boeing 747 carguero del vuelo 8509 de Korean Air Cargo se estrelló menos de un minuto después de despegar en la oscuridad desde Londres Stansted, falleciendo los cuatro tripulantes a bordo.",
            "La AAIB descubrió que el horizonte artificial (ADI) del comandante estaba averiado desde el vuelo anterior y se había reparado de forma incompleta, quedando congelado en actitud nivelada mientras el avión giraba bruscamente hacia la izquierda. El indicador del copiloto funcionaba bien y sonó la alarma de discrepancia, pero el copiloto nunca desafió al comandante.",
            "El caso se convirtió en un hito mundial sobre cultura justa y CRM: llevó a la aerolínea a transformar completamente su cultura jerárquica, entrenando a tripulaciones y técnicos a cuestionar errores con firmeza y a jamás despachar fallos instrumentales sin verificación completa."
        ],
        "puntosClave": [
            "Reparación incompleta en tierra de un instrumento crítico de actitud (ADI) sin verificar su correcto funcionamiento en prueba.",
            "Confiar ciegamente en un indicador primario congelado ignorando la alarma sonora de discrepancia frente al instrumento del copiloto.",
            "Gradiente excesivo de autoridad en cabina que inhibió al primer oficial de intervenir o tomar los controles a tiempo.",
            "Transformación profunda de cultura de seguridad, comunicación asertiva obligatoria y verificación cruzada de instrumentos."
        ],
        "pregunta": "¿Se siente empoderado cualquier miembro de menor jerarquía en su equipo para detener una maniobra si detecta un instrumento o parámetro errado?",
        "fuente": "UK Air Accidents Investigation Branch (AAIB Report 3/2003, Korean Air Cargo Flight 8509, Boeing 747-2B5F, Stansted)"
    },
    {
        "id": "2027-357",
        "fecha": "23 DICIEMBRE",
        "fechaPublicacion": "2027-12-23",
        "expediente": "#357 (2027)",
        "carpeta": "2003-12-23-fuga-acido-sulfhidrico-pozo-gas-chuandongbei-china",
        "titular": "NUBE LETAL DE H2S: EL POZO CHUANDONGBEI",
        "palabraResaltada": "SULFHÍDRICO",
        "subtitulo": "Reventón de pozo de gas agrio en Chongqing, China (2003, 243 muertos) por falla de control de pozo y demora fatal en encender la antorcha.",
        "etiquetaImagen": "PERFORACIÓN PETROLERA · GAS AGRIO H2S",
        "tipoRiesgo": "Ácido Sulfhídrico Letal, Control de Pozo y Respuesta Comunitaria",
        "parrafos": [
            "La noche del 23 de diciembre de 2003, durante una maniobra de extracción de tubería en el pozo de gas natural Luojia 16H del campo Chuandongbei en Chongqing, China, una pérdida de presión hidrostática desencadenó un reventón descontrolado de gas agrio con altísima concentración de ácido sulfhídrico (H2S).",
            "Al haberse retirado previamente una válvula antirretorno y al demorarse la decisión de encender la fuga para transformar el H2S tóxico en dióxido de azufre menos letal, la nube pesada e invisible se desplazó por valles vecinos mientras los habitantes dormían, causando 243 muertes y más de 9.000 intoxicados.",
            "El desastre transformó los estándares internacionales de perforación de gas agrio: doble barrera mecánica obligatoria en pozo, protocolos de ignición inmediata sin burocracia cuando la evacuación es inviable y sistemas comunitarios de sirenas y refugios."
        ],
        "puntosClave": [
            "Retiro de válvula de seguridad antirretorno en la sarta de perforación eliminando una barrera crítica de control de pozo.",
            "Demora fatal en autorizar el encendido de emergencia del chorro de gas agrio mientras la nube de H2S invadía aldeas.",
            "Ausencia de alarmas comunitarias automáticas y planes de evacuación nocturna alrededor de un yacimiento de alto H2S.",
            "Imposición de doble barrera certificada en pozo, ignición inmediata protocolizada y protección activa a comunidades vecinas."
        ],
        "pregunta": "¿Dispone su planta de protocolos claros y autónomos para neutralizar o evacuar inmediatamente ante una fuga de gas tóxico letal como el H2S?",
        "fuente": "State Administration of Work Safety of China & Society of Petroleum Engineers (SPE Analysis, Chuandongbei Well 16H Blowout, 2004)"
    },
    {
        "id": "2027-358",
        "fecha": "24 DICIEMBRE",
        "fechaPublicacion": "2027-12-24",
        "expediente": "#358 (2027)",
        "carpeta": "1953-12-24-desastre-ferroviario-tangiwai-lahar-volcan-ruapehu",
        "titular": "NOCHEBUENA EN EL RÍO: EL DESASTRE DE TANGIWAI",
        "palabraResaltada": "LAHAR",
        "subtitulo": "Aluvión volcánico del monte Ruapehu derriba puente ferroviario minutos antes del paso de tren expreso en Nueva Zelanda (1953, 151 muertos).",
        "etiquetaImagen": "MONITOREO GEOAMBIENTAL · ALERTAS TEMPRANAS",
        "tipoRiesgo": "Lahares Volcánicos, Integridad de Puentes y Sensores de Nivel en Ríos",
        "parrafos": [
            "En la noche de Nochebuena del 24 de diciembre de 1953, el colapso de la pared de tefra del lago cráter del volcán Ruapehu en Nueva Zelanda liberó un gigantesco lahar de agua, lodo y rocas por el río Whangaehu que destruyó los pilares del puente ferroviario de Tangiwai.",
            "Apenas minutos después llegó el tren expreso nocturno Wellington-Auckland con 285 pasajeros. Un automovilista que vio el puente derrumbado intentó frenarlo agitando una linterna en la oscuridad, pero la locomotora y seis vagones cayeron al torrente fangoso causando 151 muertes.",
            "La tragedia impulsó el desarrollo de uno de los primeros sistemas automáticos de alerta temprana de lahares del mundo: sensores hidráulicos río arriba conectados directamente a semáforos ferroviarios y despachadores, logrando prevenir toda víctima cuando un lahar similar ocurrió en 2007."
        ],
        "puntosClave": [
            "Rotura súbita de una presa natural volcánica generando un aluvión destructivo de barro y rocas a gran velocidad.",
            "Colapso de pilares de un puente ferroviario sin sensores automáticos de integridad ni aviso de crecida río arriba.",
            "Imposibilidad de detener a tiempo un tren nocturno mediante una advertencia manual improvisada a corta distancia.",
            "Implementación del sistema automático de alerta de lahares ERLAWS enlazado a señales ferroviarias, probado con éxito en 2007."
        ],
        "pregunta": "¿Están conectados los sensores de amenaza natural de su infraestructura directamente a bloqueos o alertas automáticas de detención?",
        "fuente": "New Zealand Board of Inquiry Report (Tangiwai Railway Disaster, 1954) & GNS Science Ruapehu Lahar Monitoring Archive"
    },
    {
        "id": "2027-359",
        "fecha": "25 DICIEMBRE",
        "fechaPublicacion": "2027-12-25",
        "expediente": "#359 (2027)",
        "carpeta": "1971-12-25-incendio-hotel-daeyeonggak-seul-propano-rociadores",
        "titular": "TORRE SIN ROCIADORES: EL HOTEL DAEYEONGGAK",
        "palabraResaltada": "ROCIADORES",
        "subtitulo": "Explosión de propano e incendio en rascacielos hotelero de Seúl (1971, 164 muertos) que impulsó códigos modernos para edificios en altura en Asia.",
        "etiquetaImagen": "EDIFICIOS EN ALTURA · PROTECCIÓN ACTIVA",
        "tipoRiesgo": "Almacenamiento de Gas Licuado, Falta de Rociadores y Evacuación Vertical",
        "parrafos": [
            "La mañana de Navidad del 25 de diciembre de 1971, una fuga de gas propano explotó en la cafetería del segundo piso del Hotel Daeyeonggak, un edificio de 22 plantas en el centro de Seúl, desatando un incendio vertical que en minutos envolvió toda la torre.",
            "El hotel carecía de rociadores automáticos, contaba con dos escaleras interiores rápidamente inundadas de humo y las escaleras telescópicas de los bomberos solo alcanzaban hasta el octavo piso. Con las puertas de acceso a la azotea cerradas con llave, 164 personas murieron atrapadas en uno de los peores incendios hoteleros de la historia.",
            "El desastre revolucionó los códigos de construcción en altura en Corea del Sur y Asia: prohibió cilindros de gas licuado en edificios altos, exigió rociadores automáticos integrales, escaleras presurizadas libres de humo y azoteas accesibles para rescate."
        ],
        "puntosClave": [
            "Almacenamiento y uso inseguro de cilindros de propano en un nivel inferior de una torre hotelera de 22 pisos.",
            "Ausencia total de rociadores automáticos y compartimentación cortafuegos para frenar el ascenso del incendio y el humo.",
            "Escaleras invadidas por humo, acceso a la azotea cerrado con llave y equipos de bomberos sin alcance a pisos superiores.",
            "Reforma de códigos en edificios altos exigiendo rociadores obligatorios, escaleras presurizadas y control estricto de gases."
        ],
        "pregunta": "¿Están protegidos los niveles altos de su edificio mediante rociadores automáticos y escaleras presurizadas más allá del alcance de bomberos?",
        "fuente": "National Fire Agency of Korea & NFPA Fire Journal Historical Report (Daeyeonggak Hotel Fire, Seoul, December 1971)"
    },
    {
        "id": "2027-360",
        "fecha": "26 DICIEMBRE",
        "fechaPublicacion": "2027-12-26",
        "expediente": "#360 (2027)",
        "carpeta": "2003-12-26-terremoto-bam-iran-construccion-adobe-sismica",
        "titular": "MUROS SIN REFUERZO: EL TERREMOTO DE BAM",
        "palabraResaltada": "ADOBE",
        "subtitulo": "Sismo M6.6 en Bam, Irán (2003, >26.000 muertos) que pulverizó edificaciones de adobe sin refuerzo y obligó a programas de construcción segura.",
        "etiquetaImagen": "RESILIENCIA SÍSMICA · CONSTRUCCIÓN SEGURA",
        "tipoRiesgo": "Vulnerabilidad de Mampostería No Reforzada, Techos Pesados y Códigos Locales",
        "parrafos": [
            "Al amanecer del 26 de diciembre de 2003, un terremoto superficial de magnitud 6,6 sacudió la histórica ciudad de Bam en el sureste de Irán durante apenas doce segundos, derrumbando más del 80% de sus edificaciones y causando más de 26.000 muertes mientras la población dormía.",
            "El epicentro somero bajo la ciudad amplificó violentamente las ondas sísmicas sobre viviendas de adobe sin refuerzo y edificios de ladrillo mal confinados con techos pesados que colapsaron de golpe sin dejar espacios vacíos de supervivencia, destruyendo también hospitales y centros de respuesta.",
            "Bam dejó una lección universal de gestión del riesgo: los terremotos no matan por sí solos, sino las estructuras vulnerables. Impulsó la aplicación estricta de códigos sísmicos locales, el reforzamiento de infraestructura crítica hospitalaria y técnicas asequibles de confinamiento estructural."
        ],
        "puntosClave": [
            "Colapso total y pulverización de edificaciones de adobe y mampostería no reforzada con techos excesivamente pesados.",
            "Falta de aplicación práctica de los códigos sísmicos nacionales en la construcción residencial y de servicios esenciales.",
            "Destrucción simultánea de hospitales locales y estaciones de emergencia, paralizando la atención en las primeras horas.",
            "Programas de reforzamiento de edificios críticos y capacitación obligatoria en construcción sismorresistente confinada."
        ],
        "pregunta": "¿Han sido evaluadas y reforzadas estructuralmente las instalaciones críticas y centros de control de su organización frente a sismos severos?",
        "fuente": "Earthquake Engineering Research Institute (EERI) & International Institute of Earthquake Engineering and Seismology (IIEES Bam Report, 2004)"
    },
    {
        "id": "2027-361",
        "fecha": "27 DICIEMBRE",
        "fechaPublicacion": "2027-12-27",
        "expediente": "#361 (2027)",
        "carpeta": "1991-12-27-milagro-gottrora-vuelo-sas-751-hielo-transparente",
        "titular": "HIELO INVISIBLE: EL MILAGRO DE GOTTRÖRA (SAS 751)",
        "palabraResaltada": "HIELO",
        "subtitulo": "Hielo transparente no detectado en alas apaga ambos motores de un MD-81 en Suecia (1991); aterrizaje forzoso impecable salvó las 129 vidas.",
        "etiquetaImagen": "INSPECCIÓN TÁCTIL · OPERACIONES INVERNALES",
        "tipoRiesgo": "Hielo Transparente en Alas, Deshielo Incompleto y Automatización Oculta",
        "parrafos": [
            "El 27 de diciembre de 1991, apenas 25 segundos después de despegar de Estocolmo bajo clima invernal, el McDonnell Douglas MD-81 del vuelo 751 de Scandinavian Airlines sufrió el apagado sucesivo de ambos motores traseros al ingerir fragmentos de hielo transparente desprendidos de las raíces alares.",
            "Una capa de hielo transparente formada por combustible gélido bajo las alas había pasado inadvertida en la inspección visual rutinaria previa al despegue. Además, un sistema automático de recuperación de empuje que los pilotos desconocían aceleró los motores dañados acelerando su destrucción.",
            "Con el avión planeando en silencio entre nubes bajas, la tripulación ejecutó un aterrizaje forzoso extraordinario en un claro nevado en Gottröra: el fuselaje se partió en tres pero las 129 personas sobrevivieron. El caso impuso la inspección táctil obligatoria de alas y la transparencia total de sistemas automatizados."
        ],
        "puntosClave": [
            "Formación de hielo transparente casi invisible sobre el ala fría que no fue detectada mediante inspección meramente visual.",
            "Desprendimiento de láminas de hielo al flexionar el ala en el despegue, ingeridas por ambos motores montados atrás.",
            "Intervención de un sistema automático de empuje desconocido por la tripulación que empeoró el daño motriz.",
            "Imposición de inspección táctil obligatoria de superficies en clima frío y entrenamiento pleno sobre automatizaciones ocultas."
        ],
        "pregunta": "¿Exigen sus inspecciones críticas verificación física directa en vez de confiar solo en una mirada rápida, y conoce su equipo cada automatismo oculto?",
        "fuente": "Swedish Accident Investigation Authority (Statens Haverikommission Report C 1993:57, SAS Flight 751, MD-81 OY-KHO, Gottröra)"
    },
    {
        "id": "2027-362",
        "fecha": "28 DICIEMBRE",
        "fechaPublicacion": "2027-12-28",
        "expediente": "#362 (2027)",
        "carpeta": "1978-12-28-vuelo-united-airlines-173-portland-nacimiento-crm",
        "titular": "EL NACIMIENTO DEL CRM: UNITED AIRLINES 173",
        "palabraResaltada": "CRM",
        "subtitulo": "DC-8 se queda sin combustible dando vueltas sobre Portland por fijación en un tren de aterrizaje (1978, 10 muertos); dio origen mundial al CRM.",
        "etiquetaImagen": "FACTORES HUMANOS · GESTIÓN DE RECURSOS (CRM)",
        "tipoRiesgo": "Efecto Túnel, Gestión del Tiempo y Comunicación Asertiva en Equipo",
        "parrafos": [
            "El 28 de diciembre de 1978, el Douglas DC-8 del vuelo 173 de United Airlines con 189 personas se aproximaba a Portland cuando un golpe fuerte y una luz apagada del tren de aterrizaje llevaron al comandante a entrar en patrón de espera para investigar el problema y preparar la cabina.",
            "Durante casi una hora, el capitán quedó completamente absorbido por la falla mecánica menor mientras el ingeniero de vuelo y el primer oficial advertían con excesiva timidez que el combustible se agotaba. Los cuatro motores se apagaron en el aire y el avión se estrelló en un barrio residencial causando 10 muertes.",
            "La recomendación histórica de la NTSB dio origen al Crew Resource Management (CRM), la metodología de trabajo en equipo, comunicación asertiva y conciencia situacional compartida que hoy salva miles de vidas en aviación, cirugía, energía nuclear e industria de procesos."
        ],
        "puntosClave": [
            "Fijación cognitiva del comandante en un problema mecánico manejable descuidando el recurso crítico más vital: el combustible.",
            "Falta de asertividad del copiloto e ingeniero de vuelo para escalar de manera directa e inequívoca la emergencia de combustible.",
            "Ausencia de gestión estructurada del tiempo y asignación clara de roles en cabina durante una anomalía no rutinaria.",
            "Creación formal del entrenamiento CRM (Crew Resource Management), adoptado hoy en todas las industrias de alto riesgo."
        ],
        "pregunta": "¿Sabe su equipo romper el efecto túnel ante una avería menor y comunicar con firmeza cuando un parámetro crítico está por agotarse?",
        "fuente": "National Transportation Safety Board (NTSB Report AAR-79-07, United Airlines Flight 173, DC-8-61, Portland OR, 1979)"
    },
    {
        "id": "2027-363",
        "fecha": "29 DICIEMBRE",
        "fechaPublicacion": "2027-12-29",
        "expediente": "#363 (2027)",
        "carpeta": "1972-12-29-vuelo-eastern-401-everglades-distraccion-bombilla",
        "titular": "DISTRACCIÓN POR UNA BOMBILLA: EASTERN AIR LINES 401",
        "palabraResaltada": "DISTRACCIÓN",
        "subtitulo": "Lockheed L-1011 desciende inadvertidamente en los Everglades (1972, 101 muertos) mientras toda la tripulación revisaba una bombilla de diez dólares.",
        "etiquetaImagen": "CONCIENCIA SITUACIONAL · ASIGNACIÓN DE ROLES",
        "tipoRiesgo": "Pérdida de Monitoreo, Desconexión Inadvertida de Automatismo y Distracción",
        "parrafos": [
            "La noche del 29 de diciembre de 1972, el moderno Lockheed L-1011 TriStar del vuelo 401 de Eastern Air Lines con 176 personas orbitaba sobre los pantanos de los Everglades cerca de Miami cuando la luz verde del tren de nariz no se encendió al bajarlo.",
            "Los tres tripulantes en cabina concentraron toda su atención en desmontar y revisar la pequeña bombilla fundida, sin que nadie quedara a cargo de vigilar los instrumentos de vuelo. Un ligero toque involuntario en los mandos desconectó el mantenimiento de altitud del piloto automático, iniciando un descenso silencioso hacia el pantano que costó 101 vidas.",
            "El siniestro instauró una regla de oro universal en salas de control, cabinas y operaciones industriales: ante cualquier falla secundaria, una persona designada debe mantener siempre el control y monitoreo primario del sistema ('aviate first')."
        ],
        "puntosClave": [
            "Absorción simultánea de toda la tripulación en una falla menor de indicación dejando sin vigilancia el vuelo del avión.",
            "Desconexión parcial inadvertida del piloto automático en el canal de altitud sin una alerta suficientemente llamativa.",
            "Falta de división explícita de roles entre quien opera y vigila el proceso principal y quien diagnostica la anomalía.",
            "Establecimiento de la regla de oro de prioridad operativa y alertas claras de desconexión de modos automáticos."
        ],
        "pregunta": "Cuando surge una falla menor en su planta o cabina, ¿queda siempre explícitamente asignado un operador dedicado a vigilar el proceso principal?",
        "fuente": "National Transportation Safety Board (NTSB Report AAR-73-14, Eastern Air Lines Flight 401, L-1011, Everglades FL, 1973)"
    },
    {
        "id": "2027-364",
        "fecha": "30 DICIEMBRE",
        "fechaPublicacion": "2027-12-30",
        "expediente": "#364 (2027)",
        "carpeta": "1903-12-30-incendio-teatro-iroquois-chicago-barra-antipanico",
        "titular": "EL ORIGEN DE LA BARRA ANTIPÁNICO: TEATRO IROQUOIS",
        "palabraResaltada": "ANTIPÁNICO",
        "subtitulo": "Incendio del teatro 'absolutamente ignífugo' de Chicago (1903, 602 muertos) que dio origen a la barra antipánico y puertas con apertura hacia afuera.",
        "etiquetaImagen": "SEGURIDAD HUMANA · BARRAS ANTIPÁNICO",
        "tipoRiesgo": "Falsa Confianza en Diseño, Puertas Hacia Adentro y Evacuación Masiva",
        "parrafos": [
            "El 30 de diciembre de 1903, el flamante Teatro Iroquois de Chicago —anunciado en sus folletos como 'absolutamente a prueba de fuego'— acogía a casi dos mil espectadores cuando una chispa de un foco de arco incendió las cortinas del escenario y desató una bola de fuego sobre la sala.",
            "El telón cortafuegos quedó atascado a mitad de bajada, las salidas carecían de señalización, muchas puertas abrían hacia adentro o estaban ocultas tras cortinas y cerradas con pasadores desconocidos. En menos de quince minutos murieron 602 personas, la mayoría aplastadas contra puertas que no cedían.",
            "Conmovido por la tragedia, el herrero Carl Prinzler diseñó en 1908 junto a Von Duprin la primera barra antipánico horizontal, y los códigos mundiales impusieron puertas de evacuación con apertura hacia el exterior, salidas iluminadas y prohibición de bloquear vías de escape."
        ],
        "puntosClave": [
            "Exceso de confianza comercial declarando un edificio 'ignífugo' sin rociadores, alarmas ni telón cortafuegos funcional.",
            "Puertas de salida que abrían hacia adentro o tenían cerraduras complejas imposibles de accionar bajo presión de multitud.",
            "Salidas de emergencia ocultas tras cortinas decorativas, sin iluminación ni señalización visible en oscuridad.",
            "Invención de la barra antipánico y mandato global de puertas de evacuación con apertura libre hacia el exterior."
        ],
        "pregunta": "¿Abren todas las puertas de evacuación de su lugar de trabajo hacia el sentido de salida y cuentan con barras antipánico verificadas?",
        "fuente": "Chicago City Council Investigation & NFPA Historical Archive (Iroquois Theatre Fire, December 30, 1903)"
    },
    {
        "id": "2027-365",
        "fecha": "31 DICIEMBRE",
        "fechaPublicacion": "2027-12-31",
        "expediente": "#365 (2027)",
        "carpeta": "1986-12-31-incendio-hotel-dupont-plaza-san-juan-rociadores",
        "titular": "FIN DE AÑO SIN ROCIADORES: HOTEL DUPONT PLAZA",
        "palabraResaltada": "ROCIADORES",
        "subtitulo": "Incendio provocado en salón sin rociadores en San Juan, Puerto Rico (1986, 97 muertos) que impulsó la Ley Federal de Seguridad Hotelera de EE.UU.",
        "etiquetaImagen": "PROTECCIÓN CONTRA INCENDIOS · CIERRE ANUAL HSE",
        "tipoRiesgo": "Ausencia de Rociadores Automáticos, Flashover y Puertas Inversas",
        "parrafos": [
            "La tarde de Nochevieja del 31 de diciembre de 1986, en medio de un tenso conflicto laboral en el Hotel Dupont Plaza de San Juan, Puerto Rico, un incendio provocado en mobiliario almacenado dentro de un salón de fiestas sin rociadores evolucionó en minutos hacia un flashover devastador.",
            "La ola de fuego y gases supercalientes estalló hacia el casino adyacente donde cientos de huéspedes intentaron huir por puertas que abrían hacia adentro y salidas bloqueadas, causando 97 muertes y más de 140 heridos. La ausencia de rociadores automáticos y alarmas audibles impidió contener el fuego en su origen.",
            "Esta tragedia del último día del año impulsó la Ley Federal de Seguridad contra Incendios en Hoteles y Moteles de 1990 en Estados Unidos, exigiendo rociadores automáticos y detectores en cada habitación, y cerrando nuestro ciclo anual con una verdad irrefutable: cada norma preventiva salva vidas reales."
        ],
        "puntosClave": [
            "Almacenamiento de muebles combustibles en un salón sin rociadores automáticos que permitió un flashover fulminante.",
            "Inexistencia de una alarma general funcional y de puertas de evacuación que abrieran en el sentido de salida del casino.",
            "Riesgos de seguridad física y protección contra incendios agravados durante un conflicto laboral no gestionado preventivamente.",
            "Promulgación de la Hotel and Motel Fire Safety Act de 1990 imponiendo rociadores automáticos y detectores obligatorios."
        ],
        "pregunta": "Al cerrar este año de lecciones HSE, ¿qué barrera crítica de protección contra incendios o evacuación reforzará hoy mismo en su instalación?",
        "fuente": "National Fire Protection Association (NFPA Investigation Report, Dupont Plaza Hotel Fire, San Juan PR, 1987) & OSHA Archive"
    }
]

# VALIDACIÓN ESTRICTA PRE-GENERACIÓN DE FECHAS EXACTAS (0 DESCALCES)
assert len(CASOS_DICIEMBRE) == 31, f"Se esperaban 31 casos, se encontraron {len(CASOS_DICIEMBRE)}"
for idx, c in enumerate(CASOS_DICIEMBRE, 1):
    expected_fp = f"2027-12-{idx:02d}"
    expected_ft = f"{idx:02d} DICIEMBRE"
    assert c["fechaPublicacion"] == expected_fp, f"Error fp en {c['id']}: {c['fechaPublicacion']} != {expected_fp}"
    assert c["fecha"] == expected_ft, f"Error fecha en {c['id']}: {c['fecha']} != {expected_ft}"
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-", c["carpeta"])
    assert m is not None, f"Slug inválido en {c['id']}: {c['carpeta']}"
    _, s_mes, s_dia = m.groups()
    assert s_mes == "12" and s_dia == f"{idx:02d}", f"DESCALCE EN {c['id']}: slug tiene {s_mes}-{s_dia} pero debe ser 12-{idx:02d}"

code_lines = [
    "# -*- coding: utf-8 -*-",
    '"""',
    "Generador Maestro Edición 2027 - MES DE DICIEMBRE COMPLETO (Casos #335 al #365)",
    "31 días consecutivos con curaduría técnica, fechas 100% exactas, portadas Pillow y síntesis Kokoro.",
    "CIERRE ANUAL EDICIÓN OFICIAL 2027 (365/365 DÍAS COMPLETOS).",
    '"""',
    "",
    "import os",
    "import sys",
    "import json",
    "",
    f"DICIEMBRE_2027_DATA = {json.dumps(CASOS_DICIEMBRE, indent=4, ensure_ascii=False)}"
]

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(code_lines))

print(f"✓ Archivo {SCRIPT_PATH} creado y validado con 31 casos (0 descalces de fecha).")
