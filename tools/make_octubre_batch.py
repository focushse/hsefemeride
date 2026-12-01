# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_octubre.py
Genera la estructura de metadatos completa para los 31 días de Octubre 2027 (#274 al #304).
Incluye validación estricta de correspondencia exacta MM-DD entre slug, fecha y fechaPublicacion.
"""

import os
import re
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_octubre.py"

CASOS_OCTUBRE = [
    {
        "id": "2027-274",
        "fecha": "01 OCTUBRE",
        "fechaPublicacion": "2027-10-01",
        "expediente": "#274 (2027)",
        "carpeta": "2015-10-01-hundimiento-carguero-ss-el-faro-huracan-joaquin-bahamas",
        "titular": "RUMBO AL OJO DEL HURACÁN: EL HUNDIMIENTO DEL SS EL FARO",
        "palabraResaltada": "HURACÁN",
        "subtitulo": "Carguero estadounidense hundido en el huracán Joaquín por pronósticos desfasados, cultura jerárquica y botes abiertos (33 muertos).",
        "etiquetaImagen": "SEGURIDAD MARÍTIMA · METEOROLOGÍA Y BRM",
        "tipoRiesgo": "Gestión de Recursos de Puente (BRM), Datos Meteorológicos y Salvamento",
        "parrafos": [
            "El 1 de octubre de 2015, el portacontenedores estadounidense SS El Faro con 33 tripulantes se hundió frente a las Bahamas atrapado en el ojo del huracán Joaquín (Categoría 3) mientras navegaba de Jacksonville a Puerto Rico bajo presiones de horario.",
            "El registrador de viaje rescatado a 4.500 metros de profundidad reveló que el capitán empleó pronósticos con seis horas de atraso y desestimó sugerencias de sus oficiales para desviar la ruta. La inundación de bodegas y la escora detuvieron la turbina de vapor principal.",
            "Sin propulsión y con botes salvavidas abiertos obsoletos inútiles en el huracán, perecieron los 33 marinos. El desastre impuso botes cerrados de caída libre, boletines satelitales en tiempo real y entrenamiento asertivo de Gestión de Recursos de Puente."
        ],
        "puntosClave": [
            "Toma de decisiones basada en información meteorológica desactualizada hasta seis horas frente a un ciclón errático.",
            "Cultura jerárquica rígida en el puente que inhibió a los oficiales de desafiar la ruta directa hacia la tormenta.",
            "Inundación de bodegas por escotilla no supervisada y parada de la turbina por pérdida de succión de lubricación.",
            "Sustitución obligatoria de botes abiertos por botes cerrados de caída libre y refuerzo de Gestión de Recursos de Puente."
        ],
        "pregunta": "¿Cuenta su equipo con información de riesgo actualizada en tiempo real y plena libertad para cuestionar una ruta o maniobra peligrosa?",
        "fuente": "National Transportation Safety Board (NTSB/MAR-17/01, Sinking of US Cargo Vessel SS El Faro, Atlantic Ocean)"
    },
    {
        "id": "2027-275",
        "fecha": "02 OCTUBRE",
        "fechaPublicacion": "2027-10-02",
        "expediente": "#275 (2027)",
        "carpeta": "1996-10-02-vuelo-aeroperu-603-cinta-adhesiva-puertos-estaticos-lima",
        "titular": "CINTA SOBRE LOS SENSORES: EL VUELO AEROPERÚ 603",
        "palabraResaltada": "SENSORES",
        "subtitulo": "Cinta plateada olvidada sobre puertos estáticos tras lavado de fuselaje enloqueció los instrumentos de un Boeing 757 (70 muertos).",
        "etiquetaImagen": "MANTENIMIENTO · CONTROL DE ELEMENTOS TEMPORALES",
        "tipoRiesgo": "Integridad de Sensores Críticos, Inspección Pre-Operacional y Etiquetado",
        "parrafos": [
            "El 2 de octubre de 1996, el Boeing 757 del vuelo 603 de Aeroperú despegó de noche desde Lima hacia Santiago con 70 personas. Al instante fallaron altímetros y velocímetros, generando alarmas contradictorias de pérdida y exceso de velocidad sobre el mar en oscuridad total.",
            "Como el transpondedor transmitía la misma altitud errónea al radar de tierra, la tripulación descendió guiada a ciegas hasta rozar el océano y estrellarse sin sobrevivientes. La investigación descubrió cinta adhesiva plateada olvidada sobre los puertos estáticos tras el lavado del avión.",
            "Al mimetizarse la cinta con el aluminio y carecer de etiquetas colgantes rojas, pasó inadvertida en la inspección nocturna. El siniestro impuso cintas de alta visibilidad 'Remove Before Flight' y registros escritos obligatorios de instalación y retiro de protecciones."
        ],
        "puntosClave": [
            "Olvido de cinta adhesiva metálica sobre los puertos estáticos externos durante tareas de lavado y pulido del fuselaje.",
            "Ausencia de banderolas colgantes rojas de alta visibilidad y de bitácora escrita de protecciones temporales.",
            "Corrupción simultánea de altímetro, velocímetro y altitud enviada por transpondedor al radar del control aéreo.",
            "Protocolo mandatorio de verificación con iluminación dedicada y doble firma al liberar equipos tras mantenimiento."
        ],
        "pregunta": "¿Utiliza etiquetas de alta visibilidad y listas de control obligatorias cada vez que cubre sensores o válvulas durante una limpieza?",
        "fuente": "Dirección General de Transporte Aéreo del Perú & U.S. NTSB (Informe Final Accidente Boeing 757-23A, Aeroperú 603)"
    },
    {
        "id": "2027-276",
        "fecha": "03 OCTUBRE",
        "fechaPublicacion": "2027-10-03",
        "expediente": "#276 (2027)",
        "carpeta": "1962-10-03-explosion-caldera-edificio-new-york-telephone-manhattan",
        "titular": "PROYECTIL EN EL COMEDOR: LA CALDERA DE MANHATTAN",
        "palabraResaltada": "CALDERA",
        "subtitulo": "Explosión de caldera de vapor de 3 toneladas atraviesa dos muros e impacta el comedor laboral en Nueva York con 23 fallecidos.",
        "etiquetaImagen": "RECIPIENTES A PRESIÓN · SEGURIDAD EN CALDERAS",
        "tipoRiesgo": "Sistemas de Alivio de Presión, Corte por Bajo Nivel y Operación Certificada",
        "parrafos": [
            "El 3 de octubre de 1962, al mediodía en Manhattan, una caldera de vapor de calefacción de tres toneladas en el sótano del edificio New York Telephone estalló por sobrepresión y salió proyectada a través de dos muros hacia el comedor lleno de empleados, matando a 23 personas e hiriendo a 94.",
            "La caldera había sido arrancada por personal no certificado tras meses parada. El interruptor de corte por bajo nivel de agua falló por lodos, el presostato de límite estaba descalibrado y las válvulas de alivio estaban trabadas por corrosión y pintura.",
            "La tragedia reformó el código de calderas en Estados Unidos: impuso inspecciones anuales obligatorias incluso para calderas de baja presión, pruebas funcionales periódicas de corte por bajo nivel, doble presostato y separación blindada de comedores."
        ],
        "puntosClave": [
            "Puesta en marcha de una caldera de vapor tras parada prolongada por personal sin certificación oficial de calderista.",
            "Falla del corte automático por bajo nivel de agua debido a acumulación de lodos y falta de purgas periódicas.",
            "Válvulas de seguridad bloqueadas por corrosión y pintura que impidieron el alivio ante sobrepresión crítica.",
            "Obligatoriedad legal de inspección independiente anual, presostatos redundantes y aislamiento de salas de calderas."
        ],
        "pregunta": "¿Se prueban periódicamente las válvulas de alivio y los cortes de bajo nivel de sus calderas y recipientes a presión?",
        "fuente": "National Board of Boiler and Pressure Vessel Inspectors & NYC Department of Buildings (1962 Boiler Explosion Report)"
    },
    {
        "id": "2027-277",
        "fecha": "04 OCTUBRE",
        "fechaPublicacion": "2027-10-04",
        "expediente": "#277 (2027)",
        "carpeta": "2010-10-04-catastrofe-lodo-rojo-ajka-hungria-balsa-alumina",
        "titular": "LA OLA CÁUSTICA: EL LODO ROJO DE AJKA",
        "palabraResaltada": "CÁUSTICA",
        "subtitulo": "Ruptura de balsa de residuos de alúmina libera un millón de m³ de lodo rojo de pH 13 sobre pueblos húngaros con 10 fallecidos.",
        "etiquetaImagen": "RESIDUOS INDUSTRIALES · BALSAS CÁUSTICAS",
        "tipoRiesgo": "Integridad de Diques Químicos, Sustancias Corrosivas y Señales Precursoras",
        "parrafos": [
            "El 4 de octubre de 2010, en Ajka, Hungría, el muro noroeste de la balsa 10 de la planta de alúmina MAL Zrt colapsó repentinamente, liberando más de un millón de metros cúbicos de lodo rojo altamente alcalino (pH 13) que arrasó pueblos cercanos con una ola de dos metros.",
            "Diez personas murieron, más de 150 sufrieron severas quemaduras químicas y la vida acuática de los ríos Torna y Marcal fue aniquilada. La empresa había acumulado agua cáustica muy por encima de la cota segura sobre arcillas blandas e ignoró grietas y filtraciones previas.",
            "La catástrofe llevó a la Unión Europea a endurecer la Directiva Seveso y de residuos mineros, impulsando la transición obligatoria de balsas húmedas a apilamiento en seco filtrado y monitoreo geotécnico independiente continuo."
        ],
        "puntosClave": [
            "Sobrecarga hidráulica crónica con exceso de licor cáustico libre muy por encima del margen de seguridad de diseño.",
            "Cimentación sobre suelos arcillosos compresibles con drenaje basal deficiente que propició la falla del talud.",
            "Desatención de grietas longitudinales y filtraciones precursoras visibles semanas antes del colapso repentino.",
            "Transición tecnológica hacia residuos filtrados en seco y clasificación estricta bajo normativas de accidentes mayores."
        ],
        "pregunta": "¿Se respetan sin excepción los niveles máximos operativos y controles de filtración en sus piletas y tanques de efluentes?",
        "fuente": "European Commission Joint Research Centre & Hungarian Parliamentary Inquiry (Ajka Red Mud Spill Technical Report)"
    },
    {
        "id": "2027-278",
        "fecha": "05 OCTUBRE",
        "fechaPublicacion": "2027-10-05",
        "expediente": "#278 (2027)",
        "carpeta": "1999-10-05-accidente-ferroviario-ladbroke-grove-paddington-senal-sn109",
        "titular": "LA SEÑAL QUE TODOS REBASABAN: LADBROKE GROVE",
        "palabraResaltada": "SEÑAL",
        "subtitulo": "Choque frontal de trenes en Londres (31 muertos) al rebasar la señal roja SN109 oculta por reflejo solar y pórticos sin sistema TPWS.",
        "etiquetaImagen": "ERGONOMÍA FERROVIARIA · SISTEMAS TPWS",
        "tipoRiesgo": "Diseño Ergonómico de Señales, Historial de Incidentes y Frenado Automático",
        "parrafos": [
            "El 5 de octubre de 1999, cerca de la estación Paddington en Londres, un tren suburbano y un expreso de alta velocidad chocaron frontalmente a más de 200 km/h combinados, desatando una bola de fuego diésel que cobró 31 vidas y dejó más de 400 heridos.",
            "La investigación de Lord Cullen descubrió que el joven maquinista rebasó la señal roja SN109, que ya había sido rebasada ocho veces en cinco años por estar tapada entre cables de catenaria y cegada por el reflejo del sol matutino sin que la gestora Railtrack corrigiera el diseño.",
            "La tragedia impulsó el despliegue masivo del sistema de frenado automático TPWS en el Reino Unido, creó la agencia independiente RSSB y consagró que errores repetidos en el mismo punto son fallas de diseño del sistema."
        ],
        "puntosClave": [
            "Defecto severo de diseño visual en la señal SN109 obstruida por pórticos y confundida por el sol bajo matutino.",
            "Inacción corporativa pese a ocho incidentes previos (SPAD) documentados en exactamente la misma señal crítica.",
            "Recortes de capacitación práctica a maquinistas novatos y postergación de frenado automático por criterios de costo.",
            "Instalación obligatoria del sistema de protección TPWS y reforma institucional de la gobernanza de seguridad ferroviaria."
        ],
        "pregunta": "¿Investiga su empresa la causa de diseño cuando varios trabajadores cometen repetidamente el mismo error en un puesto?",
        "fuente": "UK Health and Safety Executive (Lord Cullen Public Inquiry Report into the Ladbroke Grove Rail Crash, 2001)"
    },
    {
        "id": "2027-279",
        "fecha": "06 OCTUBRE",
        "fechaPublicacion": "2027-10-06",
        "expediente": "#279 (2027)",
        "carpeta": "2005-10-06-explosion-propileno-formosa-plastics-point-comfort-csb",
        "titular": "VÁLVULA SIN BOLARDOS: FORMOSA PLASTICS POINT COMFORT",
        "palabraResaltada": "BOLARDOS",
        "subtitulo": "Remolque interno arranca una válvula de drenaje de propileno desprotegida desatando un incendio de 5 días en Texas (CSB).",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS · PROTECCIÓN DE TUBERÍAS",
        "tipoRiesgo": "Tráfico Interno en Plantas Químicas, Aislamiento Remoto y Protección Ignífuga",
        "parrafos": [
            "El 6 de octubre de 2005, en la planta petroquímica Formosa Plastics en Point Comfort, Texas, un pequeño remolque jalado por montacargas giró en una calle interna y arrancó una válvula de drenaje de la línea de propileno líquido a alta presión, carente de bolardos protectores.",
            "La fuga masiva de propileno vaporizó en una nube explosiva que detonó hiriendo a 16 trabajadores y ardiendo durante cinco días. Las válvulas de corte no eran accionables a distancia de forma segura y la falta de protección ignífuga colapsó los soportes del rack de tuberías.",
            "La CSB dictó medidas obligatorias para plantas químicas: restringir vehículos en áreas de proceso, proteger tuberías y válvulas vulnerables con bolardos de acero hormigonado, instalar válvulas de aislamiento remoto a prueba de fuego e ignifugar columnas portantes."
        ],
        "puntosClave": [
            "Ausencia de bolardos o defensas físicas alrededor de válvulas de drenaje presurizadas junto a vías de tránsito interno.",
            "Imposibilidad de aislar a distancia el inventario de propileno al quedar envueltas las válvulas manuales en el fuego.",
            "Colapso acelerado de estructuras metálicas de soporte por falta de recubrimiento ignífugo pasivo adecuado.",
            "Restricción estricta del tráfico vehicular en unidades de proceso y protección mecánica obligatoria de líneas críticas."
        ],
        "pregunta": "¿Están todas las tuberías y válvulas críticas cercanas a calles internas protegidas con bolardos robustos contra choques?",
        "fuente": "U.S. Chemical Safety and Hazard Investigation Board (CSB Report No. 2006-01-I-TX, Formosa Plastics Propylene Explosion)"
    },
    {
        "id": "2027-280",
        "fecha": "07 OCTUBRE",
        "fechaPublicacion": "2027-10-07",
        "expediente": "#280 (2027)",
        "carpeta": "2008-10-07-incidente-vuelo-qantas-72-falla-sensor-adiru-australia",
        "titular": "PICOS EN EL ALGORITMO: EL VUELO QANTAS 72",
        "palabraResaltada": "ALGORITMO",
        "subtitulo": "Datos corruptos de una unidad ADIRU engañaron al filtro de triple redundancia de un Airbus A330 provocando dos picados violentos.",
        "etiquetaImagen": "AUTOMATIZACIÓN CRÍTICA · SOFTWARE Y SENSORES",
        "tipoRiesgo": "Integridad de Software, Validación de Sensores y Sistemas Ciberfísicos",
        "parrafos": [
            "El 7 de octubre de 2008, el vuelo 72 de Qantas, un Airbus A330 con 315 ocupantes sobre Australia, sufrió dos picados violentos e involuntarios a 37.000 pies que lanzaron contra el techo a pasajeros sin cinturón, dejando 119 heridos antes de lograr un aterrizaje de emergencia exitoso en Learmonth.",
            "La investigación de la ATSB descubrió que una de las tres unidades de datos ADIRU emitió picos corruptos imposibles de ángulo de ataque. Una falla sutil en el algoritmo de votación permitió que dos picos consecutivos engañaran al filtro y activaran la protección anti-pérdida.",
            "El incidente obligó a rediseñar el software de filtrado de datos en toda la flota global de Airbus A330/A340 y demostró a la ingeniería de automatización que la triple redundancia de hardware falla si el software no valida la plausibilidad física de las señales."
        ],
        "puntosClave": [
            "Corrupción electrónica intermitente en una unidad inercial ADIRU generando valores físicamente imposibles.",
            "Vulnerabilidad en el algoritmo de filtrado temporal que permitió a un sensor fallido dominar un sistema redundante.",
            "Lesiones graves concentradas en ocupantes que circulaban o descansaban sin el cinturón de seguridad abrochado.",
            "Validación estricta de coherencia física en software de control automático y actualización global de aviónica."
        ],
        "pregunta": "¿Validan los sistemas automatizados de su planta la coherencia física de los sensores antes de ejecutar acciones bruscas?",
        "fuente": "Australian Transport Safety Bureau (ATSB Transport Safety Report AO-2008-070, In-flight Upset Qantas Flight 72, A330-303)"
    },
    {
        "id": "2027-281",
        "fecha": "08 OCTUBRE",
        "fechaPublicacion": "2027-10-08",
        "expediente": "#281 (2027)",
        "carpeta": "2001-10-08-colision-pista-aeropuerto-milan-linate-niebla-incursion",
        "titular": "NIEBLA Y RADAR EN CAJAS: MILÁN-LINATE 2001",
        "palabraResaltada": "NIEBLA",
        "subtitulo": "Incursión en pista bajo niebla espesa entre MD-87 de SAS y Cessna Citation sin radar de superficie ni sensores activos (118 muertos).",
        "etiquetaImagen": "OPERACIONES EN TIERRA · INCURSIONES EN PISTA",
        "tipoRiesgo": "Baja Visibilidad, Señalización Aeroportuaria y Alarmas Desactivadas",
        "parrafos": [
            "El 8 de octubre de 2001, bajo niebla densa con menos de 100 metros de visibilidad en Milán-Linate, un jet Cessna Citation tomó una calle de rodaje equivocada por carteles borrosos y cruzó la pista activa justo cuando despegaba el MD-87 del vuelo SAS 686 a 270 km/h.",
            "Ambos aviones chocaron brutalmente y el MD-87 se estrelló en llamas contra un hangar de equipajes, causando 118 muertos. La investigación halló que el radar de superficie estaba roto hacía años, su reemplazo seguía embalado en cajas y los sensores de incursión habían sido apagados por falsas alarmas.",
            "La catástrofe reformó la seguridad terrestre aeroportuaria en Europa: impuso radares de superficie obligatorios en baja visibilidad, barras luminosas rojas de parada en cruces de pista y auditorías estrictas de señalización horizontal y vertical."
        ],
        "puntosClave": [
            "Señalización horizontal borrosa y carteles no conformes con cartas oficiales que desorientaron al tráfico en niebla.",
            "Operación con baja visibilidad sin radar de vigilancia de superficie operativo pese a existir uno nuevo sin instalar.",
            "Desactivación deliberada de sensores infrarrojos de incursión en pista por molestias derivadas de falsas alarmas.",
            "Implantación obligatoria de barras luminosas de parada (stop bars) y auditoría integral de señalización terrestre."
        ],
        "pregunta": "¿Se mantienen fuera de servicio o desactivados por falsas alarmas los sensores críticos de seguridad en sus instalaciones?",
        "fuente": "Agenzia Nazionale per la Sicurezza del Volo (ANSV Final Report A-1-04, Milan Linate Airport Collision, MD-87 & Citation)"
    },
    {
        "id": "2027-282",
        "fecha": "09 OCTUBRE",
        "fechaPublicacion": "2027-10-09",
        "expediente": "#282 (2027)",
        "carpeta": "1963-10-09-desastre-presa-vajont-italia-deslizamiento-monte-toc",
        "titular": "LA MONTAÑA EN EL EMBALSE: EL DESASTRE DE VAJONT",
        "palabraResaltada": "MONTAÑA",
        "subtitulo": "Deslizamiento de 260 millones de m³ del monte Toc en Italia lanza megaola de 250 m sobre presa intacta arrasando Longarone (~2.000 muertos).",
        "etiquetaImagen": "GEOTECNIA DE EMBALSES · ESTABILIDAD DE LADERAS",
        "tipoRiesgo": "Geología Forense, Desprecio a Alertas Científicas y Gestión de Presas",
        "parrafos": [
            "El 9 de octubre de 1963, en los Alpes italianos, 260 millones de metros cúbicos de roca del monte Toc se desplomaron a 100 km/h dentro del embalse de la presa de Vajont, lanzando una megaola de 250 metros de altura que saltó sobre el muro de hormigón intacto y borró del mapa el pueblo de Longarone con casi 2.000 muertos.",
            "Años antes, geólogos independientes habían advertido que la ladera era un deslizamiento prehistórico sobre arcillas plásticas. Al llenar el embalse, el agua lubricó los estratos acelerando el deslizamiento a 20 cm diarios, pero la operadora silenció las alertas y un desembalse rápido precipitó el colapso.",
            "Vajont transformó para siempre la ingeniería hidráulica mundial: probó que la seguridad de una presa exige evaluar la estabilidad geológica de toda la cuenca y respetar las advertencias técnicas sin subordinarlas a metas de generación."
        ],
        "puntosClave": [
            "Construcción de un embalse gigante contra una ladera inestable formada por un deslizamiento prehistórico sobre arcillas.",
            "Aceleración del deslizamiento por saturación de poros y efecto de desembalse rápido que disparó la falla catastrófica.",
            "Arrogancia corporativa que desestimó informes geológicos independientes y evidencias crecientes de movimiento.",
            "Exigencia mundial de estudios geomecánicos integrales de vasos de embalse y gobernanza científica independiente."
        ],
        "pregunta": "¿Escucha su dirección las advertencias técnicas de especialistas externos cuando entran en conflicto con las metas del proyecto?",
        "fuente": "UNESCO International Year of Planet Earth & Italian Commission of Inquiry (The 1963 Vajont Dam Geotechnical Disaster)"
    },
    {
        "id": "2027-283",
        "fecha": "10 OCTUBRE",
        "fechaPublicacion": "2027-10-10",
        "expediente": "#283 (2027)",
        "carpeta": "1997-10-10-vuelo-austral-2553-tubo-pitot-congelado-fray-bentos",
        "titular": "VELOCIDAD CONGELADA: EL VUELO AUSTRAL 2553",
        "palabraResaltada": "CONGELADA",
        "subtitulo": "Congelamiento de tubo Pitot sin luz de alerta funcional indujo despliegue letal de slats a alta velocidad en Fray Bentos (74 muertos).",
        "etiquetaImagen": "INSTRUMENTACIÓN CRÍTICA · MANTENIMIENTO Y HIELO",
        "tipoRiesgo": "Velocidad Aérea Poco Confiable, Luces de Alerta Inoperativas y Supervisión",
        "parrafos": [
            "El 10 de octubre de 1997, el DC-9 del vuelo 2553 de Austral con 74 personas que volaba de Posadas a Buenos Aires rodeó una tormenta severa sobre Uruguay cuando su tubo Pitot se obstruyó por hielo a 35.000 pies, generando una falsa indicación de pérdida progresiva de velocidad.",
            "La investigación detectó fallas en la calefacción antihielo y en la luz de alarma que debía avisar del problema. Creyendo que el avión entraba en pérdida, los pilotos desplegaron los slats a velocidad real excesiva; el flujo arrancó un slat asimétricamente y el aparato cayó en picado cerca de Fray Bentos sin sobrevivientes.",
            "La tragedia impulsó controles estrictos de aeronavegabilidad sobre luces de aviso críticas y entrenamiento obligatorio para volar con velocidad poco confiable usando actitud y potencia, anticipando lecciones que luego se repetirían globalmente."
        ],
        "puntosClave": [
            "Obstrucción por hielo del tubo Pitot en zona de tormenta convectiva alterando la lectura real de velocidad aérea.",
            "Inoperatividad de la luz de alarma de calefacción de Pitot por deficiencias graves de mantenimiento y control estatal.",
            "Despliegue de superficies hipersustentadoras (slats) a velocidad excesiva provocando falla estructural asimétrica.",
            "Doctrina obligatoria de vuelo por actitud y potencia ante sospecha de lecturas instrumentales poco confiables."
        ],
        "pregunta": "¿Se permite operar en su planta algún equipo cuando tiene quemada o fuera de servicio una luz de alarma de falla crítica?",
        "fuente": "Comisión Investigadora de Accidentes de Aviación del Uruguay (CIADA Informe Final, Austral 2553, LV-WEG)"
    },
    {
        "id": "2027-284",
        "fecha": "11 OCTUBRE",
        "fechaPublicacion": "2027-10-11",
        "expediente": "#284 (2027)",
        "carpeta": "1984-10-11-colision-pista-vuelo-aeroflot-3352-quitanieves-omsk",
        "titular": "CAMIONES A OSCURAS EN LA PISTA: AEROFLOT 3352",
        "palabraResaltada": "OSCURAS",
        "subtitulo": "Controlador dormido por fatiga y quitanieves con balizas apagadas sobre pista activa en Omsk causan choque con Tu-154 (178 muertos).",
        "etiquetaImagen": "CONTROL DE ACCESOS · FATIGA EN VIGILANCIA",
        "tipoRiesgo": "Gestión de Fatiga en Puestos Críticos, Enclavamientos y Visibilidad Vehicular",
        "parrafos": [
            "El 11 de octubre de 1984, de madrugada y bajo lluvia en el Aeropuerto de Omsk, Siberia, el Tupolev Tu-154 del vuelo 3352 de Aeroflot aterrizó a 240 km/h y embistió a dos camiones quitanieves cargados de queroseno detenidos en la pista, cobrando 178 vidas (174 a bordo y 4 operarios).",
            "El controlador de tierra, severamente privado de sueño y trabajando solo, autorizó el ingreso de los camiones sin activar el tablero luminoso de pista ocupada ni avisar a la torre, quedándose luego dormido. Además, los choferes apagaron sus balizas rotativas porque les molestaba el reflejo.",
            "La catástrofe impuso la prohibición de guardias solitarias nocturnas en torres de control, enclavamientos luminosos y radiales obligatorios al autorizar ingresos a áreas activas y el uso inviolable de balizas estroboscópicas."
        ],
        "puntosClave": [
            "Operador en puesto crítico de seguridad trabajando solo durante la madrugada bajo privación severa de sueño.",
            "Omisión de activar indicadores de pista ocupada y falta de comunicación entre control de superficie y aproximación.",
            "Desconexión intencional de balizas rotativas de advertencia en vehículos de mantenimiento dentro de zona activa.",
            "Prohibición de vigilancia solitaria en puestos críticos e implantación de enclavamientos físicos de autorización."
        ],
        "pregunta": "¿Cuenta su empresa con permisos de ingreso bloqueados físicamente y doble verificación antes de entrar a zonas de tráfico pesado?",
        "fuente": "Soviet Ministry of Civil Aviation & Aviation Safety Network (Aeroflot Flight 3352 Runway Collision, Omsk, 1984)"
    },
    {
        "id": "2027-285",
        "fecha": "12 OCTUBRE",
        "fechaPublicacion": "2027-10-12",
        "expediente": "#285 (2027)",
        "carpeta": "1654-10-12-explosion-polvorin-delft-paises-bajos-almacenamiento-urbano",
        "titular": "EL TRUENO DE DELFT: EL POLVORÍN EN LA CIUDAD",
        "palabraResaltada": "POLVORÍN",
        "subtitulo": "Detonación de 30 toneladas de pólvora en sótano urbano de Países Bajos arrasó un cuarto de la ciudad: origen de distancias de seguridad.",
        "etiquetaImagen": "HISTORIA DE LA SEGURIDAD · ZONIFICACIÓN INDUSTRIAL",
        "tipoRiesgo": "Almacenamiento de Explosivos, Control de Fuentes de Ignición y Zonificación",
        "parrafos": [
            "El 12 de octubre de 1654, en pleno centro de Delft, Países Bajos, el almacén estatal con 30 toneladas de pólvora negra guardado en el sótano de un antiguo convento detonó tras ingresar un encargado con una linterna abierta en una atmósfera cargada de polvo explosivo.",
            "Conocido como el Trueno de Delft, el estallido se oyó a 150 kilómetros, destruyó más de 500 viviendas y talleres —una cuarta parte de la ciudad— y mató a más de cien personas, incluido el célebre pintor Carel Fabritius.",
            "La reconstrucción inauguró la zonificación industrial moderna: prohibió almacenar explosivos dentro de zonas habitadas, trasladó el polvorín fuera de las murallas rodeado de terraplenes y fosos y sembró las futuras tablas de cantidades y distancias."
        ],
        "puntosClave": [
            "Almacenamiento de 30 toneladas de material altamente explosivo en un sótano rodeado de población civil.",
            "Ingreso de una fuente abierta de ignición (linterna) en un depósito con polvo combustible derramado.",
            "Ausencia absoluta de terraplenes de contención, venteo dirigido y distancias mínimas de separación urbana.",
            "Hito histórico precursor de la zonificación industrial y las normas internacionales de polvorines seguros."
        ],
        "pregunta": "¿Están almacenados sus inventarios inflamables o explosivos a distancia segura de oficinas, vecinos y fuentes de ignición?",
        "fuente": "Gemeentearchief Delft & Historical Process Safety Archives (The Delft Thunderclap Gunpowder Explosion, 1654)"
    },
    {
        "id": "2027-286",
        "fecha": "13 OCTUBRE",
        "fechaPublicacion": "2027-10-13",
        "expediente": "#286 (2027)",
        "carpeta": "1972-10-13-accidente-vuelo-571-fuerza-aerea-uruguaya-andes",
        "titular": "ESTIMA EN LA CORDILLERA: EL VUELO 571 EN LOS ANDES",
        "palabraResaltada": "CORDILLERA",
        "subtitulo": "Descenso a través de nubes por navegación cronometrada sin confirmación de posición sobre los Andes y rescate tras 72 días.",
        "etiquetaImagen": "NAVEGACIÓN Y EMERGENCIAS · BALIZAS ELT",
        "tipoRiesgo": "Confirmación de Posición en Montaña, Supervivencia y Búsqueda y Rescate",
        "parrafos": [
            "El 13 de octubre de 1972, el Fairchild FH-227D del vuelo 571 de la Fuerza Aérea Uruguaya con 45 personas —jugadores del club Old Christians y tripulación— cruzó los Andes entre nubes hacia Santiago de Chile. Calculando su avance solo por tiempo, el piloto no advirtió fuertes vientos de frente que retrasaron el avión.",
            "Creyendo estar sobre Curicó ya fuera de las montañas, inició el descenso instrumental e impactó contra una cresta nevada, deslizándose sobre un glaciar a 3.600 metros. Dieciséis sobrevivientes resistieron 72 días en condiciones extremas hasta que dos jóvenes cruzaron a pie los Andes pidiendo auxilio.",
            "Más allá de la hazaña humana, el siniestro dejó lecciones clave: prohibición de descender sobre terreno montañoso por estima sin radioayudas verificadas, obligatoriedad de balizas satelitales ELT resistentes al impacto y colores de alta visibilidad en aviones de montaña."
        ],
        "puntosClave": [
            "Confianza en navegación cronometrada (estima) sin compensar vientos fuertes en contra sobre terreno montañoso.",
            "Autorización e inicio de descenso en nubes sin confirmación instrumental positiva de haber franqueado la cordillera.",
            "Fuselaje blanco camuflado sobre la nieve glaciar que dificultó severamente la localización aérea durante la búsqueda.",
            "Adopción obligatoria de radiobalizas de emergencia (ELT) satelitales activadas por impacto y alta visibilidad."
        ],
        "pregunta": "¿Cuentan sus cuadrillas en zonas remotas o de montaña con balizas satelitales de emergencia activas y planes de rescate?",
        "fuente": "Dirección General de Aeronáutica Civil de Chile & Fuerza Aérea Uruguaya (Informe Técnico Accidente FAU 571, 1972)"
    },
    {
        "id": "2027-287",
        "fecha": "14 OCTUBRE",
        "fechaPublicacion": "2027-10-14",
        "expediente": "#287 (2027)",
        "carpeta": "1913-10-14-desastre-minero-senghenydd-gales-metano-polvo-carbon",
        "titular": "CHISPA EN EL TIMBRE: LA TRAGEDIA DE SENGHENYDD",
        "palabraResaltada": "TIMBRE",
        "subtitulo": "Peor desastre minero del Reino Unido (439 muertos) por arco eléctrico en señalización, metano y polvo de carbón en Gales.",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · EQUIPOS INTRÍNSECAMENTE SEGUROS",
        "tipoRiesgo": "Control de Grisú, Polvo de Carbón, Seguridad Intrínseca y Cumplimiento Legal",
        "parrafos": [
            "El 14 de octubre de 1913, en Universal Colliery de Senghenydd, Gales del Sur, una explosión subterránea de metano y polvo de carbón sacudió la mina donde trabajaban 935 hombres, cobrando 439 vidas en la peor tragedia minera en la historia británica.",
            "La investigación determinó que un sistema eléctrico de timbres de señalización con contactos abiertos sin aislamiento antichispas encendió gas grisú acumulado, propagando una detonación de polvo. La empresa había incumplido la Ley de Minas de 1911 omitiendo ventilación reversible e inertización de polvo.",
            "La multa irrisoria impuesta a la gerencia desató indignación histórica. Senghenydd impulsó la seguridad intrínseca en circuitos subterráneos, la neutralización obligatoria con polvo de caliza y sanciones proporcionales ante negligencias graves."
        ],
        "puntosClave": [
            "Chispas producidas por circuitos eléctricos de señalización de baja tensión no diseñados como intrínsecamente seguros.",
            "Propagación supersónica de explosión secundaria por grandes depósitos de polvo fino de carbón sin inertizar.",
            "Incumplimiento reiterado de la ley minera vigente respecto a ventilación reversible e inspecciones de metano.",
            "Consolidación del concepto de seguridad intrínseca eléctrica y obligación de inertización con roca pulverizada."
        ],
        "pregunta": "¿Están certificados como intrínsecamente seguros incluso los equipos de baja tensión y comunicaciones usados en áreas clasificadas?",
        "fuente": "UK Home Office (Report of Inquiry into the Causes of the Explosion at Universal Colliery, Senghenydd, 1914)"
    },
    {
        "id": "2027-288",
        "fecha": "15 OCTUBRE",
        "fechaPublicacion": "2027-10-15",
        "expediente": "#288 (2027)",
        "carpeta": "1970-10-15-colapso-puente-west-gate-melbourne-pandeo-pernos",
        "titular": "TREINTA PERNOS AFLOJADOS: EL PUENTE WEST GATE",
        "palabraResaltada": "PERNOS",
        "subtitulo": "Colapso de tramo metálico de 2.000 toneladas en Melbourne (35 obreros muertos) tras retirar pernos por pandeo en montaje.",
        "etiquetaImagen": "INGENIERÍA ESTRUCTURAL · MONTAJE DE PUENTES",
        "tipoRiesgo": "Pandeo de Estructuras Esbeltas, Improvisación en Obra y Ubicación de Casetas",
        "parrafos": [
            "El 15 de octubre de 1970, en Melbourne, Australia, un tramo de 112 metros y 2.000 toneladas del puente West Gate en construcción se desplomó desde 50 metros sobre las casetas de almuerzo ubicadas justo debajo, matando a 35 trabajadores en el peor accidente laboral australiano.",
            "Para unir en altura dos mitades longitudinales desalineadas por 11 centímetros, los contratistas cargaron 56 toneladas de hormigón generando pandeo en las chapas esbeltas y luego ordenaron aflojar 30 pernos estructurales sin consultar al proyectista, desatando el colapso instantáneo.",
            "La Comisión Real impulsó las Reglas Merrison para puentes de viga cajón, prohibió ubicar comedores u oficinas bajo estructuras en montaje y consagró que ninguna modificación constructiva puede improvisarse sin recalculo estructural formal."
        ],
        "puntosClave": [
            "Diseño esbelto de viga cajón de pared delgada con margen insuficiente frente al pandeo local en fase constructiva.",
            "Decisión improvisada y temeraria en campo de retirar pernos estructurales críticos para forzar una alineación.",
            "Ubicación inaceptable de vestuarios y comedores de obra directamente debajo de un vano de acero en montaje.",
            "Creación de las normas Merrison y prohibición estricta de alterar procedimientos de izaje sin autorización del diseñador."
        ],
        "pregunta": "¿Están sus obradores, comedores y oficinas temporales ubicados siempre fuera de la zona de caída de estructuras o cargas izadas?",
        "fuente": "Royal Commission into the Failure of West Gate Bridge (State of Victoria Parliamentary Report, Australia, 1971)"
    },
    {
        "id": "2027-289",
        "fecha": "16 OCTUBRE",
        "fechaPublicacion": "2027-10-16",
        "expediente": "#289 (2027)",
        "carpeta": "1981-10-16-explosion-metano-mina-yubari-hokkaido-japon",
        "titular": "ESTALLIDO EN LA PROFUNDIDAD: LA MINA YŪBARI",
        "palabraResaltada": "ESTALLIDO",
        "subtitulo": "Erupción súbita de gas metano a 800 metros bajo el mar en Hokkaido seguida de incendio e inundación de galerías (93 muertos).",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · DESGASIFICACIÓN PREVIA",
        "tipoRiesgo": "Erupciones Súbitas de Gas, Recorte Preventivo y Gestión de Crisis Minera",
        "parrafos": [
            "El 16 de octubre de 1981, en la mina subterránea Hokutan Yūbari en Hokkaido, Japón, una erupción súbita de roca y metano a más de 800 metros bajo el nivel del mar desató una violenta explosión e incendio que mató a 34 mineros y luego a 10 brigadistas de rescate atrapados en el humo.",
            "Ante el riesgo de una explosión mayor, la gerencia decidió inundar las galerías inferiores con agua de río cuando aún había 59 mineros desaparecidos, elevando el saldo a 93 muertos. Por presiones financieras, la empresa había omitido perforaciones preventivas de drenaje de gas e ignorado alertas previas.",
            "La tragedia llevó a la quiebra de la operadora y reformó la seguridad minera japonesa, exigiendo desgasificación previa obligatoria en vetas de alta presión y sistemas telemétricos independientes que paralicen avances ante precursores de grisú."
        ],
        "puntosClave": [
            "Recorte de perforaciones exploratorias y drenaje previo de metano por presión financiera y deudas corporativas.",
            "Desatención de emisiones anómalas de gas registradas horas antes de la erupción súbita en la galería profunda.",
            "Falla de coordinación y control atmosférico que costó la vida a diez miembros de las brigadas de salvamento.",
            "Imposición de drenaje previo obligatorio de metano y telemetría independiente en explotaciones de gran profundidad."
        ],
        "pregunta": "¿Se recortan alguna vez controles preventivos críticos o inspecciones por presiones presupuestarias en su operación?",
        "fuente": "Ministry of International Trade and Industry of Japan (MITI Investigation Report on the Hokutan Yūbari Coal Mine Disaster)"
    },
    {
        "id": "2027-290",
        "fecha": "17 OCTUBRE",
        "fechaPublicacion": "2027-10-17",
        "expediente": "#290 (2027)",
        "carpeta": "1989-10-17-terremoto-loma-prieta-colapso-viaducto-cypress-california",
        "titular": "EL VIADUCTO DE DOS PISOS: LOMA PRIETA 1989",
        "palabraResaltada": "VIADUCTO",
        "subtitulo": "Sismo M6.9 en California amplificado en suelos blandos colapsa dos kilómetros del viaducto Cypress y parte del Bay Bridge (63 muertos).",
        "etiquetaImagen": "INGENIERÍA SÍSMICA · REFORZAMIENTO DE PUENTES",
        "tipoRiesgo": "Ductilidad en Columnas, Licuefacción y Actualización de Infraestructura Antigua",
        "parrafos": [
            "El 17 de octubre de 1989, en plena hora punta del Área de la Bahía de San Francisco, un sismo de magnitud 6,9 durante 15 segundos se amplificó en lodos costeros blandos colapsando dos kilómetros de la calzada superior del viaducto Cypress sobre los autos que circulaban debajo, matando a 42 personas.",
            "Simultáneamente cedió una sección del puente de la Bahía y la licuefacción incendió el distrito de la Marina, sumando 63 fallecidos. Las pericias demostraron que las columnas construidas en los años cincuenta carecían de acero transversal de confinamiento dúctil en los nudos.",
            "Loma Prieta detonó el mayor programa de reforzamiento sísmico de puentes de Estados Unidos: encamisado de miles de columnas con acero, amortiguadores sísmicos, topes anticaída y auditoría obligatoria de estructuras diseñadas con normas obsoletas."
        ],
        "puntosClave": [
            "Amplificación severa de ondas sísmicas sobre rellenos artificiales y lodos blandos costeros de la bahía.",
            "Falla frágil por cortante en columnas y nudos viga-columna de hormigón sin suficiente confinamiento transversal.",
            "Desplazamiento excesivo de apoyos que cortó pernos y desprendió un vano del puente San Francisco-Oakland Bay.",
            "Programas masivos de reforzamiento sísmico (retrofitting) para adecuar activos antiguos a códigos modernos."
        ],
        "pregunta": "¿Se han evaluado y reforzado las estructuras industriales antiguas de su planta frente a los estándares sísmicos actuales?",
        "fuente": "U.S. Geological Survey & California Department of Transportation (Caltrans Governor's Board of Inquiry Report, Loma Prieta)"
    },
    {
        "id": "2027-291",
        "fecha": "18 OCTUBRE",
        "fechaPublicacion": "2027-10-18",
        "expediente": "#291 (2027)",
        "carpeta": "1998-10-18-explosion-oleoducto-jesse-nigeria-perforacion-clandestina",
        "titular": "LA LAGUNA INFLAMABLE: EL OLEODUCTO DE JESSE",
        "palabraResaltada": "LAGUNA",
        "subtitulo": "Fuga masiva de gasolina por pinchazo clandestino en ducto de Nigeria y detonación de nube de vapor sobre multitud (>1.000 muertos).",
        "etiquetaImagen": "TRANSPORTE POR DUCTOS · INTEGRIDAD Y DERECHO DE VÍA",
        "tipoRiesgo": "Detección de Fugas SCADA, Aislamiento Remoto y Riesgo Comunitario en Ductos",
        "parrafos": [
            "El 18 de octubre de 1998, cerca de Jesse en el delta del Níger, Nigeria, una perforación clandestina en un poliducto de alta presión provocó una fuga masiva de gasolina que formó una laguna líquida cubierta por vapores inflamables a ras de suelo.",
            "Más de mil aldeanos acudieron con cubos para recolectar combustible sin percibir el riesgo explosivo, mientras la operadora tardaba en detectar la caída de presión, cerrar válvulas remotas y acordonar la zona. Una chispa encendió la nube calcinando a más de 1.080 personas.",
            "El peor desastre de ductos de la historia impulsó sistemas SCADA de balance de masas para detección instantánea de fugas, válvulas automáticas de seccionamiento y educación comunitaria permanente sobre el peligro mortal de los vapores de hidrocarburos."
        ],
        "puntosClave": [
            "Rotura por intervención ilegal de un poliducto presurizado de gasolina en cercanía de comunidades rurales.",
            "Ausencia de detección rápida por balance de masas (SCADA) y de cierre automático de válvulas de seccionamiento.",
            "Desconocimiento comunitario extremo sobre la propagación invisible de vapores inflamables a ras del suelo.",
            "Implementación de monitoreo telemétrico continuo, patrullaje de derechos de vía y respuesta temprana de acordonamiento."
        ],
        "pregunta": "¿Detectan sus sistemas SCADA de forma inmediata una caída anómala de presión para aislar automáticamente una fuga?",
        "fuente": "Nigerian Red Cross Society & International Pipeline Safety Case Studies (Jesse Pipeline Explosion, Delta State, 1998)"
    },
    {
        "id": "2027-292",
        "fecha": "19 OCTUBRE",
        "fechaPublicacion": "2027-10-19",
        "expediente": "#292 (2027)",
        "carpeta": "2016-10-19-explosion-gas-portland-oregon-excavacion-sin-permiso",
        "titular": "PALA SOBRE EL GAS: LA EXPLOSIÓN DE PORTLAND",
        "palabraResaltada": "EXCAVACIÓN",
        "subtitulo": "Retroexcavadora rasga línea de gas natural sin marcación previa 811 en Oregón y demuele edificio comercial: evacuación oportuna salva vidas.",
        "etiquetaImagen": "EXCAVACIÓN SEGURA · SERVICIOS SUBTERRÁNEOS 811",
        "tipoRiesgo": "Interferencia de Servicios Enterrados, Permisos de Excavación y Evacuación",
        "parrafos": [
            "El 19 de octubre de 2016, en el noroeste de Portland, Oregón, una cuadrilla contratada para tender telecomunicaciones excavó con maquinaria pesada sin verificar marcaciones obligatorias ni realizar cateos manuales, rasgando una línea principal de gas natural bajo la acera.",
            "El gas se filtró al sótano de un edificio histórico vecino. Los bomberos detectaron lecturas explosivas y evacuaron toda la manzana minutos antes de que la detonación demoliera el inmueble, evitando muertes aunque dejando 8 heridos y daños por 17 millones de dólares.",
            "La investigación sancionó la violación de la normativa 'Call Before You Dig' (811), reafirmando que jamás debe excavarse mecánicamente sin localización certificada de redes subterráneas, planos vigentes y excavación manual en zona de tolerancia."
        ],
        "puntosClave": [
            "Inicio de excavación mecánica en vía urbana sin verificación formal de localización de servicios enterrados (811).",
            "Omisión de sondeos o cateos manuales de exposición dentro de la zona de tolerancia de cañerías presurizadas.",
            "Migración subterránea de gas natural hacia sótanos cerrados formando una atmósfera explosiva confinada.",
            "Evacuación decisiva guiada por lecturas de explosímetro que evitó pérdidas humanas ante una demolición total."
        ],
        "pregunta": "¿Exige su permiso de excavación planos firmados, detección electromagnética y cateo manual antes de meter una retroexcavadora?",
        "fuente": "Oregon Public Utility Commission & Portland Fire & Rescue (Investigation Report, NW 23rd & Glisan Gas Explosion, 2016)"
    },
    {
        "id": "2027-293",
        "fecha": "20 OCTUBRE",
        "fechaPublicacion": "2027-10-20",
        "expediente": "#293 (2027)",
        "carpeta": "1944-10-20-explosion-gnl-east-ohio-gas-cleveland-acero-criogenico",
        "titular": "ACERO QUEBRADO POR EL FRÍO: CLEVELAND GNL 1944",
        "palabraResaltada": "FRÍO",
        "subtitulo": "Fractura frágil en tanque de acero con bajo níquel a -160 °C libera GNL en alcantarillas de Cleveland matando a 130 personas.",
        "etiquetaImagen": "INGENIERÍA CRIOGÉNICA · MATERIALES Y DIQUES GNL",
        "tipoRiesgo": "Fragilización Criogénica, Selección Metalúrgica y Contención Secundaria",
        "parrafos": [
            "El 20 de octubre de 1944, en Cleveland, Ohio, un tanque cilíndrico con más de cuatro millones de litros de gas natural licuado (GNL) a -160 °C de East Ohio Gas se fracturó bruscamente como vidrio, derramando el líquido helado por calles y alcantarillas de un barrio residencial.",
            "La vaporización súbita generó una bola de fuego de 900 metros y explosiones subterráneas en desagües que derrumbaron otro tanque, arrasaron 79 casas y mataron a 130 personas. Por escasez bélica, el tanque se había fabricado con acero al 3,5% de níquel, frágil a temperaturas criogénicas.",
            "La ausencia de diques de contención agravó el derrame. La tragedia fundó la norma criogénica NFPA 59A: aceros inoxidables austeníticos o al 9% de níquel, contención secundaria íntegra de hormigón y estrictas zonas de amortiguamiento urbano."
        ],
        "puntosClave": [
            "Selección metalúrgica inadecuada (acero 3,5% níquel) susceptible a fractura frágil súbita por debajo de -150 °C.",
            "Ausencia de diques de contención secundaria estancos para impedir el ingreso de líquido inflamable al alcantarillado.",
            "Emplazamiento de inventarios masivos de gas criogénico directamente colindantes con áreas residenciales.",
            "Desarrollo de la norma NFPA 59A exigiendo aceros criogénicos al 9% de níquel y contención íntegra certificada."
        ],
        "pregunta": "¿Se verifica la temperatura mínima de diseño metalúrgico de sus tanques y tuberías para prevenir fractura frágil?",
        "fuente": "U.S. Bureau of Mines (Report of Investigations RI-3867, East Ohio Gas Co. Liquefaction and Storage Plant Fire, Cleveland)"
    },
    {
        "id": "2027-294",
        "fecha": "21 OCTUBRE",
        "fechaPublicacion": "2027-10-21",
        "expediente": "#294 (2027)",
        "carpeta": "1994-10-21-colapso-puente-seongsu-seul-soldaduras-fatiga",
        "titular": "SOLDADURAS FATIGADAS: EL PUENTE SEONGSU EN SEÚL",
        "palabraResaltada": "SOLDADURAS",
        "subtitulo": "Colapso de tramo central de 48 metros sobre el río Han en hora punta escolar (32 muertos) por soldaduras subdimensionadas y sobrepeso.",
        "etiquetaImagen": "INTEGRIDAD MECÁNICA · SOLDADURA Y FATIGA",
        "tipoRiesgo": "Control de Calidad en Soldaduras, Fatiga de Metales y Control de Sobrecarga",
        "parrafos": [
            "El 21 de octubre de 1994, en plena hora punta escolar en Seúl, Corea del Sur, un tramo central de 48 metros del puente metálico Seongsu sobre el río Han colapsó súbitamente precipitando un autobús de estudiantes y vehículos al vacío con 32 fallecidos.",
            "La investigación forense descubrió que las soldaduras críticas de las barras de suspensión tenían 8 mm en lugar de los 10 mm de diseño y graves fallas de fusión sin ensayos no destructivos. Sumado al paso diario de camiones sobrepasados de peso sin control, la fatiga fracturó la estructura.",
            "La catástrofe originó la Ley Especial de Seguridad de Instalaciones en Corea del Sur: inspecciones periódicas obligatorias con ultrasonido y radiografía, control estricto de pesaje vehicular y abandono de diseños colgantes sin redundancia."
        ],
        "puntosClave": [
            "Soldaduras estructurales críticas ejecutadas con menor espesor al especificado y defectos internos de penetración.",
            "Omisión de ensayos no destructivos (ultrasonido/radiografía) tanto en fabricación como en inspecciones periódicas.",
            "Sobrecarga crónica diaria por tráfico pesado superior a la capacidad nominal sin control de básculas.",
            "Reforma legal obligando inspecciones técnicas independientes y eliminación de elementos colgantes no redundantes."
        ],
        "pregunta": "¿Se certifican con ensayos no destructivos todas las soldaduras críticas portantes antes de poner un equipo en servicio?",
        "fuente": "Korean Society of Civil Engineers & Seoul Metropolitan Investigation Panel (Seongsu Bridge Collapse Forensics, 1995)"
    },
    {
        "id": "2027-295",
        "fecha": "22 OCTUBRE",
        "fechaPublicacion": "2027-10-22",
        "expediente": "#295 (2027)",
        "carpeta": "1913-10-22-desastre-minero-dawson-nuevo-mexico-voladura-ilegal",
        "titular": "DINAMITA EN EL TURNO: LA MINA DAWSON 1913",
        "palabraResaltada": "DINAMITA",
        "subtitulo": "Voladura clandestina con dinamita prohibida durante la jornada laboral detona el polvo de carbón en Nuevo México (263 muertos).",
        "etiquetaImagen": "MINERÍA SUBTERRÁNEA · CONTROL DE EXPLOSIVOS",
        "tipoRiesgo": "Custodia de Explosivos, Incentivos Perversos a Destajo y Polvo de Carbón",
        "parrafos": [
            "El 22 de octubre de 1913, en la moderna mina Stag Canon n.º 2 de Dawson, Nuevo México, una explosión subterránea apocalíptica durante el turno laboral cobró la vida de 263 mineros (incluidos dos rescatistas), logrando sobrevivir solo 23 de los 284 trabajadores en el interior.",
            "Pese a existir prohibición estricta de volar con personal adentro y sistema eléctrico de disparo desde superficie, un trabajador a destajo ingresó dinamita convencional prohibida para acelerar su producción y disparó un barreno mal atacado que encendió el polvo fino de carbón.",
            "Dawson consolidó tres barreras mineras innegociables: custodia inviolable de polvorines, uso exclusivo de explosivos permisibles de llama corta y eliminación de incentivos salariales a destajo que premian los atajos peligrosos."
        ],
        "puntosClave": [
            "Ingreso clandestino y uso de dinamita convencional de llama larga prohibida en minas subterráneas de carbón.",
            "Esquema de pago por volumen (destajo) que incentivó la violación deliberada de la regla de voladura fuera de turno.",
            "Falta de control estricto de acceso y auditoría de inventario sobre los explosivos almacenados en la faena.",
            "Imposición de explosivos permisibles certificados, disparo remoto con mina evacuada y salarios seguros."
        ],
        "pregunta": "¿Existen en su empresa bonos de producción o incentivos por velocidad que empujen al personal a saltarse reglas de seguridad?",
        "fuente": "U.S. Bureau of Mines (Report of Investigation on the Stag Canon No. 2 Mine Explosion, Dawson, New Mexico, 1913)"
    },
    {
        "id": "2027-296",
        "fecha": "23 OCTUBRE",
        "fechaPublicacion": "2027-10-23",
        "expediente": "#296 (2027)",
        "carpeta": "1958-10-23-desastre-minero-springhill-estallido-roca-canada",
        "titular": "EL ESTALLIDO DE LA ROCA: SPRINGHILL 1958",
        "palabraResaltada": "ESTALLIDO",
        "subtitulo": "Violento rockburst a 1.300 m de profundidad vertical en Nueva Escocia cierra las galerías como mandíbula de piedra (75 muertos).",
        "etiquetaImagen": "GEOMECÁNICA MINERA · ESTALLIDOS DE ROCA",
        "tipoRiesgo": "Presión Litostática Extrema, Mecánica de Rocas y Monitoreo Microsísmico",
        "parrafos": [
            "El 23 de octubre de 1958, en la mina de carbón más profunda de Norteamérica en Springhill, Canadá (a 1.300 metros verticales), un violento estallido de roca (rockburst) registrado por sismógrafos regionales hizo estallar el piso cerrando las galerías sobre 174 mineros.",
            "Setenta y cinco trabajadores murieron, mientras dos grupos atrapados sobrevivieron milagrosamente 6 y 9 días en bolsones de aire antes de ser rescatados a mano. La investigación señaló la acumulación crítica de tensiones elásticas en rocas rígidas tras ignorar cientos de estallidos precursores.",
            "La tragedia cerró la mina e impulsó decisivamente la mecánica de rocas moderna: diseño computacional de pilares, perforaciones de destensionamiento preventivo y redes de geófonos microsísmicos en tiempo real para evacuar labores profundas."
        ],
        "puntosClave": [
            "Concentración extrema de energía elástica litostática en pilares explotados a profundidades superiores a un kilómetro.",
            "Normalización de cientos de estallidos menores precursores sin modificar el método de minado en retirada.",
            "Ruptura explosiva súbita del piso y techo de galerías sin capacidad de sostenimiento flexible para absorber impactos.",
            "Desarrollo de monitoreo microsísmico continuo (geófonos) y técnicas de voladura de destensionamiento preventivo."
        ],
        "pregunta": "¿Se registran y analizan en tiempo real las señales de vibración, crujidos o fatiga antes de que colapse una estructura o talud?",
        "fuente": "Royal Commission on the Springhill Mine Disaster (Province of Nova Scotia Technical Inquiry Report, Canada, 1959)"
    },
    {
        "id": "2027-297",
        "fecha": "24 OCTUBRE",
        "fechaPublicacion": "2027-10-24",
        "expediente": "#297 (2027)",
        "carpeta": "1960-10-24-catastrofe-nedelin-baikonur-cohete-r16-prisa-politica",
        "titular": "PRISA EN LA RAMPA: LA CATÁSTROFE DE NEDELIN",
        "palabraResaltada": "PRISA",
        "subtitulo": "Encendido prematuro del cohete R-16 cargado con hipergólicos durante reparaciones energizadas en Baikonur (~126 muertos).",
        "etiquetaImagen": "AEROESPACIAL · LIDERAZGO Y ENERGÍA CERO",
        "tipoRiesgo": "Presión Política y de Plazos, Intervención con Energía Viva y Propelentes Hipergólicos",
        "parrafos": [
            "El 24 de octubre de 1960, en Baikonur, URSS, bajo presión política del Kremlin por lanzar el cohete R-16 antes de una fecha festiva, el mariscal Mitrofán Nedelin ordenó reparar fallas eléctricas directamente sobre el misil cargado con más de 100 toneladas de propelentes hipergólicos tóxicos.",
            "Desestimando las advertencias de drenar el cohete, Nedelin sentó una silla junto a la rampa mientras 150 técnicos trabajaban con baterías conectadas. Un reinicio del secuenciador encendió la segunda etapa perforando los tanques inferiores en una bola de fuego de 120 metros que mató a unas 126 personas.",
            "Ocultada por décadas, la peor tragedia aeroespacial de la historia consagra que la intimidación jerárquica y la prisa de calendario jamás pueden anular el vaciado de reactivos, el bloqueo de energía cero y la evacuación perimetral."
        ],
        "puntosClave": [
            "Liderazgo autoritario e intimidación jerárquica que anuló el derecho de los ingenieros de seguridad a detener la prueba.",
            "Mantenimiento eléctrico ejecutado con circuitos energizados sobre un cohete lleno de combustibles hipergólicos.",
            "Ausencia de bloqueo eléctrico (LOTO) en el secuenciador de encendido durante intervenciones en la plataforma.",
            "Mandato absoluto de drenar inventarios reactivos, desenergizar y despejar zonas de peligro antes de intervenir."
        ],
        "pregunta": "¿Tiene cualquier técnico de su planta autoridad real y protegida para detener una intervención bajo presión de la gerencia?",
        "fuente": "Roscosmos Declassified State Commission Archive & NASA History (The 1960 Nedelin Catastrophe at Baikonur)"
    },
    {
        "id": "2027-298",
        "fecha": "25 OCTUBRE",
        "fechaPublicacion": "2027-10-25",
        "expediente": "#298 (2027)",
        "carpeta": "1999-10-25-accidente-learjet-payne-stewart-despresurizacion-hipoxia",
        "titular": "VUELO FANTASMA POR HIPOXIA: EL LEARJET DE DAKOTA",
        "palabraResaltada": "HIPOXIA",
        "subtitulo": "Pérdida silenciosa de presurización a 39.000 pies incapacita a la cabina sin máscaras de oxígeno: vuelo sin control durante 4 horas.",
        "etiquetaImagen": "FISIOLOGÍA OPERACIONAL · DEFICIENCIA DE OXÍGENO",
        "tipoRiesgo": "Hipoxia Silenciosa, Tiempo Útil de Conciencia y Respuesta Refleja de Protección",
        "parrafos": [
            "El 25 de octubre de 1999, un Learjet 35 con seis personas —incluido el golfista Payne Stewart— perdió toda comunicación radial 14 minutos después de despegar de Orlando. Durante cuatro horas cruzó Estados Unidos en piloto automático con las ventanillas escarchadas hasta caer sin combustible en Dakota del Sur.",
            "La NTSB determinó que una pérdida de presurización a gran altitud sumió a los pilotos en hipoxia aguda incapacitante en segundos. Al intentar posiblemente diagnosticar el fallo antes de colocarse las máscaras de oxígeno, perdieron la lucidez sin percibir su propio deterioro.",
            "El siniestro grabó a fuego la regla vital frente a atmósferas deficientes en oxígeno: ante cualquier alarma de presurización o baja de oxígeno, la primera acción refleja es ponerse el equipo respiratorio antes de tocar un solo interruptor."
        ],
        "puntosClave": [
            "Pérdida gradual o súbita de presión de cabina a 39.000 pies con tiempo útil de conciencia menor a 20 segundos.",
            "Naturaleza insidiosa de la hipoxia que genera confusión y euforia impidiendo al afectado advertir su incapacidad.",
            "Prioridad errónea al intentar investigar el origen mecánico de la alarma en lugar de asegurar primero el oxígeno.",
            "Doctrina innegociable de protección respiratoria inmediata como primer acto reflejo antes de cualquier diagnóstico."
        ],
        "pregunta": "¿Entrena a su personal en espacios confinados o atmósferas inertes a colocarse protección y evacuar antes de investigar la causa?",
        "fuente": "National Transportation Safety Board (NTSB/AAB-00/01, Loss of Cabin Pressurization, Sunjet Aviation Learjet 35, Aberdeen, SD)"
    },
    {
        "id": "2027-299",
        "fecha": "26 OCTUBRE",
        "fechaPublicacion": "2027-10-26",
        "expediente": "#299 (2027)",
        "carpeta": "1966-10-26-incendio-portaaviones-uss-oriskany-bengala-magnesio",
        "titular": "FUEGO QUE NO NECESITA AIRE: EL USS ORISKANY",
        "palabraResaltada": "MAGNESIO",
        "subtitulo": "Bengala de magnesio encendida y encerrada por error en un pañol lleno de pirotecnia mata a 44 marinos en el portaaviones USS Oriskany.",
        "etiquetaImagen": "QUÍMICA DE INCENDIOS · AGENTES OXIDANTES",
        "tipoRiesgo": "Materiales Pirotécnicos y Oxidantes, Combustión Autosostenida y Capacitación",
        "parrafos": [
            "El 26 de octubre de 1966, a bordo del portaaviones USS Oriskany en el golfo de Tonkín, una bengala iluminante de magnesio y nitrato de sodio se activó accidentalmente al engancharse su pasador defectuoso durante el almacenamiento en un pañol.",
            "En lugar de arrojarla al mar, el marinero la lanzó de vuelta al pañol con 700 bengalas y cerró la puerta metálica creyendo que la falta de aire ahogaría las llamas. Al contener oxidante propio, el magnesio ardió a 2.000 °C reventando mamparos y matando a 44 marinos y pilotos.",
            "El desastre impuso dobles seguros mecánicos en bengalas, sistemas de inundación rápida por diluvio en pañoles y una lección esencial de química industrial: jamás intentar sofocar por privación de aire materiales que llevan su propio oxidante."
        ],
        "puntosClave": [
            "Diseño vulnerable del pasador de seguridad de la bengala que permitió su activación involuntaria al manipularla.",
            "Error táctico por desconocimiento químico al encerrar un oxidante pirotécnico creyendo sofocarlo sin aire.",
            "Reacción en cadena de 700 bengalas de magnesio alcanzando 2.000 °C y propagando humo letal a alojamientos.",
            "Instalación de sistemas automáticos de diluvio masivo y capacitación específica sobre hojas de seguridad de oxidantes."
        ],
        "pregunta": "¿Conocen sus brigadistas qué sustancias de su planta poseen oxidante propio o reaccionan violentamente con el agua?",
        "fuente": "U.S. Navy Judge Advocate General (JAG Manual Investigation Report, Fire Aboard USS Oriskany CVA-34, 1966)"
    },
    {
        "id": "2027-300",
        "fecha": "27 OCTUBRE",
        "fechaPublicacion": "2027-10-27",
        "expediente": "#300 (2027)",
        "carpeta": "1948-10-27-smog-letal-donora-pensilvania-inversion-termica-industria",
        "titular": "LA TAPA TÓXICA DEL VALLE: EL SMOG DE DONORA",
        "palabraResaltada": "INVERSIÓN",
        "subtitulo": "Inversión térmica atrapa durante 5 días gases de fluoruro de hidrógeno y SO2 de fundiciones en Pensilvania: origen de la Ley de Aire Limpio.",
        "etiquetaImagen": "HIGIENE AMBIENTAL · EMISIONES ATMOSFÉRICAS",
        "tipoRiesgo": "Contaminación Industrial Aguda, Inversión Térmica y Parada Preventiva",
        "parrafos": [
            "El 27 de octubre de 1948, una inversión térmica atrapó durante cinco días sobre el valle industrial de Donora, Pensilvania, las emisiones sin filtrar de fluoruro de hidrógeno, dióxido de azufre y metales pesados provenientes de gigantescas fundiciones de zinc y acerías.",
            "La capa cálida superior impidió toda dispersión convirtiendo la ciudad en una cámara de gas amarillenta mientras las plantas siguieron produciendo sin detener sus hornos. Murieron 20 personas en el episodio agudo, 50 más en el mes siguiente y enfermaron 7.000 —la mitad de la población.",
            "Donora marcó el nacimiento de la higiene ambiental industrial y la regulación moderna del aire en Estados Unidos, impulsando la Ley de Aire Limpio, lavadores obligatorios de gases en chimeneas y paradas industriales ante inversiones térmicas."
        ],
        "puntosClave": [
            "Emisión continua sin sistemas de depuración de fluoruro de hidrógeno y dióxido de azufre en un valle estrecho.",
            "Fenómeno meteorológico de inversión térmica que impidió la dispersión vertical concentrando gases a nivel respirable.",
            "Negativa empresarial a detener los hornos pese al colapso de hospitales y alertas de asfixia masiva comunitaria.",
            "Origen regulatorio de la Ley de Aire Limpio, monitoreo continuo de emisiones y protocolos de parada por clima."
        ],
        "pregunta": "¿Cuenta su planta con monitoreo continuo de emisiones y protocolos automáticos de reducción de carga ante alertas atmosféricas?",
        "fuente": "U.S. Public Health Service (Public Health Bulletin No. 306, Air Pollution in Donora, PA: Epidemiology of the Unusual Smog Episode)"
    },
    {
        "id": "2027-301",
        "fecha": "28 OCTUBRE",
        "fechaPublicacion": "2027-10-28",
        "expediente": "#301 (2027)",
        "carpeta": "1995-10-28-incendio-metro-baku-azerbaiyan-arco-electrico-tunel",
        "titular": "TRAMPA EN EL TÚNEL: EL INCENDIO DEL METRO DE BAKÚ",
        "palabraResaltada": "TÚNEL",
        "subtitulo": "Peor desastre de metro de la historia (289 muertos): arco eléctrico en tren detenido dentro del túnel, PVC tóxico y ventilación invertida.",
        "etiquetaImagen": "TRANSPORTE SUBTERRÁNEO · EVACUACIÓN EN TÚNELES",
        "tipoRiesgo": "Incendios en Espacios Confinados, Toxicidad de Polímeros y Ventilación Direccional",
        "parrafos": [
            "El 28 de octubre de 1995, en hora punta en Bakú, Azerbaiyán, un arco eléctrico en el motor de tracción del cuarto vagón de un tren subterráneo con mil pasajeros incendió el aislamiento y lubricantes a 200 metros dentro de un túnel profundo.",
            "El maquinista cometió el error fatal de detener el convoy dentro del túnel oscuro en lugar de avanzar hasta la siguiente estación. Los plásticos de PVC liberaron cianuro y monóxido de carbono, la ventilación se activó en sentido erróneo empujando el humo sobre la multitud y 289 personas murieron.",
            "El peor siniestro de metro del mundo consagró la regla de conducir siempre un tren en llamas hasta el andén abierto si conserva tracción, impuso materiales libres de halógenos, ventilación longitudinal automatizada y pasarelas iluminadas."
        ],
        "puntosClave": [
            "Detención fatal del tren incendiado en mitad del túnel confinado en lugar de continuar hasta la estación siguiente.",
            "Combustión de interiores de PVC y cableado antiguo liberando dosis letales de cianuro y monóxido de carbono.",
            "Activación errónea del sentido de ventilación forzada empujando la nube tóxica hacia las personas evacuando.",
            "Normativa internacional de materiales libres de halógenos, ventilación direccional y corte automático de tercer riel."
        ],
        "pregunta": "¿Están claramente definidos y ensayados los procedimientos de sentido de ventilación y evacuación en sus túneles o galerías?",
        "fuente": "Azerbaijan State Investigation Commission & International Union of Public Transport (UITP Technical Review, Baku Metro Fire 1995)"
    },
    {
        "id": "2027-302",
        "fecha": "29 OCTUBRE",
        "fechaPublicacion": "2027-10-29",
        "expediente": "#302 (2027)",
        "carpeta": "2018-10-29-vuelo-lion-air-610-sensor-aoa-sistema-mcas-boeing-737max",
        "titular": "EL SOFTWARE OCULTO: EL VUELO LION AIR 610",
        "palabraResaltada": "OCULTO",
        "subtitulo": "Falla de único sensor de ángulo de ataque y sistema MCAS no documentado empujan un Boeing 737 MAX al mar de Java (189 muertos).",
        "etiquetaImagen": "INGENIERÍA DE SISTEMAS · FALLA DE PUNTO ÚNICO",
        "tipoRiesgo": "Automatización Sin Redundancia, Ocultamiento Documental y Cultura Corporativa",
        "parrafos": [
            "El 29 de octubre de 2018, trece minutos tras despegar de Yakarta, el nuevo Boeing 737 MAX del vuelo 610 de Lion Air con 189 personas se estrelló en el mar de Java tras una lucha desesperada de los pilotos contra un software que empujó el morro hacia abajo más de veinte veces.",
            "La investigación destapó que el sistema de control MCAS dependía de un único sensor externo de ángulo de ataque —mal calibrado el día anterior con 21° de desvío— y había sido omitido deliberadamente de los manuales de los pilotos para evitar costos de simulador a las aerolíneas.",
            "Tras un segundo accidente idéntico en Etiopía, la flota mundial fue detenida 20 meses. Lion Air 610 sentó una regla absoluta: ningún software con autoridad crítica puede depender de un único sensor ni operar oculto sin documentación y entrenamiento."
        ],
        "puntosClave": [
            "Arquitectura crítica de software (MCAS) dependiente de un único sensor de ángulo de ataque sin redundancia dual.",
            "Omisión corporativa deliberada del sistema automatizado en los manuales de vuelo y programas de capacitación.",
            "Reemplazo y calibración defectuosa del sensor AoA el día previo sin resolver la discrepancia reiterada en bitácora.",
            "Reforma global de certificación de software crítico: redundancia obligatoria de sensores y transparencia total al operador."
        ],
        "pregunta": "¿Conocen sus operadores cada función automática que puede tomar el control de un equipo y cómo desactivarla de inmediato?",
        "fuente": "Komite Nasional Keselamatan Transportasi Indonesia (KNKT Final Report KNKT.18.10.35.04, Lion Air Flight 610, Boeing 737 MAX)"
    },
    {
        "id": "2027-303",
        "fecha": "30 OCTUBRE",
        "fechaPublicacion": "2027-10-30",
        "expediente": "#303 (2027)",
        "carpeta": "2015-10-30-incendio-discoteca-colectiv-bucarest-pirotecnia-espuma",
        "titular": "ESPUMA Y PIROTECNIA: LA DISCOTECA COLECTIV",
        "palabraResaltada": "ESPUMA",
        "subtitulo": "Chispas de pirotecnia encienden espuma de poliuretano inflamable en club de Bucarest con una sola salida estrecha (64 fallecidos).",
        "etiquetaImagen": "SEGURIDAD HUMANA · MATERIALES Y AFORO",
        "tipoRiesgo": "Pirotecnia en Interiores, Espumas Inflamables y Salidas Antipánico",
        "parrafos": [
            "El 30 de octubre de 2015, en el club Colectiv de Bucarest, Rumania, chispas de pirotecnia durante un concierto con 400 jóvenes encendieron la espuma acústica de poliuretano barata y no ignífuga de una columna, desatando en diez segundos un flashover tóxico de cianuro y humo negro.",
            "La multitud se agolpó en la única salida disponible: una puerta estrecha con una hoja cerrada con cerrojo que abría hacia adentro. Murieron 64 jóvenes y más de 140 sufrieron quemaduras graves. El local operaba sin permiso de bomberos, al doble de aforo y sin rociadores.",
            "La tragedia derribó al gobierno rumano e impuso reformas severas en Europa del Este: prohibición total de pirotecnia en recintos cerrados, erradicación de espumas no certificadas, exigencia de dos salidas batientes hacia el exterior con barras antipánico y control de aforo."
        ],
        "puntosClave": [
            "Uso temerario de pirotecnia dentro de un recinto cerrado carente de rociadores automáticos y permiso de bomberos.",
            "Sustitución de paneles acústicos ignífugos por espuma de poliuretano inflamable para recortar costos de reforma.",
            "Una sola salida estrecha abriendo hacia adentro y parcialmente trancada frente a un aforo duplicado ilegalmente.",
            "Prohibición absoluta de pirotecnia interior y exigencia estricta de materiales certificados clase A y salidas antipánico."
        ],
        "pregunta": "¿Están certificados como ignífugos los revestimientos térmicos y acústicos instalados en sus oficinas, talleres y salas?",
        "fuente": "Romanian Ministry of Internal Affairs & European Fire Safety Alliance (Colectiv Nightclub Fire Investigation Report, 2015)"
    },
    {
        "id": "2027-304",
        "fecha": "31 OCTUBRE",
        "fechaPublicacion": "2027-10-31",
        "expediente": "#304 (2027)",
        "carpeta": "2000-10-31-vuelo-singapore-airlines-006-pista-cerrada-taipei-tifon",
        "titular": "DESPEGUE EN PISTA EN OBRAS: SINGAPORE AIRLINES 006",
        "palabraResaltada": "OBRAS",
        "subtitulo": "Boeing 747 despega por error en pista cerrada durante tifón en Taipéi embistiendo excavadoras y bloques de hormigón (83 muertos).",
        "etiquetaImagen": "SEÑALIZACIÓN DE OBRAS · CONCIENCIA SITUACIONAL",
        "tipoRiesgo": "Delimitación de Zonas en Obra, Baja Visibilidad y Verificación Instrumental",
        "parrafos": [
            "El 31 de octubre de 2000, durante el tifón Xangsane en Taipéi, Taiwán, el Boeing 747-400 del vuelo 006 de Singapore Airlines con 179 ocupantes giró prematuramente bajo lluvia cegadora e ingresó por error en la pista 05 derecha cerrada por reparaciones en lugar de la 05 izquierda.",
            "A 260 km/h el jumbo embistió barreras de hormigón y excavadoras estacionadas en la obra, partiéndose en tres e incendiándose con 83 fallecidos. La pista cerrada carecía de barreras luminosas en cabecera, las luces de rodaje inducían al error y los pilotos no contrastaron su compás ni el ILS.",
            "El desastre impuso cruces luminosas gigantes y barreras reflectantes obligatorias en pistas o vías cerradas por obra, apagado estricto de luces que conduzcan a áreas intervenidas y verificación instrumental cruzada antes de despegar con baja visibilidad."
        ],
        "puntosClave": [
            "Ausencia de barreras físicas iluminadas y cruces de cierre en la entrada de una pista intervenida con maquinaria.",
            "Luces verdes de calle de rodaje dejadas encendidas guiando engañosamente hacia la zona en construcción.",
            "Falta de radar de superficie en el aeropuerto y omisión de verificar la desviación del localizador ILS en cabina.",
            "Estándar obligatorio de bloqueo físico reflectante, apagado de guías erróneas y chequeo instrumental en baja visibilidad."
        ],
        "pregunta": "¿Se bloquean físicamente y se apagan las guías hacia cualquier vía o área cerrada por mantenimiento en su planta?",
        "fuente": "Aviation Safety Council of Taiwan (ASC Aircraft Accident Report ASC-AAR-02-04-001, Singapore Airlines Flight SQ006, 9V-SPK)"
    }
]

# VALIDACIÓN ESTRICTA PRE-GENERACIÓN DE FECHAS EXACTAS (0 DESCALCES)
assert len(CASOS_OCTUBRE) == 31, f"Se esperaban 31 casos, se encontraron {len(CASOS_OCTUBRE)}"
for idx, c in enumerate(CASOS_OCTUBRE, 1):
    expected_fp = f"2027-10-{idx:02d}"
    expected_ft = f"{idx:02d} OCTUBRE"
    assert c["fechaPublicacion"] == expected_fp, f"Error fp en {c['id']}: {c['fechaPublicacion']} != {expected_fp}"
    assert c["fecha"] == expected_ft, f"Error fecha en {c['id']}: {c['fecha']} != {expected_ft}"
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-", c["carpeta"])
    assert m is not None, f"Slug inválido en {c['id']}: {c['carpeta']}"
    _, s_mes, s_dia = m.groups()
    assert s_mes == "10" and s_dia == f"{idx:02d}", f"DESCALCE EN {c['id']}: slug tiene {s_mes}-{s_dia} pero debe ser 10-{idx:02d}"

code_lines = [
    "# -*- coding: utf-8 -*-",
    '"""',
    "Generador Maestro Edición 2027 - MES DE OCTUBRE COMPLETO (Casos #274 al #304)",
    "31 días consecutivos con curaduría técnica, fechas 100% exactas, portadas Pillow y síntesis Kokoro.",
    "INICIO DEL CUARTO TRIMESTRE Q4 (304 DÍAS ACUMULADOS DE 2027).",
    '"""',
    "",
    "import os",
    "import sys",
    "import json",
    "",
    f"OCTUBRE_2027_DATA = {json.dumps(CASOS_OCTUBRE, indent=4, ensure_ascii=False)}"
]

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(code_lines))

print(f"✓ Archivo {SCRIPT_PATH} creado y validado con 31 casos (0 descalces de fecha).")
