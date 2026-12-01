# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_septiembre.py
Genera la estructura de metadatos completa para los 30 días de Septiembre 2027 (#244 al #273).
Incluye validación estricta de correspondencia exacta MM-DD entre slug, fecha y fechaPublicacion.
"""

import os
import re
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_septiembre.py"

CASOS_SEPTIEMBRE = [
    {
        "id": "2027-244",
        "fecha": "01 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-01",
        "expediente": "#244 (2027)",
        "carpeta": "1923-09-01-gran-terremoto-kanto-japon-tormenta-fuego-codigos-sismicos",
        "titular": "LA TORMENTA DE FUEGO: EL GRAN TERREMOTO DE KANTŌ",
        "palabraResaltada": "TORMENTA",
        "subtitulo": "Sismo M7.9 en Tokio y Yokohama seguido de tornados ígneos por estufas y licuefacción: nacimiento de los códigos sísmicos.",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · INCENDIO POST-SISMO",
        "tipoRiesgo": "Diseño Sismorresistente, Licuefacción y Prevención de Incendios Urbanos",
        "parrafos": [
            "El 1 de septiembre de 1923, dos minutos antes del mediodía, un megaterremoto de magnitud 7,9 sacudió la llanura de Kantō en Japón, derrumbando miles de edificios de madera en Tokio y Yokohama justo cuando se encendían estufas para cocinar el almuerzo.",
            "La ruptura de las redes de agua potable, la licuefacción de rellenos costeros y los vientos de un tifón cercano fusionaron los focos en una tormenta de fuego. Un tornado ígneo de 100 metros de altura calcinó a 38.000 refugiados en la explanada de Honjo en menos de 15 minutos.",
            "Murieron más de 105.000 personas, casi el 90% por fuego secundario. La tragedia dio origen al primer código de construcción sismorresistente obligatorio del mundo en 1924, avenidas cortafuegos, redes hídricas autónomas y válvulas de corte automático de gas ante sismos."
        ],
        "puntosClave": [
            "Conjunción letal de sismo severo, ruptura de redes contra incendios y fuentes abiertas de ignición masivas.",
            "Licuefacción de suelos blandos de relleno portuario que colapsó cimientos y conducciones subterráneas.",
            "Ausencia de barreras cortafuegos urbanas y refugios protegidos contra radiación térmica extrema.",
            "Promulgación del primer código mundial de diseño sísmico y sistemas automáticos de corte de gas."
        ],
        "pregunta": "¿Dispone su planta de válvulas sísmicas de corte automático de combustibles y reserva de agua contra incendios independiente?",
        "fuente": "Cabinet Office of Japan (Central Disaster Management Council Report on the 1923 Great Kantō Earthquake)"
    },
    {
        "id": "2027-245",
        "fecha": "02 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-02",
        "expediente": "#245 (2027)",
        "carpeta": "1998-09-02-vuelo-swissair-111-incendio-electrico-mylar-peggys-cove",
        "titular": "FUEGO OCULTO EN EL TECHO: EL VUELO SWISSAIR 111",
        "palabraResaltada": "OCULTO",
        "subtitulo": "Arco eléctrico en cableado de entretenimiento que incendió aislante Mylar metalizado sobre un MD-11 con 229 fallecidos.",
        "etiquetaImagen": "SEGURIDAD ELÉCTRICA · MATERIALES IGNÍFUGOS",
        "tipoRiesgo": "Integridad de Cableado, Inflamabilidad de Aislamientos y Gestión de Modificaciones",
        "parrafos": [
            "El 2 de septiembre de 1998, el vuelo 111 de Swissair, un MD-11 con 229 personas que volaba de Nueva York a Ginebra, detectó olor a humo eléctrico sobre Nueva Escocia. Un arco eléctrico detrás de los paneles del techo encendió mantas aislantes de Mylar metalizado propagando un fuego oculto imparable.",
            "La investigación de la TSB demostró que el sistema de entretenimiento de primera clase había sido conectado indebidamente al bus eléctrico principal, impidiendo aislarlo. Mientras los pilotos ejecutaban largas listas de chequeo y botaban combustible, el fuego destruyó la aviónica en 16 minutos.",
            "Sin instrumentos ni control en la oscuridad nocturna, la aeronave cayó al océano frente a Peggys Cove sin supervivientes. El siniestro prohibió el aislante Mylar en aviación comercial, impuso aterrizaje inmediato ante humo y exigió aislamiento independiente para sistemas no esenciales."
        ],
        "puntosClave": [
            "Propagación acelerada de fuego oculto sobre mantas de aislamiento térmico-acústico de Mylar metalizado.",
            "Deficiencia en Gestión del Cambio (STC) al conectar un sistema de entretenimiento al bus crítico de cabina.",
            "Demora fatal al priorizar listas de verificación extensas y descarga de combustible frente a un incendio activo.",
            "Prohibición mundial de aislantes inflamables ocultos e implantación de disyuntores de falla de arco eléctrico."
        ],
        "pregunta": "¿Se evalúa la compatibilidad eléctrica e inflamabilidad de materiales ocultos antes de instalar equipos auxiliares en su planta?",
        "fuente": "Transportation Safety Board of Canada (TSB Aviation Investigation Report A98H0003, Swissair Flight 111)"
    },
    {
        "id": "2027-246",
        "fecha": "03 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-03",
        "expediente": "#246 (2027)",
        "carpeta": "1989-09-03-vuelo-varig-254-error-rumbo-formato-numerico-amazonas",
        "titular": "UN CERO SIN PUNTO DECIMAL: EL VUELO VARIG 254",
        "palabraResaltada": "DECIMAL",
        "subtitulo": "Cambio no capacitado en formato numérico de rumbo (0270 leído como 270°) desvió un Boeing 737 hacia la selva amazónica.",
        "etiquetaImagen": "ERGONOMÍA COGNITIVA · INTERFACES Y DOCUMENTOS",
        "tipoRiesgo": "Factores Humanos, Diseño de Documentos Operativos y Sesgo de Confirmación",
        "parrafos": [
            "El 3 de septiembre de 1989, el vuelo 254 de Varig, un Boeing 737-200 con 54 personas que despegó de Marabá hacia Belém en Brasil, voló durante más de dos horas en dirección completamente opuesta hacia la selva amazónica hasta quedarse sin combustible y caer sobre los árboles en Mato Grosso.",
            "El capitán leyó el rumbo impreso '0270' en un nuevo formato de plan de vuelo que incluía décimas sin punto decimal (significando 027,0°) e ingresó erróneamente 270° oeste. El copiloto copió el mismo error sin contrastar la carta aeronáutica, y el comandante ignoró el sol de frente por sesgo de confirmación.",
            "Murieron 13 pasajeros antes del rescate dos días después. El caso es referente mundial en ergonomía cognitiva: demostró que alterar formatos numéricos críticos sin entrenamiento ni separadores claros induce errores humanos predecibles que requieren validación cruzada independiente."
        ],
        "puntosClave": [
            "Modificación del formato numérico del plan de vuelo sin punto decimal explícito ni notificación a tripulaciones.",
            "Ausencia de verificación cruzada independiente por parte del primer oficial con las cartas de navegación.",
            "Sesgo de confirmación severo que llevó a descartar la posición del sol y la falta de señal de radioayudas.",
            "Rediseño de documentación operativa crítica bajo principios de ergonomía cognitiva y gestión formal del cambio."
        ],
        "pregunta": "¿Se auditan los cambios de formato en formularios, planos o pantallas de control para evitar errores de lectura numérica?",
        "fuente": "Centro de Investigação e Prevenção de Acidentes Aeronáuticos (CENIPA Final Report, Varig Flight 254, PP-VMK)"
    },
    {
        "id": "2027-247",
        "fecha": "04 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-04",
        "expediente": "#247 (2027)",
        "carpeta": "1971-09-04-vuelo-alaska-airlines-1866-senal-vor-cfit-juneau",
        "titular": "SEÑAL ENGAÑOSA EN LAS NUBES: EL VUELO ALASKA 1866",
        "palabraResaltada": "SEÑAL",
        "subtitulo": "Boeing 727 estrellado contra el cañón Chilkat tras señal VOR prematura sin verificación cruzada: 111 fallecidos.",
        "etiquetaImagen": "NAVEGACIÓN INSTRUMENTAL · VALIDACIÓN REDUNDANTE",
        "tipoRiesgo": "Vuelo Controlado contra el Terreno (CFIT) y Verificación de Instrumentación",
        "parrafos": [
            "El 4 de septiembre de 1971, el vuelo 1866 de Alaska Airlines, un Boeing 727-100 con 111 personas que aproximaba por instrumentos a Juneau en medio de nubes bajas y montañas glaciares, descendió prematuramente a más de 30 kilómetros de la pista e impactó el cañón Chilkat sin sobrevivientes.",
            "La NTSB determinó que una señal de radiofaro VOR defectuosa o distorsionada indicó erróneamente y sin bandera de falla que la aeronave ya había superado el punto de seguridad Barlow. Los pilotos confiaron en ese único indicador sin contrastarlo con el equipo de distancia DME ni el cronometraje.",
            "Fue en su época el peor siniestro de una sola aeronave en Estados Unidos. Aceleró la obligatoriedad del sistema de alerta de proximidad al terreno (GPWS) e impuso la regla estricta de comprobar la posición con fuentes independientes antes de descender en zonas montañosas."
        ],
        "puntosClave": [
            "Indicación electrónica engañosa del receptor VOR sin despliegue de bandera de advertencia de falla.",
            "Dependencia exclusiva de una única fuente de navegación sin validación cruzada mediante DME o cronómetro.",
            "Descenso prematuro por debajo de la altitud mínima de sector en terreno montañoso con visibilidad nula (CFIT).",
            "Impulso regulatorio definitivo para la adopción obligatoria del sistema GPWS en la aviación comercial."
        ],
        "pregunta": "¿Exigen sus procedimientos críticos validar una lectura instrumental con una segunda fuente independiente antes de actuar?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-72/28, Alaska Airlines Flight 1866, N2969G, Juneau, Alaska)"
    },
    {
        "id": "2027-248",
        "fecha": "05 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-05",
        "expediente": "#248 (2027)",
        "carpeta": "1956-09-05-colision-ferroviaria-robinson-nuevo-mexico-cambio-vias",
        "titular": "LA PALANCA PREMATURA: LA COLISIÓN DE ROBINSON",
        "palabraResaltada": "PALANCA",
        "subtitulo": "Accionamiento manual de cambio de agujas a 200 metros de un tren expreso a 110 km/h en Nuevo México con 20 trabajadores muertos.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · ENCLAVAMIENTOS DE VÍA",
        "tipoRiesgo": "Enclavamientos a Prueba de Fallos y Prevención de Error Humano en Desvíos",
        "parrafos": [
            "El 5 de septiembre de 1956, en la estación de Robinson, Nuevo México, el tren expreso Chief del Ferrocarril de Santa Fe circulaba a 110 km/h por la vía principal mientras el expreso Fast Mail esperaba detenido en un desvío lateral para cederle el paso prioritario.",
            "Por una confusión mental súbita, un guardafrenos del tren detenido accionó manualmente la palanca de cambio de agujas justo cuando el Chief estaba a menos de 200 metros. Sin distancia de frenado posible, la locomotora ingresó al desvío y chocó de frente, matando a 20 empleados ferroviarios.",
            "La investigación reveló la inexistencia de enclavamientos eléctricos que bloquearan la aguja manual mientras un tren ocupaba el circuito de aproximación. La tragedia impulsó los cerrojos eléctricos temporizados y el Control de Tráfico Centralizado a prueba de fallos en líneas principales."
        ],
        "puntosClave": [
            "Accionamiento humano prematuro de un cambio de vías manual sin bloqueo mecánico ni eléctrico de aproximación.",
            "Ausencia de barreras físicas a prueba de fallos (interlocks) capaces de impedir maniobras frente a trenes en marcha.",
            "Aplastamiento telescópico de los coches delanteros de servicio ocupados por tripulación y personal de cocina.",
            "Imposición de enclavamientos eléctricos temporizados y Control de Tráfico Centralizado en vías de alta velocidad."
        ],
        "pregunta": "¿Impiden los enclavamientos físicos de su planta accionar una válvula o interruptor crítico cuando el equipo está en operación?",
        "fuente": "Interstate Commerce Commission (ICC Railroad Accident Investigation Report No. 3706, Robinson, New Mexico)"
    },
    {
        "id": "2027-249",
        "fecha": "06 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-06",
        "expediente": "#249 (2027)",
        "carpeta": "1869-09-06-desastre-mina-avondale-pensilvania-unico-pozo-evacuacion",
        "titular": "UN SOLO POZO HACIA EL FUEGO: EL DESASTRE DE AVONDALE",
        "palabraResaltada": "POZO",
        "subtitulo": "Incendio en el único pozo vertical de madera atrapa y asfixia a 110 mineros en Pensilvania: nacimiento de la doble salida obligatoria.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · REDUNDANCIA DE SALIDAS",
        "tipoRiesgo": "Evacuación Subterránea, Ventilación Minera y Prevención de Incendios en Bocaminas",
        "parrafos": [
            "El 6 de septiembre de 1869, en Plymouth Township, Pensilvania, un incendio originado por un horno subterráneo de ventilación encendió el único pozo vertical de madera de la mina de antracita Avondale, devorando el edificio de clasificación construido directamente sobre la boca del pozo.",
            "Toneladas de escombros ardientes se desplomaron sellando por completo la única vía hacia la superficie e inundando las galerías con monóxido de carbono. Sin ninguna salida secundaria de escape, 108 mineros atrapados y 2 rescatistas murieron asfixiados en la oscuridad.",
            "La tragedia dio origen en 1870 a la primera ley integral de seguridad minera en Estados Unidos: prohibió edificaciones combustibles sobre bocaminas, abolió los hornos de ventilación a fuego abierto y consagró la regla sagrada de exigir al menos dos salidas independientes en toda mina subterránea."
        ],
        "puntosClave": [
            "Existencia de un único pozo vertical para acceso, extracción y ventilación sin vía secundaria de evacuación.",
            "Construcción de una planta de madera altamente combustible directamente sobre la boca del pozo principal.",
            "Uso de hornos de fuego abierto subterráneos que actuaron como fuente de ignición directa en presencia de madera.",
            "Legislación histórica pionera: obligatoriedad universal de dos salidas independientes y cuerpo de inspectores de minas."
        ],
        "pregunta": "¿Cuentan todas las áreas confinadas, galerías o salas técnicas de su instalación con al menos dos rutas de escape independientes?",
        "fuente": "Pennsylvania Department of Environmental Protection & U.S. Mine Safety and Health Administration (Avondale Mine Disaster Archive)"
    },
    {
        "id": "2027-250",
        "fecha": "07 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-07",
        "expediente": "#250 (2027)",
        "carpeta": "2011-09-07-accidente-yak42-lokomotiv-yaroslavl-frenado-despegue",
        "titular": "FRENO EN LA CARRERA: EL ACCIDENTE DE YAROSLAVL",
        "palabraResaltada": "FRENO",
        "subtitulo": "Frenado inadvertido durante el despegue por neuropatía médica oculta y capacitación deficiente en un Yak-42 con 44 fallecidos.",
        "etiquetaImagen": "FACTORES HUMANOS · APTITUD MÉDICA Y TRANSICIÓN",
        "tipoRiesgo": "Aptitud Psicofísica, Entrenamiento de Transición y Supervisión Operacional",
        "parrafos": [
            "El 7 de septiembre de 2011, en Yaroslavl, Rusia, el Yak-42 que transportaba al equipo de hockey Lokomotiv Yaroslavl no logró despegar pese a disponer de 3.000 metros de pista y motores operativos, sobrepasó el final del asfalto, golpeó una antena ILS y se estrelló ardiendo junto al Volga con 44 muertos.",
            "La investigación del MAK descubrió que el primer oficial aplicó presión involuntaria constante sobre los pedales de freno durante toda la carrera debido a una neuropatía periférica oculta tratada con fármacos sedantes prohibidos y a hábitos motores heredados de una aeronave distinta (Yak-40).",
            "Las auditorías destaparon registros falsificados de entrenamiento y exámenes médicos omitidos. El desastre forzó controles toxicológicos y médicos estrictos, programas rigurosos de transición en simulador y la disciplina inquebrantable de abortar el despegue ante aceleración anormal."
        ],
        "puntosClave": [
            "Presión inadvertida sobre pedales de freno durante el despegue por transferencia negativa de hábitos de otra cabina.",
            "Falla grave en medicina laboral al permitir operar a un piloto con neuropatía periférica y medicación sedante.",
            "Falsificación administrativa de registros de entrenamiento de transición y ausencia de coordinación de cabina (CRM).",
            "Obligatoriedad de abortar maniobras críticas ante cualquier desviación de desempeño antes del punto de no retorno."
        ],
        "pregunta": "¿Garantiza su programa de salud ocupacional que ningún operador realice tareas críticas bajo medicación que afecte sus reflejos?",
        "fuente": "Interstate Aviation Committee (MAK Final Report on the Yak-42D RA-42434 Accident at Tunoshna Airport, Yaroslavl)"
    },
    {
        "id": "2027-251",
        "fecha": "08 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-08",
        "expediente": "#251 (2027)",
        "carpeta": "1994-09-08-vuelo-usair-427-valvula-timon-boeing-737-pittsburgh",
        "titular": "EL TIMÓN INVERTIDO: EL VUELO USAIR 427",
        "palabraResaltada": "TIMÓN",
        "subtitulo": "Atasco térmico en válvula PCU única que invirtió el timón de un Boeing 737 en Pittsburgh con 132 muertos: rediseño mundial.",
        "etiquetaImagen": "INGENIERÍA MECÁNICA · FALLA DE PUNTO ÚNICO",
        "tipoRiesgo": "Integridad de Sistemas Hidráulicos, Redundancia Mecánica y Diseño Tolerante a Fallos",
        "parrafos": [
            "El 8 de septiembre de 1994, el vuelo 427 de USAir, un Boeing 737-300 con 132 personas que descendía hacia Pittsburgh en cielo despejado, giró súbitamente a la izquierda, volcó invertido y cayó en picado en 28 segundos sin dejar sobrevivientes, en un caso investigado durante cuatro años y medio.",
            "Las pruebas criogénicas de la NTSB descubrieron que al ingresar fluido hidráulico caliente a la válvula PCU fría del timón, la expansión térmica diferencial podía atascar la corredera secundaria provocando la deflexión total del timón en sentido contrario al ordenado por los pilotos.",
            "Al depender el 737 de una única válvula sin redundancia, el fallo resultó letal a baja velocidad. La investigación forzó el rediseño mundial con válvulas redundantes en miles de 737, amplió los parámetros de cajas negras e introdujo entrenamiento en recuperación de actitudes anormales."
        ],
        "puntosClave": [
            "Falla de punto único en la unidad hidráulica de control (PCU) del timón sin sistema redundante independiente.",
            "Atasco e inversión del comando por choque térmico diferencial entre fluido hidráulico caliente y carcasa fría.",
            "Limitación inicial de datos en los registradores de vuelo que prolongó más de cuatro años el hallazgo de la causa raíz.",
            "Rediseño obligatorio a nivel global con actuadores duales y entrenamiento de simulador ante inversión de controles."
        ],
        "pregunta": "¿Se han eliminado los puntos únicos de falla en los sistemas hidráulicos o de control críticos de su maquinaria?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-99/01, USAir Flight 427 Boeing 737-3B7 Accident near Aliquippa, PA)"
    },
    {
        "id": "2027-252",
        "fecha": "09 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-09",
        "expediente": "#252 (2027)",
        "carpeta": "1969-09-09-colision-aerea-fairland-allegheny-853-indiana-ver-evitar",
        "titular": "EL LÍMITE DEL OJO HUMANO: LA COLISIÓN DE FAIRLAND",
        "palabraResaltada": "LÍMITE",
        "subtitulo": "Choque en vuelo entre DC-9 de Allegheny 853 y avioneta sin transpondedor en Indiana (83 muertos): creación del espacio Clase B.",
        "etiquetaImagen": "CONTROL DE TRÁFICO · SEGREGACIÓN DE RIESGOS",
        "tipoRiesgo": "Separación Positiva de Tráfico, Limitaciones Visuales y Controles de Ingeniería",
        "parrafos": [
            "El 9 de septiembre de 1969, cerca de Indianápolis, Indiana, el DC-9 del vuelo 853 de Allegheny Airlines descendía atravesando nubes dispersas cuando colisionó en el aire contra una avioneta Piper PA-28 sin contacto por radio ni transpondedor, arrancando la cola del reactor y matando a las 83 personas a bordo de ambas naves.",
            "La investigación de la NTSB demostró el fracaso físico del principio 'ver y evitar' en zonas terminales con aviones rápidos: la velocidad de cierre superior a 400 km/h, la nubosidad y los marcos de ventanillas hicieron imposible la detección visual a tiempo, mientras el radar carecía de datos de la avioneta.",
            "El siniestro impulsó la creación de las Áreas de Control Terminal (espacio aéreo Clase B) alrededor de grandes aeropuertos, exigiendo separación positiva por radar y transpondedores de altitud Modo C obligatorios, sustituyendo la vigilancia visual falible por barreras tecnológicas."
        ],
        "puntosClave": [
            "Insuficiencia fisiológica del principio 'ver y evitar' frente a altas velocidades de cierre y visibilidad parcial.",
            "Convivencia no segregada entre tráfico comercial controlado y vuelos visuales sin radio ni transpondedor.",
            "Incapacidad de los radares primarios de la época para distinguir aeronaves ligeras entre retornos de nubes.",
            "Creación del espacio aéreo Clase B con separación positiva obligatoria y transpondedores con codificación de altura."
        ],
        "pregunta": "¿Depende la prevención de atropellos o colisiones en su planta de la vista humana en lugar de segregación física y sensores?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-70/15, Allegheny Airlines DC-9 and Piper PA-28 Mid-Air Collision, Fairland, IN)"
    },
    {
        "id": "2027-253",
        "fecha": "10 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-10",
        "expediente": "#253 (2027)",
        "carpeta": "1976-09-10-colision-aerea-zagreb-sobrecarga-atc-idioma-radio",
        "titular": "SOBRECARGA E IDIOMA: LA COLISIÓN AÉREA DE ZAGREB",
        "palabraResaltada": "IDIOMA",
        "subtitulo": "Choque a 33.000 pies entre Trident británico y DC-9 yugoslavo (176 muertos) por saturación de radar y cambio de idioma en radio.",
        "etiquetaImagen": "COMUNICACIONES CRÍTICAS · CARGA DE TRABAJO",
        "tipoRiesgo": "Fatiga en Salas de Control, Sobrecarga Cognitiva y Estandarización de Comunicaciones",
        "parrafos": [
            "El 10 de septiembre de 1976, sobre Vrbovec cerca de Zagreb, Yugoslavia, un Trident de British Airways y un DC-9 de Inex-Adria colisionaron en vuelo a 33.000 pies y 800 km/h, provocando la muerte inmediata de las 176 personas a bordo de ambas aeronaves.",
            "El centro de control sufría crónica falta de personal y radar mal calibrado. Un controlador de 28 años, solo frente a 11 aeronaves tras tres turnos seguidos de 12 horas, autorizó el cruce al mismo nivel. Al notar el peligro 42 segundos antes, dio la orden evasiva en serbocroata en lugar de inglés, impidiendo que la tripulación británica comprendiera la alerta.",
            "La tragedia impuso la estandarización estricta del idioma común en frecuencias internacionales, límites estrictos de dotación y descanso en salas de control de tráfico y el desarrollo de alertas automáticas de conflicto a corto plazo en pantallas de radar."
        ],
        "puntosClave": [
            "Sobrecarga extrema de un solo operador gestionando once aeronaves tras tres turnos consecutivos de doce horas.",
            "Cambio de idioma operacional en momento de crisis que anuló la conciencia situacional compartida en la frecuencia.",
            "Operación con equipamiento de radar en calibración deficiente sin etiquetado confiable de altitudes automáticas.",
            "Imposición de fraseología estandarizada internacional, descansos mandatorios y alertas automáticas de conflicto."
        ],
        "pregunta": "¿Están limitadas las cargas de trabajo y estandarizadas las comunicaciones en sus salas de control para evitar errores bajo estrés?",
        "fuente": "UK Accidents Investigation Branch & Yugoslav Federal Civil Aviation Administration (Zagreb Mid-Air Collision Report 5/77)"
    },
    {
        "id": "2027-254",
        "fecha": "11 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-11",
        "expediente": "#254 (2027)",
        "carpeta": "2012-09-11-incendio-fabrica-textil-ali-enterprises-karachi-auditoria",
        "titular": "REJAS Y AUDITORÍAS DE PAPEL: ALI ENTERPRISES EN KARACHI",
        "palabraResaltada": "AUDITORÍAS",
        "subtitulo": "Incendio en planta textil con puertas cerradas con candado y ventanas enrejadas (260 muertos) semanas después de certificarse SA8000.",
        "etiquetaImagen": "SEGURIDAD INDUSTRIAL · AUDITORÍAS EN TERRENO",
        "tipoRiesgo": "Seguridad contra Incendios, Vías de Escape y Falsas Certificaciones de Cumplimiento",
        "parrafos": [
            "El 11 de septiembre de 2012, en Karachi, Pakistán, un incendio voraz se desató en la planta baja de la fábrica textil Ali Enterprises cuando más de 600 trabajadores laboraban rodeados de telas y químicos sin compartimentación cortafuegos ni sistemas de rociadores.",
            "Los dueños habían cerrado con candados las salidas de emergencia y soldado rejas metálicas inviolables en todas las ventanas para evitar robos. Al bloquearse la única salida abierta, 260 operarios murieron calcinados o asfixiados en una trampa mortal.",
            "Tres semanas antes, la fábrica había obtenido la certificación internacional SA8000 mediante una auditoría externa fraudulenta de papel. La tragedia obligó a reformar las inspecciones en cadenas globales de suministro exigiendo auditorías independientes presenciales de ingeniería contra incendios."
        ],
        "puntosClave": [
            "Bloqueo deliberado de puertas de emergencia con candados y colocación de rejas soldadas en ventanas de evacuación.",
            "Alta carga de fuego textil y química sin compartimentación cortafuegos, alarmas operativas ni rociadores automáticos.",
            "Fracaso ético y técnico de auditorías de cumplimiento de papel que emitieron certificados sin verificar la realidad física.",
            "Necesidad de inspecciones presenciales independientes con poder real de paralización ante deficiencias críticas de escape."
        ],
        "pregunta": "¿Verifican sus auditorías HSE la condición real de puertas, rutas y sistemas en planta o se limitan a revisar certificados en papel?",
        "fuente": "International Labour Organization (ILO) & Forensic Architecture / ECCHR Technical Dossier on the Ali Enterprises Factory Fire"
    },
    {
        "id": "2027-255",
        "fecha": "12 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-12",
        "expediente": "#255 (2027)",
        "carpeta": "2008-09-12-colision-ferroviaria-chatsworth-metrolink-distraccion-ptc",
        "titular": "VEINTIDÓS SEGUNDOS AL CELULAR: LA COLISIÓN DE CHATSWORTH",
        "palabraResaltada": "CELULAR",
        "subtitulo": "Choque frontal de tren suburbano Metrolink con tren de carga por mensajes de texto del maquinista (25 muertos): mandato legal del PTC.",
        "etiquetaImagen": "TRANSPORTE FERROVIARIO · DISTRACCIÓN Y SISTEMA PTC",
        "tipoRiesgo": "Distracción por Dispositivos Móviles y Sistemas de Control Positivo de Trenes",
        "parrafos": [
            "El 12 de septiembre de 2008, en Chatsworth, California, el tren de cercanías Metrolink 111 colisionó de frente contra un tren de carga de Union Pacific en vía única, empotrando la locomotora dentro del primer coche de pasajeros con 25 fallecidos y 135 heridos graves.",
            "Los registros telefónicos obtenidos por la NTSB probaron que el maquinista intercambió 45 mensajes de texto durante su turno, enviando el último 22 segundos antes del impacto. Absorbido por la pantalla, ignoró una señal roja absoluta y ni siquiera llegó a accionar los frenos de emergencia.",
            "Un mes después, el Congreso aprobó la Ley de Mejora de la Seguridad Ferroviaria de 2008, prohibiendo terminantemente teléfonos personales en cabinas e imponiendo la instalación federal obligatoria del Control Positivo de Trenes (PTC) para frenar automáticamente convoyes ante error humano."
        ],
        "puntosClave": [
            "Distracción cognitiva severa del operador por envío reiterado de mensajes de texto en celular personal durante la marcha.",
            "Rebase inadvertido de una señal luminosa roja de parada absoluta en tramo de vía única sin frenado automático.",
            "Insuficiencia de depender únicamente de la disciplina individual sin barreras tecnológicas de ingeniería embarcada.",
            "Mandato legal federal para desplegar el Control Positivo de Trenes (PTC) y prohibición absoluta de celulares en cabina."
        ],
        "pregunta": "¿Cuenta su operación con prohibición estricta de teléfonos personales en conducción y barreras tecnológicas contra distracciones?",
        "fuente": "National Transportation Safety Board (NTSB/RAR-10/01, Collision of Metrolink Train 111 with Union Pacific Freight Train, Chatsworth, CA)"
    },
    {
        "id": "2027-256",
        "fecha": "13 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-13",
        "expediente": "#256 (2027)",
        "carpeta": "1987-09-13-accidente-radiologico-goiania-cesio-137-fuente-huerfana",
        "titular": "EL POLVO AZUL MORTAL: EL ACCIDENTE DE GOIÂNIA",
        "palabraResaltada": "POLVO",
        "subtitulo": "Abandono de fuente médica de Cesio-137 en clínica clausurada, desguace por chatarreros y contaminación radiológica Nivel 5 INES.",
        "etiquetaImagen": "SEGURIDAD RADIOLÓGICA · FUENTES HUÉRFANAS",
        "tipoRiesgo": "Control de Inventario Radiactivo, Clausura de Instalaciones y Gestión de Residuos",
        "parrafos": [
            "El 13 de septiembre de 1987, en Goiânia, Brasil, comenzó uno de los peores accidentes radiológicos civiles de la historia cuando dos recolectores de chatarra sustrajeron un cabezal de teleterapia abandonado negligentemente en una clínica demolida sin control regulatorio.",
            "Un chatarrero perforó la cápsula sellada y halló un polvo azul fosforescente de cloruro de cesio-137 que repartió entre familiares y amigos maravillados por su brillo. Cuatro personas murieron por irradiación aguda, 249 sufrieron contaminación grave y 112.000 ciudadanos debieron ser monitoreados.",
            "Clasificado Nivel 5 INES, el desastre revolucionó las normas del OIEA sobre fuentes huérfanas: impuso trazabilidad nacional inviolable de cuna a tumba, prohibió sales radiactivas solubles en equipos médicos y creó el símbolo internacional de alerta radiológica intuitivo."
        ],
        "puntosClave": [
            "Abandono negligente de un equipo de radioterapia activo sin notificación a la autoridad nuclear ni desmantelamiento.",
            "Ruptura física de la cápsula de plomo y dispersión de cloruro de cesio-137 altamente soluble en áreas residenciales.",
            "Falta de señalización comprensible para población sin formación técnica sobre el peligro invisible de la radiación ionizante.",
            "Implementación mundial de registros regulatorios de cuna a tumba y fuentes cerámicas insolubles de alta seguridad."
        ],
        "pregunta": "¿Dispone su empresa de un inventario auditable de cuna a tumba para fuentes radiactivas o químicos de alta peligrosidad en desuso?",
        "fuente": "International Atomic Energy Agency (IAEA Report STI/PUB/815, The Radiological Accident in Goiânia)"
    },
    {
        "id": "2027-257",
        "fecha": "14 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-14",
        "expediente": "#257 (2027)",
        "carpeta": "2008-09-14-vuelo-aeroflot-821-horizonte-artificial-fatiga-perm",
        "titular": "HORIZONTE INVERTIDO: EL VUELO AEROFLOT 821 EN PERM",
        "palabraResaltada": "HORIZONTE",
        "subtitulo": "Desorientación espacial por diferencia de horizonte artificial occidental vs ruso, fatiga y alcohol en cabina con 88 fallecidos.",
        "etiquetaImagen": "ERGONOMÍA INSTRUMENTAL · APTITUD PARA EL SERVICIO",
        "tipoRiesgo": "Transición Tecnológica de Instrumentos, Fatiga Severa y Política de Alcohol Cero",
        "parrafos": [
            "El 14 de septiembre de 2008, el vuelo 821 de Aeroflot-Nord, un Boeing 737-500 con 88 personas aproximando de noche bajo nubes a Perm, Rusia, se desvió erráticamente, volcó boca abajo y se estrelló contra las vías del Transiberiano sin sobrevivientes.",
            "Los pilotos provenían de aviones soviéticos cuyo horizonte artificial inclinaba la silueta del avión sobre un horizonte fijo, opuesto al diseño occidental del 737. Bajo estrés nocturno, empuje asimétrico, fatiga severa y presencia forense de alcohol en el capitán, este aplicó comando inverso invirtiendo el avión.",
            "El informe del MAK evidenció una transición de entrenamiento acelerada y fallas de control médico. Impulsó programas estrictos de simulación ante cambios de filosofía instrumental, alcoholemia aleatoria obligatoria con tolerancia cero y reformas en CRM."
        ],
        "puntosClave": [
            "Confusión cognitiva bajo estrés por filosofías opuestas de representación del horizonte artificial (ruso vs occidental).",
            "Presencia de alcohol etílico en sangre del comandante combinada con deuda acumulada de sueño y turnos abusivos.",
            "Capacitación insuficiente en transición de flota y ausencia de intervención correctiva del primer oficial (CRM).",
            "Imposición de pruebas toxicológicas previas al servicio con tolerancia cero y evaluación rigurosa de compatibilidad instrumental."
        ],
        "pregunta": "¿Entrena a sus operadores en profundidad cuando introduce paneles o maquinaria con interfaces de control distintas a las habituales?",
        "fuente": "Interstate Aviation Committee (MAK Final Accident Investigation Report, Boeing 737-505 VP-BKO, Perm)"
    },
    {
        "id": "2027-258",
        "fecha": "15 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-15",
        "expediente": "#258 (2027)",
        "carpeta": "2001-09-15-colapso-calzada-queen-isabella-texas-impacto-barcaza",
        "titular": "ABISMO EN LA OSCURIDAD: LA CALZADA QUEEN ISABELLA",
        "palabraResaltada": "ABISMO",
        "subtitulo": "Impacto nocturno de barcazas contra pilar sin defensas derriba tres tramos del viaducto en Texas y apaga la luz: 8 automovilistas muertos.",
        "etiquetaImagen": "INFRAESTRUCTURA VIAL · PROTECCIÓN Y ALERTA",
        "tipoRiesgo": "Impacto de Embarcaciones, Detección de Colapso y Cierre Automático de Tráfico",
        "parrafos": [
            "El 15 de septiembre de 2001, a las 2 de la madrugada en Texas, un convoy de cuatro barcazas empujadas por un remolcador perdió el rumbo y chocó contra un pilar no protegido del puente Queen Isabella Causeway, derrumbando 70 metros de calzada hacia la Laguna Madre.",
            "Al colapsar las vigas se cortó el alumbrado eléctrico del puente, ocultando el abismo en oscuridad total. Sin sensores ni semáforos de emergencia, diez vehículos cayeron al vacío antes de que otros conductores bloquearan el paso, cobrando la vida de 8 personas.",
            "La reconstrucción del viaducto estableció un nuevo estándar de seguridad: se instalaron sensores de fibra óptica en juntas estructurales vinculados a barreras y semáforos de cierre instantáneo, además de sistemas de pilotes defensivos independientes alrededor de los pilares."
        ],
        "puntosClave": [
            "Ausencia de defensas mecánicas independientes alrededor de pilares adyacentes a un canal de navegación comercial.",
            "Pérdida simultánea del alumbrado público tras el colapso que ocultó el vacío a los conductores nocturnos.",
            "Inexistencia de un sistema automático de detección de continuidad estructural para detener el tráfico vehicular.",
            "Instalación de sensores de fibra óptica en tableros conectados a barreras automáticas de cierre vial instantáneo."
        ],
        "pregunta": "¿Cuentan sus estructuras críticas con sistemas automáticos de alerta que detengan el ingreso de personas si ocurre una falla mayor?",
        "fuente": "U.S. Coast Guard & National Transportation Safety Board (Marine Accident Brief, Queen Isabella Causeway Collapse, TX)"
    },
    {
        "id": "2027-259",
        "fecha": "16 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-16",
        "expediente": "#259 (2027)",
        "carpeta": "2007-09-16-vuelo-one-two-go-269-cizalladura-fatiga-phuket",
        "titular": "MOTORES EN RALENTÍ: EL VUELO ONE-TWO-GO 269",
        "palabraResaltada": "RALENTÍ",
        "subtitulo": "Aproximación frustrada en cizalladura sin activar potencia TOGA por fatiga crónica y registros falsificados en Phuket con 90 muertos.",
        "etiquetaImagen": "GESTIÓN DE SEGURIDAD · FATIGA Y SIMULACIÓN",
        "tipoRiesgo": "Límites de Fatiga, Falsificación de Registros y Procedimientos de Escape",
        "parrafos": [
            "El 16 de septiembre de 2007, el vuelo 269 de One-Two-GO, un MD-82 con 130 ocupantes aproximando a Phuket en plena tormenta monzónica, encontró cizalladura severa de viento sobre la pista. Al intentar frustrar el aterrizaje, nadie activó el empuje máximo TOGA y los motores cayeron a ralentí.",
            "Sin sustentación ni potencia para trepar, el avión se desplomó contra un terraplén lateral y estalló en llamas, matando a 90 personas. La investigación descubrió un colapso total de CRM, violaciones sistemáticas de límites legales de fatiga del capitán y falsificación de pruebas de simulador.",
            "El siniestro provocó la prohibición de la aerolínea en el espacio aéreo europeo y endureció las auditorías estatales sobre operadores de bajo costo, demostrando que recortar entrenamiento y ocultar fatiga destruye la respuesta humana en emergencias."
        ],
        "puntosClave": [
            "Omisión crítica de activar empuje máximo (TOGA) durante una maniobra de aproximación frustrada bajo cizalladura.",
            "Acumulación ilegal de horas de vuelo que llevó a la tripulación a un estado de fatiga crónica y bloqueo cognitivo.",
            "Falsificación sistemática de registros de horas de servicio y certificaciones de entrenamiento en simulador.",
            "Refuerzo internacional de auditorías operacionales independientes y vigilancia real sobre cumplimiento de descansos."
        ],
        "pregunta": "¿Audita su organización el cumplimiento real de los tiempos de descanso y la autenticidad de las capacitaciones críticas?",
        "fuente": "Aircraft Accident Investigation Committee of Thailand (AAIC Final Report, One-Two-GO Airlines Flight OG269, HS-OMG)"
    },
    {
        "id": "2027-260",
        "fecha": "17 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-17",
        "expediente": "#260 (2027)",
        "carpeta": "1949-09-17-incendio-buque-ss-noronic-toronto-madera-rociadores",
        "titular": "BARNIZ Y MANGUERAS SECAS: EL INCENDIO DEL SS NORONIC",
        "palabraResaltada": "MANGUERAS",
        "subtitulo": "Fuego nocturno en vapor revestido de madera barnizada en Toronto con bombas apagadas y demora de alarma: 119 fallecidos.",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · PROTECCIÓN CONTRA INCENDIOS",
        "tipoRiesgo": "Carga Combustible Interior, Redes Hídricas Presurizadas y Alarma Temprana",
        "parrafos": [
            "El 17 de septiembre de 1949, el buque de pasajeros SS Noronic descansaba amarrado en Toronto con 695 personas a bordo cuando un incendio estalló en un armario de ropa blanca a las 2:30 de la madrugada. La guardia nocturna tardó en dar la alarma general intentando apagarlo en silencio.",
            "Al abrir las bocas de incendio del pasillo no salió agua porque las bombas estaban apagadas. En menos de ocho minutos, los pasillos revestidos en madera de pino barnizada ardieron como antorchas atrapando a los pasajeros en sus camarotes con un saldo de 119 fallecidos.",
            "La investigación judicial revolucionó las normas marítimas de Norteamérica y el convenio SOLAS: prohibió estructuras combustibles de madera en barcos de pasaje, exigió rociadores automáticos presurizados incluso en puerto y estableció simulacros obligatorios de evacuación."
        ],
        "puntosClave": [
            "Revestimientos interiores masivos de madera barnizada con altísima velocidad de propagación de llama.",
            "Red contra incendios despresurizada durante el atraque nocturno en puerto dejando inútiles las mangueras.",
            "Retraso fatal en activar la alarma general y solicitar apoyo externo de bomberos por intento fallido de control interno.",
            "Imposición legal de materiales incombustibles, rociadores automáticos siempre presurizados y guardia entrenada."
        ],
        "pregunta": "¿Permanecen presurizados y operativos al 100% sus sistemas contra incendios durante paradas nocturnas o fines de semana?",
        "fuente": "Canada Department of Transport (Report of Court of Investigation into the Burning of S.S. Noronic, Justice R.L. Kellock)"
    },
    {
        "id": "2027-261",
        "fecha": "18 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-18",
        "expediente": "#261 (2027)",
        "carpeta": "1980-09-18-explosion-silo-misil-titan-ii-damascus-llave-inglesa",
        "titular": "LA LLAVE QUE PERFORÓ EL SILO: DAMASCUS TITAN II",
        "palabraResaltada": "LLAVE",
        "subtitulo": "Caída de un dado metálico de 3,6 kg desde 24 metros perforó el tanque de hidracina de un misil Titán II y detonó el silo en Arkansas.",
        "etiquetaImagen": "TRABAJO EN ALTURA · CONTROL DE HERRAMIENTAS",
        "tipoRiesgo": "Prevención de Caída de Objetos (DROPS), Sustitución de Herramientas y Gases Hipergólicos",
        "parrafos": [
            "El 18 de septiembre de 1980, en el silo subterráneo 374-7 cerca de Damascus, Arkansas, un técnico de mantenimiento llevó una llave de trinquete con dado pesado de 3,6 kg en lugar de la llave de torque especificada por el manual para revisar un misil balístico Titán II.",
            "Sin sujeción anticaída, el dado se desprendió y cayó 24 metros hacia el fondo del silo, rebotó y perforó el fino tanque de aluminio de combustible líquido Aerozine-50. La fuga liberó una nube explosiva que horas después detonó el complejo matando a un técnico, hiriendo a 21 y eyectando la ojiva nuclear.",
            "Los seguros evitaron una detonación atómica. El incidente se convirtió en la referencia absoluta sobre control de herramientas en altura (DROPS), imponiendo eslingas de retención, rodapiés y prohibiendo sustituir herramientas especificadas por conveniencia."
        ],
        "puntosClave": [
            "Desviación del procedimiento al emplear una llave convencional en lugar de la herramienta de torque homologada.",
            "Ausencia de cordones de sujeción (lanyards) y rodapiés en plataformas elevadas sobre equipos presurizados críticos.",
            "Energía cinética destructiva de un objeto de 3,6 kg cayendo 24 metros capaz de perforar recipientes metálicos.",
            "Institucionalización de programas DROPS de prevención de caída de objetos y disciplina estricta de herramental."
        ],
        "pregunta": "¿Exigen sus permisos de trabajo en altura el amarre obligatorio de herramientas cuando se trabaja sobre equipos presurizados?",
        "fuente": "U.S. Air Force Accident Investigation Board & Sandia National Laboratories (Titan II Missile Accident Report, Damascus, AR)"
    },
    {
        "id": "2027-262",
        "fecha": "19 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-19",
        "expediente": "#262 (2027)",
        "carpeta": "1985-09-19-terremoto-ciudad-de-mexico-resonancia-suelo-ductilidad",
        "titular": "RESONANCIA EN EL LAGO: EL TERREMOTO DE MÉXICO 1985",
        "palabraResaltada": "RESONANCIA",
        "subtitulo": "Amplificación de ondas en suelo lacustre colapsó cientos de edificios de 6 a 15 pisos: microzonificación sísmica y alerta temprana.",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · MICROZONIFICACIÓN GEOTÉCNICA",
        "tipoRiesgo": "Resonancia Suelo-Estructura, Ductilidad de Columnas y Protección Civil",
        "parrafos": [
            "El 19 de septiembre de 1985, un terremoto de magnitud 8,1 con epicentro a 350 kilómetros en Michoacán sacudió la Ciudad de México. Al entrar en los sedimentos blandos del antiguo lago de Texcoco, las ondas de período largo se amplificaron hasta cinco veces durante casi dos minutos.",
            "La frecuencia del suelo entró en resonancia con edificios de 6 a 15 pisos. Cientos de hospitales, hoteles y talleres textiles sobrecargados clandestinamente colapsaron en modalidad de panqueque por falta de ductilidad en columnas y golpeteo entre inmuebles, dejando más de 10.000 víctimas.",
            "La catástrofe transformó la ingeniería sísmica latinoamericana: impulsó el código de 1987 con microzonificación geotécnica estricta, creó el Sistema Nacional de Protección Civil y originó el Sistema de Alerta Sísmica Mexicano, pionero mundial en aviso temprano público."
        ],
        "puntosClave": [
            "Amplificación sísmica severa y resonancia armónica entre sedimentos lacustres blandos y edificios de mediana altura.",
            "Sobrecarga estructural clandestina de maquinaria industrial en pisos superiores no diseñados para ese peso.",
            "Fallas de confinamiento de acero en columnas cortas y golpeteo por falta de junta sísmica entre edificaciones.",
            "Creación de códigos con microzonificación geotécnica obligatoria y sistemas públicos de alerta sísmica temprana."
        ],
        "pregunta": "¿Se controla estrictamente el peso de maquinaria y acopios en entrepisos industriales para no exceder la carga de diseño sísmico?",
        "fuente": "Instituto de Ingeniería de la UNAM & CENAPRED (Evaluación Estructural y Geotécnica del Sismo del 19 de Septiembre de 1985)"
    },
    {
        "id": "2027-263",
        "fecha": "20 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-20",
        "expediente": "#263 (2027)",
        "carpeta": "1989-09-20-vuelo-usair-5050-compensador-timon-despegue-laguardia",
        "titular": "EL COMPENSADOR TORCIDO: EL VUELO USAIR 5050",
        "palabraResaltada": "COMPENSADOR",
        "subtitulo": "Perilla de compensador de timón desajustada inadvertidamente y despegue abortado tras V1 en pista mojada de LaGuardia.",
        "etiquetaImagen": "DISEÑO DE CONTROLES · LISTAS DE VERIFICACIÓN",
        "tipoRiesgo": "Accionamiento Involuntario de Mandos, Decisión V1 y Zonas de Frenado EMAS",
        "parrafos": [
            "El 20 de septiembre de 1989, bajo lluvia nocturna en el Aeropuerto LaGuardia de Nueva York, el Boeing 737-400 del vuelo 5050 de USAir se desvió violentamente a la izquierda durante su carrera de despegue. El capitán abortó la maniobra después de superar la velocidad de decisión V1.",
            "Sin distancia suficiente sobre el asfalto mojado, el avión rebasó la pista sobre pilotes, se partió en tres y cayó a las aguas de la bahía de Bowery con 2 fallecidos. La NTSB determinó que la perilla del compensador de timón había sido girada accidentalmente al tope izquierdo sin ser detectada en la lista de chequeo.",
            "El siniestro llevó a Boeing a instalar guardas protectoras alrededor de la perilla para impedir roces accidentales, reforzó la doctrina inviolable de no abortar después de V1 e impulsó la instalación de lechos de concreto celular EMAS al final de pistas cortas."
        ],
        "puntosClave": [
            "Accionamiento involuntario de un control crítico de cabina desprovisto de guarda física contra roces accidentales.",
            "Ejecución apresurada de la lista de chequeo previa al despegue omitiendo verificar el cero del compensador.",
            "Decisión de abortar el despegue por encima de la velocidad crítica V1 en pista contaminada con agua.",
            "Rediseño ergonómico con protecciones físicas en controles críticos y despliegue de sistemas de frenado EMAS."
        ],
        "pregunta": "¿Disponen los botones e interruptores críticos de sus tableros de guardas mecánicas que eviten accionamientos por roce accidental?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-90/03, USAir Flight 5050 Boeing 737-400 Runway Overrun, LaGuardia Airport)"
    },
    {
        "id": "2027-264",
        "fecha": "21 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-21",
        "expediente": "#264 (2027)",
        "carpeta": "1921-09-21-explosion-planta-quimica-oppau-basf-nitrato-amonio",
        "titular": "VEINTE MIL VOLADURAS DE MÁS: LA EXPLOSIÓN DE OPPAU",
        "palabraResaltada": "VOLADURAS",
        "subtitulo": "Detonación masiva de 4.500 toneladas de fertilizante de nitrato de amonio en BASF Alemania con 561 muertos por cambio de proceso.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · GESTIÓN DEL CAMBIO QUÍMICO",
        "tipoRiesgo": "Normalización de la Desviación, Sensibilidad Detonante y Nitrato de Amonio",
        "parrafos": [
            "El 21 de septiembre de 1921, en la planta química BASF de Oppau, Alemania, dos detonaciones apocalípticas en el silo 110 pulverizaron 4.500 toneladas de fertilizante de sulfato y nitrato de amonio, abriendo un cráter de 125 metros, arrasando el pueblo vecino y matando a 561 personas.",
            "Durante años los obreros habían usado pequeñas cargas de pólvora negra más de 20.000 veces para romper el fertilizante apelmazado. Sin embargo, un reciente cambio en el proceso de secado disminuyó la humedad e incrementó drásticamente la porosidad y sensibilidad detonante de la sal.",
            "La carga rutinaria detonó en masa toda la montaña del silo. Oppau prohibió para siempre el uso de explosivos en fertilizantes nitrogenados, instauró pruebas de sensibilidad ante cambios químicos y demostró que repetir 20.000 veces un atajo inseguro jamás prueba que sea seguro."
        ],
        "puntosClave": [
            "Normalización extrema de una práctica temeraria: usar explosivos para disgregar fertilizantes con nitrato de amonio.",
            "Falla absoluta de Gestión del Cambio (MOC) al alterar el proceso de secado y la densidad del producto sin reevaluar riesgo.",
            "Segregación interna de composiciones que generó bolsas ricas en nitrato de amonio sensibles a la onda de choque.",
            "Principio innegociable de PSM: la ausencia histórica de accidentes no garantiza la seguridad de un procedimiento riesgoso."
        ],
        "pregunta": "¿Se mantiene en su planta alguna práctica riesgosa solo porque 'siempre se ha hecho así y nunca pasó nada'?",
        "fuente": "German Parliamentary Inquiry Committee & IChemE Process Safety Heritage (The 1921 Oppau BASF Explosion Report)"
    },
    {
        "id": "2027-265",
        "fecha": "22 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-22",
        "expediente": "#265 (2027)",
        "carpeta": "1993-09-22-descarrilamiento-sunset-limited-big-bayou-canot-alabama",
        "titular": "SEÑAL VERDE SOBRE EL RÍO ROTO: BIG BAYOU CANOT",
        "palabraResaltada": "VERDE",
        "subtitulo": "Barcaza perdida en la niebla desplaza puente ferroviario sin romper el riel: tren Sunset Limited descarrila al agua con 47 muertos.",
        "etiquetaImagen": "INTERFAZ FLUVIAL-FERROVIARIA · DETECCIÓN ESTRUCTURAL",
        "tipoRiesgo": "Navegación Fluvial en Niebla, Protecciones de Puentes y Detección de Desplazamiento",
        "parrafos": [
            "El 22 de septiembre de 1993, cerca de Mobile, Alabama, una barcaza de carbón desorientada en densa niebla ingresó por error al canal no navegable de Big Bayou Canot e impactó un puente ferroviario de acero, desplazando el tablero casi un metro fuera de eje.",
            "Como los rieles se doblaron sin fracturarse, el circuito eléctrico de detección de vía permaneció intacto enviando luz verde al tren de pasajeros Sunset Limited que llegó ocho minutos después a 110 km/h, precipitándose al pantano en llamas con 47 fallecidos.",
            "El piloto carecía de licencia de radar, cartas actualizadas y brújula funcional. La catástrofe impuso equipos GPS y certificación de radar obligatoria en remolcadores fluviales, así como sensores de desplazamiento estructural en puentes que cortan de inmediato la señal ferroviaria."
        ],
        "puntosClave": [
            "Navegación fluvial nocturna con niebla por un operador sin capacitación formal en radar ni cartas náuticas vigentes.",
            "Limitación técnica del circuito de vía convencional que mantuvo señal verde al doblarse el riel sin romperse.",
            "Ausencia de iluminación náutica y defensas mecánicas en los pilares del puente ferroviario sobre el afluente.",
            "Imposición de sensores de alineación de tablero en puentes ferroviarios y sistemas GPS obligatorios en barcazas."
        ],
        "pregunta": "¿Pueden fallar en modo peligroso los sensores de seguridad de su planta dando señal 'verde' ante una deformación grave?",
        "fuente": "National Transportation Safety Board (NTSB/RAR-94/01, Derailment of Amtrak Train No. 2 on CSX Bridge, Big Bayou Canot, AL)"
    },
    {
        "id": "2027-266",
        "fecha": "23 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-23",
        "expediente": "#266 (2027)",
        "carpeta": "2001-09-23-explosion-mina-brookwood-alabama-metano-derrumbe",
        "titular": "LA SEGUNDA EXPLOSIÓN: LA MINA BROOKWOOD N.º 5",
        "palabraResaltada": "SEGUNDA",
        "subtitulo": "Derrumbe libera metano y arco de batería provoca explosión primaria; 9 compañeros mueren en la segunda detonación al intentar rescatar.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · RESCATE EN ATMÓSFERA EXPLOSIVA",
        "tipoRiesgo": "Control de Metano, Polvo de Carbón y Protocolos de Rescate en Emergencias",
        "parrafos": [
            "El 23 de septiembre de 2001, a 650 metros de profundidad en la mina de carbón Brookwood No. 5 en Alabama, un derrumbe de techo liberó gas grisú y aplastó una batería eléctrica cuyo arco encendió una explosión primaria que hirió a cuatro mineros y destruyó los tabiques de ventilación.",
            "Al cortarse el flujo de aire fresco, las concentraciones de metano escalaron velozmente. Nueve compañeros corrieron heroicamente hacia el sector afectado para rescatar a sus colegas heridos sin equipos autónomos ni monitoreo de gas; 55 minutos después, una segunda explosión mató a los 13 mineros.",
            "La investigación de MSHA detectó fallas en control de techo e inertización insuficiente con polvo de caliza. El desastre consagró la regla dolorosa pero vital de nunca reingresar sin brigadas especializadas y monitoreo continuo tras una explosión inicial."
        ],
        "puntosClave": [
            "Colapso de techo en zona fracturada que liberó gas metano y dañó una batería generando la fuente de ignición.",
            "Destrucción de la ventilación que permitió una rápida acumulación secundaria de gas explosivo y polvo de carbón.",
            "Ingreso impulsivo sin autorización ni equipos de rescate a una atmósfera explosiva activa tras el primer siniestro.",
            "Refuerzo de la inertización con roca pulverizada, control geomecánico y disciplina estricta de evacuación inmediata."
        ],
        "pregunta": "¿Sabe su personal que ante una fuga o explosión primaria debe evacuar y esperar a la brigada equipada en lugar de improvisar rescates?",
        "fuente": "U.S. Mine Safety and Health Administration (MSHA Report of Investigation, Fatal Underground Coal Mine Explosions, Jim Walter Resources No. 5)"
    },
    {
        "id": "2027-267",
        "fecha": "24 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-24",
        "expediente": "#267 (2027)",
        "carpeta": "2015-09-24-estampida-mina-la-meca-gestion-multitudes-flujos",
        "titular": "OLAS DE PRESIÓN HUMANA: LA ESTAMPIDA DE MINA",
        "palabraResaltada": "PRESIÓN",
        "subtitulo": "Choque frontal de flujos peatonales bidireccionales en calle vallada sin escapes laterales: asfixia compresiva con más de 2.200 fallecidos.",
        "etiquetaImagen": "INGENIERÍA DE MULTITUDES · FLUJO PEATONAL",
        "tipoRiesgo": "Gestión de Eventos Masivos, Densidad Crítica y Vías de Alivio de Presión",
        "parrafos": [
            "El 24 de septiembre de 2015, durante el Hach en el valle de Mina cerca de La Meca bajo más de 45 grados de calor, dos columnas masivas de peregrinos que marchaban en sentidos opuestos chocaron frontalmente en la intersección de las calles 204 y 223, flanqueadas por cercas cerradas sin escapes.",
            "La densidad humana superó rápidamente las siete personas por metro cuadrado, generando ondas mecánicas de presión superiores a 4.000 newtons que impidieron respirar incluso a personas de pie. Más de 2.200 peregrinos murieron por asfixia compresiva en cuestión de minutos.",
            "Los estudios de ingeniería de multitudes señalaron el desvío de flujos bidireccionales hacia una misma vía y la falta de salidas de alivio. La catástrofe consagró los circuitos estrictamente unidireccionales, monitoreo algorítmico de densidad y vallas frangibles de escape lateral."
        ],
        "puntosClave": [
            "Convergencia frontal de flujos peatonales masivos en direcciones opuestas dentro de un pasillo confinado.",
            "Superación del umbral físico crítico de densidad (>7 personas/m²) desatando turbulencia y asfixia compresiva.",
            "Ausencia de salidas laterales de alivio de presión y falta de control de ingreso aguas arriba ante saturación.",
            "Diseño obligatorio de flujos unidireccionales, cámaras de conteo de densidad en tiempo real y cercos frangibles."
        ],
        "pregunta": "¿Se diseñan los accesos y salidas de evacuación masiva en sus instalaciones con flujo unidireccional y sin cuellos de botella?",
        "fuente": "International Crowd Safety Research & Engineering Analysis (The 2015 Mina Crowd Crush Dynamics Study)"
    },
    {
        "id": "2027-268",
        "fecha": "25 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-25",
        "expediente": "#268 (2027)",
        "carpeta": "1978-09-25-colision-aerea-vuelo-psa-182-san-diego-espacio-aereo",
        "titular": "CAMUFLADO SOBRE LA CIUDAD: EL VUELO PSA 182",
        "palabraResaltada": "CAMUFLADO",
        "subtitulo": "Colisión visual entre Boeing 727 y Cessna 172 en cielo despejado sobre San Diego (144 muertos): segregación de espacio aéreo y TCAS.",
        "etiquetaImagen": "SEGREGACIÓN DE TRÁFICO · CONCIENCIA SITUACIONAL",
        "tipoRiesgo": "Limitaciones de Vigilancia Visual, Espacio Aéreo Terminal y Anticolisión TCAS",
        "parrafos": [
            "El 25 de septiembre de 1978, en una mañana de cielo despejado sobre San Diego, California, el Boeing 727 del vuelo 182 de Pacific Southwest Airlines recibió autorización para mantener separación visual propia respecto de un Cessna 172 en práctica instrumental que volaba debajo.",
            "Al camuflarse la avioneta blanca contra el mosaico urbano de techos y calles, los pilotos del Boeing la perdieron de vista asumiendo erróneamente haberla sobrepasado. El reactor descendió sobre el Cessna impactándolo a 2.600 pies y cayendo sobre el barrio North Park con 144 víctimas mortales.",
            "El siniestro demostró que incluso con visibilidad ilimitada, el ojo humano falla al separar tráfico heterogéneo. Impulsó la segregación obligatoria de espacio aéreo Clase B en aeropuertos principales y aceleró el desarrollo del sistema anticolisión a bordo TCAS."
        ],
        "puntosClave": [
            "Pérdida de contacto visual con una aeronave ligera camuflada sobre el contraste complejo de una zona urbana.",
            "Asunción errónea no confirmada por radio de haber superado el tráfico en conflicto en aproximación final.",
            "Desviación de rumbo de la aeronave ligera sin corrección oportuna del control aéreo en espacio no segregado.",
            "Implantación del espacio aéreo Clase B y desarrollo tecnológico del sistema anticolisión autónomo TCAS."
        ],
        "pregunta": "¿Se segregan físicamente los vehículos pesados de los livianos y peatones en sus patios en lugar de confiar solo en la atención visual?",
        "fuente": "National Transportation Safety Board (NTSB/AAR-79/05, Pacific Southwest Airlines Boeing 727 and Cessna 172 Collision, San Diego, CA)"
    },
    {
        "id": "2027-269",
        "fecha": "26 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-26",
        "expediente": "#269 (2027)",
        "carpeta": "2002-09-26-naufragio-ferri-mv-le-joola-senegal-sobrecarga-extrema",
        "titular": "EL TRIPLE DEL LÍMITE: EL NAUFRAGIO DEL MV LE JOOLA",
        "palabraResaltada": "TRIPLE",
        "subtitulo": "Vuelco en 5 minutos del ferri senegalés navegando con casi 2.000 personas sobre un aforo de 580: 1.863 muertos por sobrecarga.",
        "etiquetaImagen": "ESTABILIDAD NAVAL · CONTROL DE CARGA Y AFORO",
        "tipoRiesgo": "Sobrecarga Extrema, Pérdida de Estabilidad Transversal y Negligencia Administrativa",
        "parrafos": [
            "El 26 de septiembre de 2002, frente a Gambia, el transbordador estatal senegalés MV Le Joola, certificado para 580 pasajeros en aguas costeras calmas, zarpó hacia Dakar con cerca de 2.000 ocupantes —más del triple de su límite— y sin control de carga ni certificados vigentes.",
            "Sorprendido mar adentro por una tormenta tropical, la enorme masa humana en cubiertas altas elevó críticamente el centro de gravedad. Al escorar por una ráfaga, cientos de pasajeros corrieron hacia un costado provocando el vuelco total en menos de cinco minutos con 1.863 muertos y solo 64 sobrevivientes.",
            "Superando en víctimas al Titanic, la tragedia evidenció la ausencia de manifiestos de pasaje y la tolerancia estatal a la sobrecarga crónica, recordando que los límites físicos de estabilidad no admiten excepciones administrativas."
        ],
        "puntosClave": [
            "Sobrecarga extrema superior al 300% de la capacidad certificada que elevó críticamente el centro de gravedad.",
            "Operación mar adentro con un motor averiado y fuera de los límites geográficos y meteorológicos de diseño.",
            "Inexistencia de control de boletos, lista real de ocupantes y trincaje seguro de carga en bodega vehicular.",
            "Demora catastrófica en la alerta y activación de búsqueda y salvamento marítimo tras el vuelco fulminante."
        ],
        "pregunta": "¿Se respetan sin excepciones las capacidades máximas de carga y aforo en grúas, vehículos y plataformas de su empresa?",
        "fuente": "Republic of Senegal Technical Inquiry Commission & International Maritime Organization (MV Le Joola Capsizing Report)"
    },
    {
        "id": "2027-270",
        "fecha": "27 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-27",
        "expediente": "#270 (2027)",
        "carpeta": "2000-09-27-explosion-metano-mina-muchonggou-guizhou-china",
        "titular": "SENSORES DESCONECTADOS: LA EXPLOSIÓN DE MUCHONGGOU",
        "palabraResaltada": "SENSORES",
        "subtitulo": "Acumulación de metano con ventilación obstruida y arco en perforador eléctrico no protegido en mina de Guizhou con 159 muertos.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · ATMÓSFERAS EXPLOSIVAS",
        "tipoRiesgo": "Neutralización de Sensores de Gas, Ventilación Deficiente y Equipos ATEX",
        "parrafos": [
            "El 27 de septiembre de 2000, en la provincia de Guizhou, China, una explosión masiva de gas metano y polvo de carbón arrasó la mina subterránea Muchonggou durante el turno nocturno, destruyendo kilómetros de túneles y cobrando la vida de 159 mineros.",
            "La investigación gubernamental descubrió que la empresa mantuvo la extracción acelerada con la ventilación obstruida y los sensores de metano descalibrados o desconectados para evitar paradas de producción. Un cortocircuito en un cable de perforador no protegido contra explosión encendió el grisú y el polvo.",
            "La catástrofe transformó la normativa minera china: impuso monitoreo telemétrico de metano enlazado en tiempo real a autoridades externas, corte automático inviolable de energía al superar 1% de metano y equipos eléctricos certificados a prueba de explosión."
        ],
        "puntosClave": [
            "Desconexión y falta de calibración de sensores de metano para evitar interrupciones en las metas de producción.",
            "Operación en frentes gaseosos con caudal de ventilación forzada obstruido muy por debajo del estándar.",
            "Uso de cables y maquinaria eléctrica deteriorada sin certificación a prueba de explosión en atmósfera grisutosa.",
            "Imposición de telemetría externa inviolable y corte automático eléctrico al alcanzar 1% de concentración de metano."
        ],
        "pregunta": "¿Existe control estricto en su planta para impedir que alguien puentee o desactive alarmas de gas para no detener la producción?",
        "fuente": "State Administration of Coal Mine Safety of China (Investigation Report on the Muchonggou Coal Mine Gas Explosion, Guizhou)"
    },
    {
        "id": "2027-271",
        "fecha": "28 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-28",
        "expediente": "#271 (2027)",
        "carpeta": "1994-09-28-naufragio-ferri-ms-estonia-visera-proa-mar-baltico",
        "titular": "LA VISERA ARRANCADA: EL NAUFRAGIO DEL MS ESTONIA",
        "palabraResaltada": "VISERA",
        "subtitulo": "Falla por fatiga de cierres de visera de proa arrastró la rampa estanca e inundó el garaje Ro-Ro en el Báltico con 852 muertos.",
        "etiquetaImagen": "ARQUITECTURA NAVAL · BARRERAS INDEPENDIENTES",
        "tipoRiesgo": "Integridad de Cierres Ro-Ro, Efecto de Superficie Libre y Diseño Independiente",
        "parrafos": [
            "El 28 de septiembre de 1994, bajo olas de seis metros en el mar Báltico, los cerrojos hidráulicos subdimensionados de la visera de proa de 55 toneladas del transbordador MS Estonia cedieron por fatiga y oleaje. Al desprenderse, la visera arrancó la rampa estanca interior mecánicamente ligada a ella.",
            "Miles de toneladas de agua helada inundaron la cubierta diáfana de vehículos generando un feroz efecto de superficie libre. El buque escoró más de 40 grados en minutos impidiendo la evacuación y se hundió en menos de 35 minutos, cobrando 852 vidas de 989 ocupantes.",
            "El desastre originó el Acuerdo de Estocolmo y reformas clave al convenio SOLAS: exigió separación mecánica independiente entre visera y rampa estanca, cámaras y sensores de cierre en el puente y estrictos criterios de estabilidad con agua sobre cubierta."
        ],
        "puntosClave": [
            "Cierres de visera de proa subdimensionados frente a cargas dinámicas reales de oleaje y degradados por fatiga.",
            "Error fatal de modo común: vinculación mecánica que hizo que la caída de la visera abriera también la rampa interna.",
            "Efecto masivo de superficie libre en cubierta Ro-Ro sin mamparos que provocó escora irreversible en minutos.",
            "Enmiendas SOLAS y Acuerdo de Estocolmo imponiendo barreras físicas independientes y monitoreo CCTV en el puente."
        ],
        "pregunta": "¿Son verdaderamente independientes las barreras de seguridad de su proceso o la falla de la primera arrastra a la segunda?",
        "fuente": "Joint Accident Investigation Commission of Estonia, Finland and Sweden (JAIC Final Report on the Capsizing of MV Estonia)"
    },
    {
        "id": "2027-272",
        "fecha": "29 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-29",
        "expediente": "#272 (2027)",
        "carpeta": "2006-09-29-colision-aerea-vuelo-gol-1907-legacy-amazonas-transpondedor",
        "titular": "TRANSPONDEDOR EN SILENCIO: EL VUELO GOL 1907",
        "palabraResaltada": "SILENCIO",
        "subtitulo": "Colisión sobre el Amazonas entre Boeing 737-800 y Embraer Legacy (154 muertos) tras apagado inadvertido de transpondedor y falla ATC.",
        "etiquetaImagen": "MODELO DEL QUESO SUIZO · SISTEMAS ANTICOLISIÓN",
        "tipoRiesgo": "Desactivación Inadvertida de Salvaguardas, Traspaso de Control y Comunicaciones",
        "parrafos": [
            "El 29 de septiembre de 2006, a 37.000 pies sobre la Amazonía brasileña, un Boeing 737-800 del vuelo Gol 1907 con 154 personas y un jet ejecutivo Embraer Legacy 600 colisionaron frontalmente. El Boeing perdió media ala y cayó sin sobrevivientes, mientras el Legacy logró aterrizar de emergencia ileso.",
            "La investigación de CENIPA y NTSB mostró una alineación clásica de fallas del modelo del queso suizo: autorización incompleta de altitud, error en el traspaso entre controladores, pérdida de señal VHF y el apagado inadvertido del transpondedor del Legacy, que anuló simultáneamente el radar y el TCAS.",
            "La catástrofe aceleró la modernización del espacio aéreo sudamericano, exigió alertas visuales y acústicas prominentes en cabina cuando un transpondedor o TCAS pasa a modo espera y reforzó protocolos de pérdida de radio y traspaso entre sectores."
        ],
        "puntosClave": [
            "Apagado inadvertido del transpondedor durante manipulación de aviónica que anuló el sistema anticolisión TCAS.",
            "Autorización de altitud incompleta y fallo de confirmación en el traspaso de sector entre controladores aéreos.",
            "Ausencia de una alerta destacada en cabina que avisara a los pilotos que su protección anticolisión estaba inactiva.",
            "Rediseño de interfaces con advertencias prominentes de 'TCAS OFF' y mejora de cobertura radial en rutas remotas."
        ],
        "pregunta": "¿Emite su maquinaria una alarma visible e imposible de ignorar si una salvaguarda electrónica crítica queda desactivada?",
        "fuente": "CENIPA Brazil (Final Report A-00X/CENIPA/2008) & NTSB Technical Review on Gol Flight 1907 and Legacy 600 Collision"
    },
    {
        "id": "2027-273",
        "fecha": "30 SEPTIEMBRE",
        "fechaPublicacion": "2027-09-30",
        "expediente": "#273 (2027)",
        "carpeta": "1911-09-30-colapso-presa-austin-pensilvania-subpresion-cimentacion",
        "titular": "LA PRESA QUE YA HABÍA AVISADO: AUSTIN 1911",
        "palabraResaltada": "AVISADO",
        "subtitulo": "Colapso por deslizamiento basal y subpresión hidráulica de presa de hormigón sobre arenisca fracturada en Pensilvania con 78 muertos.",
        "etiquetaImagen": "INGENIERÍA HIDRÁULICA · SUBPRESIÓN Y CIMENTACIÓN",
        "tipoRiesgo": "Integridad de Presas de Gravedad, Recortes de Diseño y Señales Precursoras Ignoradas",
        "parrafos": [
            "El 30 de septiembre de 1911, la presa de hormigón de la papelera Bayless en Austin, Pensilvania, se quebró en siete bloques y colapsó repentinamente, lanzando una ola de 15 metros que destruyó los pueblos de Austin y Costello y cobró la vida de 78 personas.",
            "Para ahorrar costes, el propietario había rechazado excavar un anclaje profundo y drenajes sobre la arenisca fracturada. Un año antes, la presa ya se había agrietado y deslizado medio metro, pero la empresa volvió a llenar el embalse sin reparar la base hasta que la subpresión venció la fricción.",
            "La catástrofe llevó a Pensilvania a promulgar la primera ley estatal de licenciamiento y supervisión obligatoria de represas, consagró el cálculo mandatorio de la subpresión hidráulica en cimentaciones y prohibió operar estructuras tras fallas precursoras sin ingeniería forense."
        ],
        "puntosClave": [
            "Recorte presupuestario que eliminó la zanja de anclaje y los drenajes recomendados por el ingeniero proyectista.",
            "Ignorancia temeraria de una señal precursora grave: un deslizamiento previo de medio metro ocurrido un año antes.",
            "Falla por subpresión hidrostática infiltrada bajo estratos permeables de arenisca que redujo el peso estabilizador.",
            "Creación de legislación estatal de supervisión independiente de presas y cálculo obligatorio de subpresión basal."
        ],
        "pregunta": "¿Se paralizan de inmediato las operaciones en su planta cuando una estructura muestra grietas o desplazamientos precursores?",
        "fuente": "Pennsylvania Water Supply Commission & Engineering News Historical Forensics (The Failure of the Austin Dam, 1911)"
    }
]

# VALIDACIÓN ESTRICTA PRE-GENERACIÓN DE FECHAS EXACTAS (0 DESCALCES)
assert len(CASOS_SEPTIEMBRE) == 30, f"Se esperaban 30 casos, se encontraron {len(CASOS_SEPTIEMBRE)}"
for idx, c in enumerate(CASOS_SEPTIEMBRE, 1):
    expected_fp = f"2027-09-{idx:02d}"
    expected_ft = f"{idx:02d} SEPTIEMBRE"
    assert c["fechaPublicacion"] == expected_fp, f"Error fp en {c['id']}: {c['fechaPublicacion']} != {expected_fp}"
    assert c["fecha"] == expected_ft, f"Error fecha en {c['id']}: {c['fecha']} != {expected_ft}"
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-", c["carpeta"])
    assert m is not None, f"Slug inválido en {c['id']}: {c['carpeta']}"
    _, s_mes, s_dia = m.groups()
    assert s_mes == "09" and s_dia == f"{idx:02d}", f"DESCALCE EN {c['id']}: slug tiene {s_mes}-{s_dia} pero debe ser 09-{idx:02d}"

code_lines = [
    "# -*- coding: utf-8 -*-",
    '"""',
    "Generador Maestro Edición 2027 - MES DE SEPTIEMBRE COMPLETO (Casos #244 al #273)",
    "30 días consecutivos con curaduría técnica, fechas 100% exactas, portadas Pillow y síntesis Kokoro.",
    "CIERRE DEL TERCER TRIMESTRE Q3 (273 DÍAS ACUMULADOS DE 2027).",
    '"""',
    "",
    "import os",
    "import sys",
    "import json",
    "",
    f"SEPTIEMBRE_2027_DATA = {json.dumps(CASOS_SEPTIEMBRE, indent=4, ensure_ascii=False)}"
]

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(code_lines))

print(f"✓ Archivo {SCRIPT_PATH} creado y validado con 30 casos (0 descalces de fecha).")
