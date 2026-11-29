# -*- coding: utf-8 -*-
"""
Constructor de tools/batch_efemerides_2027_julio.py
Genera el script maestro para los 31 días de Julio 2027 (#182 al #212).
"""

import os
import json

SCRIPT_PATH = r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_julio.py"

CASOS_JULIO = [
    {
        "id": "2027-182",
        "fecha": "01 JULIO",
        "fechaPublicacion": "2027-07-01",
        "expediente": "#182 (2027)",
        "carpeta": "2002-07-01-colision-aerea-uberlingen-tcas-skyguide",
        "titular": "LA ORDEN CONTRADICTORIA: LA COLISIÓN DE ÜBERLINGEN",
        "palabraResaltada": "CONTRADICTORIA",
        "subtitulo": "Conflicto entre el aviso de resolución del TCAS y la orden del controlador aéreo: primacía del sistema automático.",
        "etiquetaImagen": "FACTORES HUMANOS · TCAS & CRM",
        "tipoRiesgo": "Sistemas Críticos de Anticolisión y Jerarquía de Decisiones",
        "parrafos": [
            "El 1 de julio de 2002, a 35.000 pies sobre Überlingen, Alemania, colisionaron en pleno vuelo el Tupolev Tu-154 de Bashkirian Airlines y el Boeing 757 de carga de DHL. Fallecieron las 71 personas a bordo de ambas aeronaves en una de las peores tragedias aéreas de Europa central.",
            "Apenas un minuto antes del impacto, el sistema anticolisión de a bordo TCAS detectó la trayectoria de colisión y ordenó correctamente al Tupolev ascender y al Boeing descender. Simultáneamente, el único controlador aéreo de guardia en Skyguide, sobrecargado y con sistemas de radar en mantenimiento, ordenó por radio al avión ruso descender.",
            "Ante instrucciones directamente opuestas, la tripulación rusa decidió obedecer al controlador humano en lugar del algoritmo automático, mientras el Boeing acataba su TCAS y también descendía, sellando el choque. El desastre consagró la regla internacional inapelable: en caso de contradicción, el TCAS tiene siempre prioridad absoluta sobre cualquier instrucción humana de tierra."
        ],
        "puntosClave": [
            "Contradicción crítica entre la advertencia automatizada TCAS y la directiva verbal del controlador de tránsito aéreo.",
            "Sobrecarga operativa y degradación de alertas visuales en la sala de control por tareas de mantenimiento no planificadas.",
            "Falta de capacitación y doctrina unificada en tripulaciones internacionales sobre la jerarquía del sistema anticolisión.",
            "Reforma regulatoria mundial de OACI: el aviso de resolución (RA) del TCAS es mandatorio e incontrovertible."
        ],
        "pregunta": "¿Tiene su organización claramente definida la jerarquía de respuesta cuando un sistema automático de seguridad contradice una orden operativa?",
        "fuente": "German Federal Bureau of Aircraft Accident Investigation (BFU) & ICAO Investigation Report AX001-1-2/02",
        "guionLargo": (
            "El primero de julio de 2002, dos aviones colisionaron en el aire sobre Überlingen, Alemania, cobrando 71 vidas. "
            "En los últimos segundos, las computadoras anticolisión de a bordo dieron la orden correcta para salvarlos: "
            "uno debía subir y el otro bajar. Sin embargo, un controlador aéreo sobrecargado dio por radio la orden contraria. "
            "La tripulación del avión de pasajeros confió en la voz humana y desobedeció a la máquina, descendiendo hacia el avión "
            "de carga que también bajaba. Esta tragedia cambió para siempre la aviación civil: frente a una alerta crítica "
            "de seguridad automatizada, ningún ser humano puede revocar la instrucción del sistema de protección."
        ),
        "guionReel": "1 de julio de 2002: La colisión de Überlingen. Una orden humana contra el sistema automático anticolisión. La primacía absoluta del TCAS."
    },
    {
        "id": "2027-183",
        "fecha": "02 JULIO",
        "fechaPublicacion": "2027-07-02",
        "expediente": "#183 (2027)",
        "carpeta": "1994-07-02-vuelo-usair-1016-microburst-charlotte",
        "titular": "EL VIENTO QUE TUMBÓ EL AVIÓN: EL VUELO USAIR 1016",
        "palabraResaltada": "TUMBÓ",
        "subtitulo": "Microrráfaga severa durante maniobra de aproximación frustrada y retraso en el reconocimiento de la cizalladura.",
        "etiquetaImagen": "METEOROLOGÍA ADVERSA · WINDSHEAR",
        "tipoRiesgo": "Pérdida de Sustentación en Baja Cota y Fenómenos Convectivos",
        "parrafos": [
            "El 2 de julio de 1994, el vuelo 1016 de USAir, un McDonnell Douglas DC-9, se estrelló en un bosque durante una aproximación frustrada en medio de una tormenta eléctrica severa en el Aeropuerto Internacional de Charlotte/Douglas, Carolina del Norte. Fallecieron 37 personas.",
            "Durante el descenso final, la aeronave ingresó en una microrráfaga convectiva extrema que produjo una brusca variación de la velocidad del viento, pasando rápidamente de un fuerte viento de frente que aumentó momentáneamente la sustentación a una colosal corriente descendente y viento de cola que desplomó el avión.",
            "La investigación de la NTSB determinó que los pilotos tardaron en reconocer la severidad de la cizalladura de viento y que la torre de control no transmitió oportunamente los datos de radares meteorológicos. El accidente obligó a la instalación del radar meteorológico terminal Doppler (TDWR) en los principales aeropuertos comerciales."
        ],
        "puntosClave": [
            "Impacto aerodinámico de microrráfagas convectivas violentas que colapsan la sustentación en fases críticas de vuelo.",
            "Retraso en la aplicación del procedimiento de escape de cizalladura de viento con máxima potencia de motores.",
            "Falta de comunicación inmediata en tiempo real entre los controladores y la tripulación sobre tormentas en desarrollo.",
            "Despliegue normativo obligatorio de radares meteorológicos avanzados Doppler y entrenamiento en simulador de windshear."
        ],
        "pregunta": "¿Están sus equipos operativos entrenados para abortar maniobras críticas inmediatamente ante indicios de fenómenos climáticos extremos?",
        "fuente": "National Transportation Safety Board (NTSB) Aircraft Accident Report NTSB/AAR-95/03",
        "guionLargo": (
            "El 2 de julio de 1994, el vuelo 1016 de USAir se estrelló al intentar aterrizar bajo una tormenta en Charlotte, causando 37 muertes. "
            "El avión fue atrapado por una microrráfaga: una violenta corriente de aire descendente que primero infló las alas con viento "
            "de frente y de inmediato se convirtió en un feroz viento de cola que le arrancó toda la sustentación a pocos metros del suelo. "
            "Los pilotos no reconocieron el fenómeno a tiempo para aplicar la potencia de escape. A raíz de este desastre, la industria aérea "
            "instaló radares meteorológicos Doppler en todo el mundo para predecir y advertir ráfagas antes de que un avión intente descender."
        ),
        "guionReel": "2 de julio de 1994: El vuelo USAir 1016 en Charlotte. Una microrráfaga invisible que derribó un avión. El valor del radar Doppler."
    },
    {
        "id": "2027-184",
        "fecha": "03 JULIO",
        "fechaPublicacion": "2027-07-03",
        "expediente": "#184 (2027)",
        "carpeta": "1970-07-03-accidente-vuelo-dan-air-1903-montseny",
        "titular": "IMPACTO EN LA NIEBLA: LA CATÁSTROFE DEL MONTSENY",
        "palabraResaltada": "MONTSENY",
        "subtitulo": "Vuelo contra el terreno por error de estima y falso reporte de posición: 112 vidas perdidas en el macizo catalán.",
        "etiquetaImagen": "CFIT · NAVEGACIÓN INSTRUMENTAL",
        "tipoRiesgo": "Vuelo Controlado Contra el Terreno y Verificación de Rumbo",
        "parrafos": [
            "El 3 de julio de 1970, el vuelo 1903 de Dan-Air, un de Havilland Comet que realizaba un vuelo chárter entre Manchester y Barcelona con 112 personas a bordo, se estrelló en la vertiente noreste del macizo del Montseny en Cataluña, España. No hubo supervivientes.",
            "Al aproximarse al aeropuerto de El Prat bajo densas capas de nubes y sin visión de tierra, los pilotos sufrieron un error de navegación por estima. Al realizar un viraje, reportaron erróneamente sobrevolar el radiofaro de Sabadell cuando en realidad se encontraban a más de 50 kilómetros al norte, sobre terreno montañoso.",
            "El controlador aéreo militar en funciones, al ver un eco no identificado cerca de Sabadell, asumió que correspondía al Comet y autorizó el descenso a 2.800 pies. El avión impactó a plena velocidad contra una cresta rocosa a 3.800 pies de altura. El accidente forzó la modernización de los radares civiles secundarios y protocolos estrictos de verificación cruzada de altitud mínima de sector."
        ],
        "puntosClave": [
            "Vuelo controlado contra el terreno (CFIT) debido a navegación por estima imprecisa en condiciones instrumentales.",
            "Asunción errónea de identidad de eco radar por parte del control de aproximación sin interrogación secundaria de transpondedor.",
            "Autorización de descenso por debajo de la altitud mínima de seguridad (MSA) en zona con orografía montañosa prominente.",
            "Obligación internacional de cartas de aproximación con altitudes mínimas de radar y modernización de equipos SSR."
        ],
        "pregunta": "¿Verifican sus supervisores la posición real de campo antes de autorizar maniobras basadas únicamente en presunciones o reportes verbales?",
        "fuente": "Comisión de Investigación de Accidentes e Incidentes de Aviación Civil (CIAIAC) & UK Department of Trade",
        "guionLargo": (
            "El 3 de julio de 1970, un avión de pasajeros inglés con 112 personas chocó de frente contra las cumbres nubladas del Montseny en España. "
            "La tripulación calculó mal su posición en la niebla y avisó por radio que ya estaba cerca del mar, cuando aún cruzaba la cordillera. "
            "El controlador en tierra vio una mancha en su pantalla, creyó que era ellos y les autorizó bajar a ochocientos metros de altura. "
            "El avión impactó la montaña a toda velocidad. Esta tragedia demostró el peligro mortal de las suposiciones: en operaciones críticas, "
            "jamás se autoriza una maniobra sin confirmar la ubicación exacta con instrumentos verificados y redundantes."
        ),
        "guionReel": "3 de julio de 1970: La catástrofe del Montseny. Un error de posición en la niebla y una orden fatal de descenso. 112 vidas perdidas."
    },
    {
        "id": "2027-185",
        "fecha": "04 JULIO",
        "fechaPublicacion": "2027-07-04",
        "expediente": "#185 (2027)",
        "carpeta": "1944-07-04-explosion-carguero-municion-puerto-aarhus",
        "titular": "LA ONDA DE CHOQUE EN EL MUELLE: EL DESASTRE DE AARHUS",
        "palabraResaltada": "MUELLE",
        "subtitulo": "Detonación de 800 toneladas de munición y explosivos militares en puerto civil: destrucción del frente marítimo.",
        "etiquetaImagen": "EXPLOSIVOS · SEGURIDAD PORTUARIA",
        "tipoRiesgo": "Manipulación Portuaria de Sustancias de Alto Riesgo y Zonas de Exclusión",
        "parrafos": [
            "El 4 de julio de 1944, en el puerto de Aarhus, Dinamarca, el carguero Vorwärts, cargado con más de 800 toneladas de munición pesada y explosivos industriales, explotó violentamente durante maniobras de manipulación en el muelle. Murieron 39 personas y cientos resultaron heridas, arrasando almacenes portuarios y dañando la ciudad entera.",
            "La manipulación de cargas explosivas se realizaba sin las medidas de distanciamiento ni barreras de amortiguación necesarias, en muelles abiertos y junto a depósitos civiles de combustible, violando las precauciones mínimas de segregación de materias peligrosas.",
            "La onda expansiva lanzó esquirlas de acero y bloques de hormigón a más de tres kilómetros de distancia. El evento se convirtió en un caso histórico fundamental para el diseño de terminales portuarias especializadas, distancias de separación según tablas de cantidad-distancia y el posterior Código Marítimo Internacional de Mercancías Peligrosas (IMDG)."
        ],
        "puntosClave": [
            "Almacenamiento y estiba de material explosivo de alto poder sin segregación respecto a infraestructuras civiles y combustibles.",
            "Violación de los límites de masa neta de materia explosiva permitida en muelles convencionales.",
            "Ausencia de planes de contingencia para evacuación inmediata de trabajadores portuarios ante incidentes de ignición inicial.",
            "Bases fundacionales para las tablas de cantidad-distancia de seguridad en depósitos y terminales de carga clasificada."
        ],
        "pregunta": "¿Respeta su instalación portuaria o logística las distancias de separación obligatorias al almacenar o manipular materiales altamente reactivos?",
        "fuente": "Danish Maritime Authority & International Maritime Dangerous Goods (IMDG) Code Historical Archives",
        "guionLargo": (
            "El 4 de julio de 1944, el puerto danés de Aarhus fue devastado por la explosión de ochocientas toneladas de munición a bordo de un carguero. "
            "La detonación mató a 39 personas, destrozó decenas de almacenes y arrojó planchas de acero a varios kilómetros de distancia. "
            "El cargamento se estaba manipulando sin guardar distancia alguna de depósitos de combustible y poblaciones cercanas, como si fuera "
            "carga común. Este siniestro impulsó las normativas portuarias modernas que hoy exigen muelles aislados, límites estrictos de tonelaje "
            "y zonas de amortiguamiento para sustancias explosivas."
        ),
        "guionReel": "4 de julio de 1944: La explosión del puerto de Aarhus. Ochocientas toneladas de munición detonadas en el muelle. Seguridad portuaria."
    },
    {
        "id": "2027-186",
        "fecha": "05 JULIO",
        "fechaPublicacion": "2027-07-05",
        "expediente": "#186 (2027)",
        "carpeta": "1938-07-05-explosion-mina-carbon-markham-colliery",
        "titular": "EL FRENTE DE LLAMA SUBTERRÁNEO: LA MINA MARKHAM",
        "palabraResaltada": "SUBTERRÁNEO",
        "subtitulo": "Ignición de grisú que levantó y propagó una explosión masiva de polvo de carbón: 79 mineros fallecidos.",
        "etiquetaImagen": "MINERÍA · POLVO DE CARBÓN",
        "tipoRiesgo": "Atmósferas Explosivas Subterráneas y Supresión Pasiva de Llamas",
        "parrafos": [
            "El 5 de julio de 1938, en la mina de carbón Markham Colliery en Derbyshire, Inglaterra, se desató una violenta explosión subterránea en el filón Blackshale a más de 500 metros de profundidad. Fallecieron 79 trabajadores y 40 quedaron gravemente lesionados.",
            "La investigación oficial determinó que una pequeña acumulación de gas metano (grisú) cerca del frente de arranque fue encendida por una chispa mecánica provocada por el descarrilamiento de vagonetas de transporte. La onda de choque inicial levantó nubes de polvo de carbón depositadas en el suelo de las galerías.",
            "Al entrar en suspensión, el polvo fino de carbón ardió como combustible secundario, transformando una llamarada localizada en una explosión catastrófica en cadena que recorrió miles de metros de túneles. El desastre obligó a implementar barreras pasivas de polvo de piedra caliza (stone-dusting) y sistemas de dispersión de agua para extinguir frentes de combustión."
        ],
        "puntosClave": [
            "Mecanismo en dos fases: ignición inicial de gas metano seguida por explosión generalizada de polvo de carbón en suspensión.",
            "Acumulación excesiva de polvo combustible en las calzadas y galerías de acarreo sin neutralización continua con material inerte.",
            "Mantenimiento deficiente de sistemas de transporte sobre rieles que generaron chispas mecánicas por fricción metal-roca.",
            "Estandarización legal de barreras pasivas de caliza pesada y muestreo obligatorio de incombustibilidad en minas subterráneas."
        ],
        "pregunta": "¿Realiza su planta limpiezas rigurosas de polvo fino combustible acumulado sobre vigas y tuberías elevadas para evitar explosiones secundarias?",
        "fuente": "UK Mines Department Report on the Causes of and Circumstances Attending the Explosion at Markham No. 1 Colliery (Cmd. 5849, 1938)",
        "guionLargo": (
            "El 5 de julio de 1938, 79 mineros perdieron la vida en la mina Markham de Inglaterra tras una terrible explosión bajo tierra. "
            "Todo comenzó con una pequeña chispa provocada por una vagoneta descarrilada que encendió una bolsa de gas metano. Pero lo que "
            "destruyó la mina no fue el gas, sino el polvo de carbón acumulado en el suelo: la primera onda de aire lo levantó en una nube "
            "negra que detonó de inmediato a lo largo de kilómetros de galerías. Desde entonces, la minería aprendió que el polvo en reposo "
            "es una mecha esperando arder, exigiendo neutralizarlo permanentemente con roca pulverizada incombustible."
        ),
        "guionReel": "5 de julio de 1938: La explosión en la mina Markham Colliery. Una chispa mecánica y la detonación mortal del polvo de carbón."
    },
    {
        "id": "2027-187",
        "fecha": "06 JULIO",
        "fechaPublicacion": "2027-07-06",
        "expediente": "#187 (2027)",
        "carpeta": "2013-07-06-accidente-vuelo-asiana-airlines-214-san-francisco",
        "titular": "LA TRAMPA DE LA AUTOMATIZACIÓN: EL VUELO ASIANA 214",
        "palabraResaltada": "AUTOMATIZACIÓN",
        "subtitulo": "Aproximación desestabilizada y falsa creencia de que el acelerador automático mantenía la velocidad mínima.",
        "etiquetaImagen": "FACTORES HUMANOS · AUTOTHRROTTLE",
        "tipoRiesgo": "Complacencia Tecnológica y Pérdida de Conciencia del Modo de Vuelo",
        "parrafos": [
            "El 6 de julio de 2013, el vuelo 214 de Asiana Airlines, un Boeing 777-200ER que volaba desde Seúl, impactó contra el rompeolas al final de la pista 28L en el Aeropuerto Internacional de San Francisco. El tren de aterrizaje y la sección de cola se desprendieron violentamente; tres adolescentes fallecieron y 187 ocupantes resultaron heridos.",
            "Con el sistema de aterrizaje por instrumentos (ILS) fuera de servicio por obras en la pista, los pilotos debieron realizar una aproximación visual. La aeronave descendía demasiado alto y rápido. Para forzar el descenso, el piloto seleccionó un modo del piloto automático (FLCH SPD) que redujo los motores a ralentí y desconectó la protección activa de velocidad sin que la tripulación lo notara.",
            "Los pilotos asumieron que el autothrottle mantendría automáticamente la velocidad de aproximación de 137 nudos. La velocidad cayó hasta 103 nudos, perdiendo sustentación a escasos metros del agua. La NTSB concluyó que la complacencia hacia los automatismos y la falta de monitoreo manual de los instrumentos de vuelo fueron las causas primarias del desastre."
        ],
        "puntosClave": [
            "Falsa creencia de que el autothrottle mantenía la velocidad mínima estando en modo 'retención' (HOLD).",
            "Aproximación visual no estabilizada que no fue abortada a tiempo según la política corporativa de aproximación frustrada.",
            "Degradación de las habilidades básicas de pilotaje manual debido a la dependencia crónica del vuelo computarizado.",
            "Cultura de cabina con barreras jerárquicas que inhibieron al copiloto de tomar los mandos antes de los últimos 3 segundos."
        ],
        "pregunta": "¿Dependen sus operadores en exceso de controles automáticos sin verificar activamente los parámetros clave en el tablero de campo?",
        "fuente": "National Transportation Safety Board (NTSB) Accident Report NTSB/AAR-14/01",
        "guionLargo": (
            "El 6 de julio de 2013, un Boeing 777 de Asiana Airlines chocó contra el rompeolas en San Francisco antes de tocar pista. "
            "El avión venía descendiendo mal y los pilotos creían ciegamente que la computadora de abordo estaba acelerando los motores "
            "para mantener la velocidad de seguridad. Sin embargo, un cambio en los modos del piloto automático había dejado los motores "
            "en ralentí. Nadie miró el velocímetro hasta que sonó la alarma de entrada en pérdida a punto de estrellarse. Esta tragedia "
            "demostró que ninguna automatización reemplaza la vigilancia humana: un operador nunca debe asumir que una máquina lo está protegiendo."
        ),
        "guionReel": "6 de julio de 2013: El accidente del vuelo Asiana 214 en San Francisco. La trampa de asumir que la computadora mantenía el motor."
    },
    {
        "id": "2027-188",
        "fecha": "07 JULIO",
        "fechaPublicacion": "2027-07-07",
        "expediente": "#188 (2027)",
        "carpeta": "2005-07-07-atentados-metro-londres-evacuacion-tuneles",
        "titular": "ATRAPADOS A TREINTA METROS: LOS TÚNELES DEL 7 DE JULIO",
        "palabraResaltada": "TREINTA",
        "subtitulo": "Evacuación masiva de emergencia en infraestructuras subterráneas de vía única, gestión de humos y corte eléctrico.",
        "etiquetaImagen": "ESPACIOS CONFINADOS · EMERGENCIAS",
        "tipoRiesgo": "Gestión de Evacuación en Subsuelo Profundo y Coordinación de Rescate",
        "parrafos": [
            "El 7 de julio de 2005, una serie de ataques con explosivos en la red del Metro de Londres y un autobús urbano causó la muerte de 52 personas y más de 700 heridos en estaciones subterráneas profundas como Russell Square, Edgware Road y Aldgate.",
            "Más allá de la naturaleza delictiva, el evento representó uno de los mayores desafíos de rescate y seguridad humana en espacios confinados de la historia moderna. Cientos de personas quedaron atrapadas en vagones destruidos dentro de túneles victorianos de vía única a más de 30 metros de profundidad, sin iluminación, con altísimas temperaturas y densas humaredas.",
            "Los equipos de rescate enfrentaron la dificultad extrema de confirmar el corte efectivo de tracción del tercer riel electrificado a 630 voltios antes de pisar las vías, así como la falta de cobertura de radio comunicaciones entre bomberos y policías bajo tierra. El análisis posterior revolucionó los protocolos mundiales de ventilación de humos y comunicaciones subterráneas Airwave."
        ],
        "puntosClave": [
            "Retos extremos de evacuación en túneles de sección estrecha con distancias superiores a 500 metros hasta el pozo de salida.",
            "Verificación urgente de consignación y desenergización de líneas de alta tensión para permitir el ingreso de brigadistas.",
            "Inoperatividad de sistemas de radiocomunicación tradicionales en cavernas profundas y necesidad de redes repetidoras subterráneas.",
            "Protocolos unificados de triaje prehospitalario en puntos de entrada restringida (triage sieve and sort)."
        ],
        "pregunta": "¿Garantizan sus planes de emergencia que los rescatistas puedan comunicarse y desenergizar fuentes de poder antes de ingresar a túneles o sótanos?",
        "fuente": "London Assembly 7 July Review Committee Report & Health and Safety Executive (HSE UK)",
        "guionLargo": (
            "El 7 de julio de 2005, tres detonaciones destrozaron trenes del metro de Londres a más de treinta metros de profundidad, matando a 52 personas. "
            "En medio de la oscuridad total, humo denso y calor asfixiante, cientos de pasajeros debieron ser evacuados por túneles estrechos de vía única. "
            "El rescate se vio retrasado porque los bomberos no podían confirmar si el tercer riel de 600 voltios aún tenía corriente y las radios de emergencia "
            "no funcionaban bajo tierra. Las lecciones de esta catástrofe obligaron a rediseñar los túneles urbanos con sistemas de radio subterráneos, "
            "ventilación forzada de humos y protocolos inmediatos de corte eléctrico para salvar vidas en espacios confinados."
        ),
        "guionReel": "7 de julio de 2005: Rescate subterráneo tras los ataques en el metro de Londres. Desafíos de evacuación y corte eléctrico a 30 metros."
    },
    {
        "id": "2027-189",
        "fecha": "08 JULIO",
        "fechaPublicacion": "2027-07-08",
        "expediente": "#189 (2027)",
        "carpeta": "1965-07-08-accidente-vuelo-canadian-pacific-21-dc6",
        "titular": "FRACTURA EN EL EMPENAJE: EL VUELO CANADIAN PACIFIC 21",
        "palabraResaltada": "EMPENAJE",
        "subtitulo": "Pérdida de la sección de cola en vuelo de crucero y ruptura del timón: análisis forense de restos aéreos.",
        "etiquetaImagen": "INTEGRIDAD ESTRUCTURAL · INVESTIGACIÓN",
        "tipoRiesgo": "Pérdida Catastrófica de Mandos de Vuelo e Integridad Estructural",
        "parrafos": [
            "El 8 de julio de 1965, el vuelo 21 de Canadian Pacific Air Lines, un cuatrimotor Douglas DC-6B que cubría la ruta entre Vancouver y Whitehorse con 52 ocupantes a bordo, sufrió una desintegración catastrófica en pleno vuelo estrellándose en un bosque remoto cerca de 100 Mile House, Columbia Británica. No hubo supervivientes.",
            "Mientras volaba en aire en calma a 9.000 pies, testigos en tierra escucharon un estampido seco y vieron desprenderse la sección de cola completa, incluyendo el empenaje y los timones vertical y horizontal, cayendo el fuselaje sin ningún control.",
            "La investigación técnica reconstruyó minuciosamente los restos del avión en un hangar militar, descubriendo deformaciones petaloideas hacia afuera en el compartimento de equipaje trasero provocadas por una detonación que fracturó las cuadernas maestras. El caso fijó estándares pioneros de reconstrucción física de fragmentos y peritaje de fatiga e impactos explosivos."
        ],
        "puntosClave": [
            "Pérdida súbita e irreversible del control de cabeceo y guiñada por separación física de superficies de control aerodinámico.",
            "Metodología pionera de reconstrucción tridimensional de restos metálicos para identificar el punto inicial de falla.",
            "Análisis metalúrgico de microestructuras de fractura por tracción de choque vs fractura por fatiga de material.",
            "Diseño de mamparos reforzados y monitoreo de accesos de carga para proteger elementos estructurales primarios de aeronaves."
        ],
        "pregunta": "¿Cuenta su programa de mantenimiento con metodologías forenses para determinar con precisión la causa raíz tras una fractura mecánica crítica?",
        "fuente": "Department of Transport Canada & Royal Canadian Mounted Police (RCMP) Accident Investigation Report (1965)",
        "guionLargo": (
            "El 8 de julio de 1965, un avión comercial con 52 personas a bordo se desintegró en el aire sobre los bosques de Canadá. "
            "En medio de un vuelo tranquilo, la cola del avión se desprendió por completo, haciendo que la nave cayera en picada "
            "sin posibilidad de maniobra. Para entender lo sucedido, los peritos recogieron miles de piezas diminutas en la nieve "
            "y reconstruyeron todo el fuselaje como un rompecabezas gigante en un hangar. Esa minuciosa reconstrucción descubrió "
            "el punto exacto donde falló la estructura, estableciendo las técnicas científicas modernas de investigación de accidentes "
            "que hoy permiten descubrir por qué colapsa una máquina."
        ),
        "guionReel": "8 de julio de 1965: El desastre del vuelo Canadian Pacific 21. La separación de la cola en pleno vuelo y el peritaje reconstructivo."
    },
    {
        "id": "2027-190",
        "fecha": "09 JULIO",
        "fechaPublicacion": "2027-07-09",
        "expediente": "#190 (2027)",
        "carpeta": "1982-07-09-accidente-vuelo-pan-am-759-kenner",
        "titular": "EL DESPLOME EN EL DESPEGUE: LA TRAGEDIA DEL PAN AM 759",
        "palabraResaltada": "DESPLOME",
        "subtitulo": "Microrráfaga severa a baja altitud tras rotación en pista: 153 víctimas fatales e impulso del sistema LLWAS.",
        "etiquetaImagen": "WINDSHEAR · SISTEMAS LLWAS",
        "tipoRiesgo": "Pérdida de Sustentación en Carrera de Despegue y Detección Meteorológica",
        "parrafos": [
            "El 9 de julio de 1982, el vuelo 759 de Pan American World Airways, un Boeing 727-200 que despegaba del Aeropuerto Internacional de Nueva Orleans con destino a Las Vegas, se desplomó menos de 30 segundos después de levantar vuelo, estrellándose contra un barrio residencial de Kenner, Luisiana. Murieron las 145 personas en el avión y 8 vecinos en tierra.",
            "La aeronave despegó a través de una célula de tormenta en rápida intensificación sobre el extremo este de la pista. A apenas 45 metros de altura, el avión se encontró de golpe con una corriente descendente violenta combinada con un rápido viento de cola de más de 40 nudos provocado por una microrráfaga (microburst).",
            "A pesar de que los pilotos mantuvieron la actitud de cabeceo requerida y máxima potencia de despegue, la rápida pérdida de velocidad aerodinámica relativa hizo que el avión descendiera inexorablemente chocando con copas de árboles y viviendas. La NTSB dictaminó que la tecnología anemométrica existente en el aeropuerto era incapaz de alertar a tiempo a los pilotos, forzando la modernización radical del sistema de alerta de cizalladura LLWAS."
        ],
        "puntosClave": [
            "Incapacidad física de un reactor comercial para remontar el vuelo frente a corrientes descendentes superiores a 2.000 pies por minuto.",
            "Desfase temporal insalvable entre las lecturas anemométricas periféricas convencionales y la realidad del gradiente de viento en pista.",
            "Desarrollo e instalación universal obligatoria del sistema Low-Level Windshear Alert System (LLWAS) de segunda generación.",
            "Incorporación obligatoria del entrenamiento de escape de cizalladura de viento en todos los programas de certificación de pilotos."
        ],
        "pregunta": "¿Dispone su operación de instrumentación con alarmas automáticas en tiempo real para suspender tareas críticas al cambiar súbitamente las condiciones?",
        "fuente": "National Transportation Safety Board (NTSB) Aircraft Accident Report NTSB/AAR-83/02",
        "guionLargo": (
            "El 9 de julio de 1982, un Boeing 727 de Pan Am apenas logró elevarse unos metros en Nueva Orleans antes de caer sobre un vecindario, "
            "matando a 153 personas. Una violenta corriente de viento descendente invisible aplastó el avión contra el suelo sin darle a la tripulación "
            "tiempo de reaccionar, a pesar de que los motores estaban a máxima potencia. Los instrumentos del aeropuerto no habían detectado el peligro "
            "a tiempo. Esta catástrofe aceleró la creación del sistema de detección de cizalladura de viento que hoy en día monitorea el aire alrededor "
            "de las pistas en tiempo real, impidiendo despegues cuando hay ráfagas descendentes letales."
        ),
        "guionReel": "9 de julio de 1982: La tragedia del vuelo Pan Am 759 en Kenner. Un avión aplastado por el viento tras despegar. El nacimiento del LLWAS."
    },
    {
        "id": "2027-191",
        "fecha": "10 JULIO",
        "fechaPublicacion": "2027-07-10",
        "expediente": "#191 (2027)",
        "carpeta": "1968-07-10-descarrilamiento-vagon-cloro-transporte-quimico",
        "titular": "LA NUBE AMARILLA EN LAS VÍAS: LA FUGA DE CLORO DE CHICAGO",
        "palabraResaltada": "AMARILLA",
        "subtitulo": "Perforación de vagón cisterna presurizado por cabalgamiento de acople y origen de los blindajes para gases tóxicos.",
        "etiquetaImagen": "TRANSPORTE FERROVIARIO · TOXICIDAD AGUDA",
        "tipoRiesgo": "Pérdida de Contención en Tránsito y Protección Pasiva de Cisternas",
        "parrafos": [
            "El 10 de julio de 1968, durante maniobras de maniobra y clasificación en una playa ferroviaria en el área metropolitana de Chicago, un vagón cisterna cargado con 55 toneladas de cloro licuado fue perforado en su cabezal frontal por el acople de un vagón adyacente durante un violento descarrilamiento e impacto.",
            "La rotura liberó instantáneamente un chorro de cloro gaseoso denso y amarillento que formó una nube tóxica a nivel del suelo, obligando a evacuar de urgencia a más de 3.000 residentes y enviando a cientos de personas al hospital por edema pulmonar e irritación cáustica de vías respiratorias.",
            "El accidente puso en evidencia la vulnerabilidad de las cabezas redondeadas de los vagones cisterna ante el fenómeno de 'cabalgamiento de acoples' (coupler override). Dio origen a las regulaciones federales DOT-105 que exigieron escudos deflectores blindados de acero (head shields), acoples de seguridad de doble estante (shelf couplers) y chaquetas de aislamiento térmico obligatorio."
        ],
        "puntosClave": [
            "Perforación de recipiente a presión por impacto directo de gancho de acople durante descarrilamiento en patio de maniobras.",
            "Propagación a ras de suelo de gas tóxico por inhalación (TIH) más pesado que el aire afectando a núcleos urbanos vecinos.",
            "Implementación mandatoria de enganches 'shelf couplers' para evitar que los vagones se desprendan verticalmente y pinchen tanques.",
            "Exigencia de blindajes frontales (head shields) capaces de absorber impactos cinéticos sin perforación de la camisa interna."
        ],
        "pregunta": "¿Están protegidas las boquillas y cabezales de sus recipientes a presión móviles contra colisiones o impactos mecánicos directos?",
        "fuente": "Federal Railroad Administration (FRA) Hazardous Materials Division & NTSB Safety Recommendations R-71",
        "guionLargo": (
            "El 10 de julio de 1968, un choque de trenes en una playa de maniobras de Chicago perforó un vagón cisterna cargado de cloro líquido. "
            "Una densa nube tóxica de color amarillo cubrió los barrios vecinos, provocando la evacuación urgente de miles de personas e intoxicaciones graves. "
            "El tanque fue atravesado como manteca por el enganche del vagón que iba adelante al montarse encima durante el impacto. "
            "A partir de este siniestro, la normativa internacional obligó a blindar los frentes de los vagones cisterna con placas de acero especiales "
            "y enganches de seguridad diseñados para que jamás vuelvan a perforar un tanque en un descarrilamiento."
        ),
        "guionReel": "10 de julio de 1968: Fuga masiva de cloro en Chicago. La perforación de una cisterna de gas tóxico y los blindajes ferroviarios obligatorios."
    },
    {
        "id": "2027-192",
        "fecha": "11 JULIO",
        "fechaPublicacion": "2027-07-11",
        "expediente": "#192 (2027)",
        "carpeta": "1978-07-11-catastrofe-los-alfaques-propileno-bleve",
        "titular": "LA ONDA TÉRMICA EN EL CAMPING: LA CATÁSTROFE DE LOS ALFAQUES",
        "palabraResaltada": "ALFAQUES",
        "subtitulo": "Sobrellenado de cisterna sin válvula de alivio, expansión hidráulica de propileno licuado y explosión BLEVE.",
        "etiquetaImagen": "BLEVE · TRANSPORTE PELIGROSO (ADR)",
        "tipoRiesgo": "Sobrepresión Hidráulica por Dilatación Térmica y Rutas Peligrosas",
        "parrafos": [
            "El 11 de julio de 1978, frente al camping Los Alfaques en Alcanar, Tarragona, España, un camión cisterna cargado con propileno licuado sufrió una explosión catastrófica de tipo BLEVE (Boiling Liquid Expanding Vapor Explosion) que desató una colosal bola de fuego de cientos de metros de diámetro. Murieron 217 personas y más de 200 sufrieron quemaduras de máxima gravedad.",
            "El camión había sido sobrecargado en la refinería de Enpetrol con 23 toneladas de propileno, superando en un 20% la capacidad máxima legal de la cisterna de acero. Además, la cisterna no contaba con válvula de seguridad de alivio de presión. Al circular bajo el ardiente sol del mediodía mediterráneo, el líquido se calentó y dilató.",
            "Al no haber cámara de vapor libre en el tanque, la dilatación térmica generó una sobrepresión hidráulica masiva que reventó el casco de acero a lo largo de su costura longitudinal. El propileno sobrecalentado se evaporó súbitamente e inflamó al instante. La tragedia transformó el Acuerdo ADR, prohibió el tránsito de materias peligrosas por travesías urbanas e hizo obligatorias las válvulas de alivio y limitadores de llenado."
        ],
        "puntosClave": [
            "Sobrellenado crítico de cisterna de gas licuado que eliminó el volumen de expansión de vapor de seguridad (ullage).",
            "Inexistencia de válvulas de alivio de presión en el diseño del tanque por temor a escapes menores en túneles.",
            "Rotura frágil por sobrepresión hidrostática pura debida a dilatación térmica del fluido al sol.",
            "Reforma estructural del Acuerdo Europeo ADR: desvío obligatorio de camiones cisterna por autopistas y válvulas de alivio mandatorias."
        ],
        "pregunta": "¿Se controla y bloquea de forma redundante el nivel máximo de llenado en sus operaciones de carga de camiones cisterna para evitar sobrepresión hidráulica?",
        "fuente": "Tribunal Supremo de España (Sentencia Caso Los Alfaques, 1982) & ADR European Agreement on Dangerous Goods",
        "guionLargo": (
            "El 11 de julio de 1978, una bola de fuego gigante arrasó el camping Los Alfaques en España, cobrando la vida de 217 personas. "
            "Un camión cisterna cargado con gas propileno estalló en una explosión BLEVE devastadora mientras pasaba frente a la playa. "
            "En la planta de llenado habían cargado casi cuatro toneladas de más, sin dejar espacio vacío dentro del tanque. Al viajar bajo "
            "el sol abrasador, el gas líquido se dilató con el calor hasta que la presión reventó las paredes de acero como un globo. "
            "Esta tragedia obligó a instalar válvulas de seguridad obligatorias y prohibió que camiones con sustancias peligrosas crucen zonas pobladas."
        ),
        "guionReel": "11 de julio de 1978: La catástrofe de Los Alfaques. Sobrellenado de propileno, dilatación térmica y una devastadora explosión BLEVE."
    },
    {
        "id": "2027-193",
        "fecha": "12 JULIO",
        "fechaPublicacion": "2027-07-12",
        "expediente": "#193 (2027)",
        "carpeta": "1995-07-12-incendio-formosa-plastics-point-comfort-etileno",
        "titular": "LA FUGA EN EL COLECTOR: EL INCENDIO DE FORMOSA PLASTICS",
        "palabraResaltada": "COLECTOR",
        "subtitulo": "Ruptura de tubería de hidrocarburos durante maniobras de trasvase en tren petroquímico y espaciamiento de plantas.",
        "etiquetaImagen": "SEGURIDAD DE PROCESOS (PSM) · PETROQUÍMICA",
        "tipoRiesgo": "Pérdida de Contención en Alta Presión y Diseño de Redes de Antorcha",
        "parrafos": [
            "El 12 de julio de 1995, en el complejo petroquímico de Formosa Plastics en Point Comfort, Texas, se produjo una masiva fuga e incendio de etileno e hidrocarburos inflamables en la unidad de olefinas. Varios trabajadores resultaron con quemaduras graves y la planta sufrió daños estructurales multimillonarios.",
            "El siniestro ocurrió durante maniobras de purga y aislamiento en una línea de derivación conectada al colector principal de alta presión. Una válvula de retención defectuosa y una sobrepresión no controlada provocaron la ruptura frágil de un codo de tubería que no cumplía con los espesores mínimos requeridos por corrosión interna.",
            "La nube de gas etileno encontró de inmediato una fuente de ignición en un calentador adyacente debido a la falta de distanciamiento seguro entre unidades de proceso. El informe de OSHA evidenció deficiencias en los análisis de riesgos de procesos (PHA) y la falta de sistemas de corte rápido por control remoto en líneas troncales."
        ],
        "puntosClave": [
            "Ruptura catastrófica de tubería de hidrocarburo por adelgazamiento de pared no detectado en inspección NDT.",
            "Cercanía peligrosa entre colectores de gas a alta presión y calentadores a llama abierta sin barreras cortafuego.",
            "Incapacidad de aislar el flujo de hidrocarburo por carencia de válvulas de corte de emergencia (ESDV) de accionamiento remoto.",
            "Revisión obligatoria de los Análisis de Riesgos de Procesos (PHA) para instalaciones de olefinas bajo la norma OSHA 1910.119."
        ],
        "pregunta": "¿Tienen sus colectores de proceso válvulas de aislamiento remoto (ESDV) que puedan activarse desde un lugar seguro si se produce una fuga?",
        "fuente": "Occupational Safety and Health Administration (OSHA) Process Safety Investigation & Chemical Safety Archives",
        "guionLargo": (
            "El 12 de julio de 1995, una violenta fuga de gas etileno desató un gigantesco incendio en el complejo petroquímico de Formosa Plastics en Texas. "
            "Durante unas maniobras de purga, un codo de tubería desgastado no soportó la presión interna y se partió, arrojando una enorme nube "
            "inflamable directo hacia un horno encendido que estaba a pocos metros. Los operarios no pudieron cerrar el paso del gas porque las válvulas "
            "manuales estaban dentro del fuego. El accidente remarcó la importancia vital de mantener distancias seguras entre equipos y contar con válvulas "
            "de corte remoto que puedan aislar una fuga en segundos desde un panel de control protegido."
        ),
        "guionReel": "12 de julio de 1995: Incendio petroquímico en Formosa Plastics. Tuberías desgastadas y la necesidad de válvulas de corte remoto."
    },
    {
        "id": "2027-194",
        "fecha": "13 JULIO",
        "fechaPublicacion": "2027-07-13",
        "expediente": "#194 (2027)",
        "carpeta": "1977-07-13-gran-apagon-nueva-york-colapso-red-electrica",
        "titular": "LA CIUDAD A OSCURAS: EL GRAN APAGÓN DE NUEVA YORK DE 1977",
        "palabraResaltada": "OSCURAS",
        "subtitulo": "Caída en cascada de líneas de alta tensión por rayos, fallas de telemetría y retraso en el deslastre manual de carga.",
        "etiquetaImagen": "DISTRIBUCIÓN ELÉCTRICA · CONFIABILIDAD",
        "tipoRiesgo": "Colapso Sistémico en Redes Interconectadas y Deslastre de Carga",
        "parrafos": [
            "El 13 de julio de 1977, a las 20:37 horas, una serie de rayos impactó en subestaciones eléctricas clave de Consolidated Edison en Buchanan, Nueva York, disparando líneas de transmisión troncales de 345 kV. En menos de una hora, la ciudad entera de Nueva York y condados limítrofes quedaron a oscuras durante 25 horas.",
            "Tras el primer disparo de línea, los disyuntores no lograron reenganchar automáticamente. El flujo eléctrico se desvió bruscamente hacia otras líneas de transmisión interconectadas, sobrecargándolas de forma masiva. Los operadores en la sala de control central recibieron datos de telemetría corruptos e incoherentes que impidieron diagnosticar la magnitud del problema.",
            "Cuando se intentó desconectar carga manualmente mediante deslastre para equilibrar la generación y la demanda, ya era demasiado tarde: la frecuencia cayó por debajo de los límites críticos y los generadores se desconectaron automáticamente para protegerse de daños mecánicos. El colapso obligó al desarrollo de sistemas automáticos de deslastre por subfrecuencia (UFLS) y duplicidad de centros de control."
        ],
        "puntosClave": [
            "Efecto dominó de sobrecarga térmica en líneas de alta tensión tras la pérdida imprevista de alimentadores principales.",
            "Fallas en los sistemas SCADA y pérdida de visibilidad en tiempo real del estado de los interruptores de potencia.",
            "Retraso humano decisivo en la ejecución de cortes de carga de emergencia por falta de protocolos de deslastre automatizado.",
            "Implantación de esquemas de protección sistémica UFLS obligatorios por la NERC para evitar colapsos de área amplia."
        ],
        "pregunta": "¿Dispone su red eléctrica interna de esquemas de alivio y desconexión automática antes de que una sobrecarga colapse la subestación principal?",
        "fuente": "Federal Energy Regulatory Commission (FERC) Staff Report on the New York Blackout of July 13-14, 1977 & IEEE Power Engineering Review",
        "guionLargo": (
            "La noche del 13 de julio de 1977, un rayo en una subestación eléctrica desató el colapso total de la ciudad de Nueva York, dejándola a oscuras por 25 horas. "
            "Al caer la primera línea de alta tensión, la electricidad buscó otros caminos y sobrecargó los cables vecinos como fichas de dominó. En la sala de control, "
            "las pantallas mostraban datos confusos y los operadores tardaron demasiado en cortar el suministro a zonas secundarias para salvar el sistema. "
            "Cuando quisieron reaccionar, los generadores se apagaron solos para no quemarse. Desde aquel apagón histórico, las redes eléctricas cuentan con sistemas "
            "automáticos que desconectan circuitos en milisegundos para evitar que un problema local apague una región entera."
        ),
        "guionReel": "13 de julio de 1977: El gran apagón de Nueva York. Caída en cascada de alta tensión y la necesidad de desconexión automática de carga."
    },
    {
        "id": "2027-195",
        "fecha": "14 JULIO",
        "fechaPublicacion": "2027-07-14",
        "expediente": "#195 (2027)",
        "carpeta": "1991-07-14-descarrilamiento-cantara-loop-rio-sacramento",
        "titular": "EL RÍO MUERTO: EL DESASTRE TÓXICO DE CANTARA LOOP",
        "palabraResaltada": "MUERTO",
        "subtitulo": "Vuelco de vagón cisterna sin presión en curva cerrada y vertido de 72.000 litros de metam sodio en cuenca fluvial.",
        "etiquetaImagen": "MEDIO AMBIENTE · TRANSPORTE FERROVIARIO",
        "tipoRiesgo": "Contaminación Hídrica Masiva y Dinámica de Vías en Curva",
        "parrafos": [
            "El 14 de julio de 1991, un tren de carga de Southern Pacific descarriló en la pronunciada curva de Cantara Loop sobre el río Sacramento en California. Un vagón cisterna cayó directamente al cauce, rompiéndose y derramando más de 72.000 litros de metam sodio, un potente herbicida y fumigante de suelos.",
            "Al entrar en contacto con el agua fría del río, el agroquímico se descompuso rápidamente generando sulfuro de hidrógeno y metilisotiocianato, gases altamente tóxicos que exterminaron la totalidad de la vida acuática (millones de peces e invertebrados) a lo largo de 70 kilómetros de río y provocaron síntomas respiratorios en cientos de habitantes.",
            "La NTSB reveló que la combinación de vagones vacíos ligeros intercalados indebidamente con vagones pesados al final del convoy generó una fuerza lateral de empuje hacia el interior de la curva (fuerza de tracción de cuerda) que descarriló el tren. El accidente obligó a reclasificar los plaguicidas concentrados como mercancías peligrosas acuáticas y reforzó los límites de composición de trenes."
        ],
        "puntosClave": [
            "Fuerzas de cuerda (string-lining) que levantan vagones ligeros situados entre unidades pesadas en curvas de radio estrecho.",
            "Transporte de concentrados químicos altamente reactivos en vagones convencionales DOT-111 de pared simple sin armadura de impacto.",
            "Generación masiva de gases asfixiantes y neurotóxicos por hidrólisis química al entrar en contacto con agua fluvial.",
            "Establecimiento de normas estrictas de secuenciación y distribución de peso en la formación de trenes de carga pesada."
        ],
        "pregunta": "¿Están correctamente evaluadas las fuerzas mecánicas dinámicas al planificar la distribución y estiba de cargas peligrosas pesadas?",
        "fuente": "National Transportation Safety Board (NTSB) Railroad Accident Report NTSB/RAR-92/01 & California Department of Fish and Game",
        "guionLargo": (
            "El 14 de julio de 1991, un tren descarriló en una curva cerrada sobre el río Sacramento en California, dejando caer un vagón cisterna al agua. "
            "Se derramaron más de setenta mil litros de un potente pesticida que mató al instante toda la vida acuática a lo largo de setenta kilómetros de río. "
            "El descarrilamiento ocurrió porque armaron el tren mezclando vagones vacíos muy livianos entre vagones pesados, haciendo que al doblar en la curva "
            "la tensión de la carga tirara hacia adentro como una cuerda tensa y sacara las ruedas de las vías. Esta catástrofe demostró que el armado de cargas "
            "no es solo logística, sino física crítica donde un error de balance puede causar un desastre ecológico irremediable."
        ),
        "guionReel": "14 de julio de 1991: El vertido tóxico de Cantara Loop en California. Un error de distribución de peso que destruyó 70 km de río."
    },
    {
        "id": "2027-196",
        "fecha": "15 JULIO",
        "fechaPublicacion": "2027-07-15",
        "expediente": "#196 (2027)",
        "carpeta": "1986-07-15-subsidencia-elevacion-plataformas-ekofisk",
        "titular": "EL FONDO QUE SE HUNDIÓ: LA ELEVACIÓN DE EKOFISK",
        "palabraResaltada": "HUNDIÓ",
        "subtitulo": "Subsidencia del lecho marino por compactación del reservorio de tiza y la colosal maniobra de elevación hidráulica.",
        "etiquetaImagen": "OFFSHORE · GEOTECNIA ESTRUCTURAL",
        "tipoRiesgo": "Integridad Estructural Offshore y Monitoreo de Subsidencia",
        "parrafos": [
            "A mediados de julio de 1986, ingenieros de Phillips Petroleum confirmaron un fenómeno alarmante en el campo petrolero Ekofisk en el Mar del Norte: la extracción continua de gas y petróleo de los reservorios de tiza porosa había provocado el colapso microscópico de los poros de la roca, hundiendo el fondo marino entero más de tres metros.",
            "Las gigantescas plataformas marinas de acero y concreto habían perdido su distancia de seguridad (air gap) respecto a la superficie del mar, quedando sus cubiertas operativas expuestas a ser arrasadas por las olas centenarias de las tormentas invernales del Ártico.",
            "Para evitar el abandono del campo o un desastre estructural de proporciones bíblicas, se diseñó una de las mayores hazañas de la ingeniería mundial: en el verano de 1987, utilizando más de 100 gatos hidráulicos gigantes controlados por computadora, se elevaron seis plataformas interconectadas simultáneamente 6 metros de altura en un solo movimiento coordinado sin deformar los puentes de unión."
        ],
        "puntosClave": [
            "Fenómeno geomecánico de compactación de formaciones de tiza con deformación y subsidencia de la superficie del lecho marino.",
            "Reducción crítica del margen de francobordo (air gap) entre la parte inferior de las cubiertas y el nivel máximo de olas.",
            "Monitoreo batimétrico continuo y telemetría por satélite GPS de la deformación milimétrica del lecho oceánico.",
            "Hito de ingeniería preventiva: elevación hidráulica sincronizada de estructuras offshore de más de 40.000 toneladas."
        ],
        "pregunta": "¿Monitorea su empresa los asentamientos de suelo o variaciones estructurales a largo plazo en cimientos de equipos críticos?",
        "fuente": "Petroleum Safety Authority Norway (PSA) Historical Archives & Society of Petroleum Engineers (SPE 17882)",
        "guionLargo": (
            "En julio de 1986, los ingenieros de las plataformas petroleras de Ekofisk en el Mar del Norte descubrieron algo aterrador: "
            "el fondo del océano se estaba hundiendo bajo sus pies. Tras años de extraer hidrocarburos, la roca del subsuelo se compactó "
            "y el lecho marino descendió más de tres metros, dejando las plataformas a merced de olas gigantescas que podían barrerlas. "
            "Para salvar el complejo, se montó una operación titánica: instalaron más de cien gatos hidráulicos gigantes y elevaron simultáneamente "
            "seis plataformas completas seis metros en el aire sin romper una sola tubería. Ekofisk enseñó a la industria que la estabilidad "
            "de una estructura depende de entender las fuerzas invisibles del suelo que la sostiene."
        ),
        "guionReel": "15 de julio de 1986: La subsidencia del complejo petrolero Ekofisk. El lecho marino que se hundió y la elevación hidráulica de seis plataformas."
    },
    {
        "id": "2027-197",
        "fecha": "16 JULIO",
        "fechaPublicacion": "2027-07-16",
        "expediente": "#197 (2027)",
        "carpeta": "1999-07-16-colapso-grua-big-blue-miller-park-milwaukee",
        "titular": "EL GIGANTE EN EL VIENTO: EL COLAPSO DE LA GRÚA BIG BLUE",
        "palabraResaltada": "GIGANTE",
        "subtitulo": "Izaje de sección de techo de 450 toneladas bajo ráfagas de viento laterales superiores al límite de diseño: 3 fallecidos.",
        "etiquetaImagen": "IZAJES CRÍTICOS · CAPACIDAD Y VIENTO",
        "tipoRiesgo": "Estabilidad de Grúas Pesadas y Cargas de Viento Lateral",
        "parrafos": [
            "El 16 de julio de 1999, durante la construcción del estadio Miller Park en Milwaukee, Wisconsin, colapsó la grúa Lampson Transi-Lift 1500, apodada 'Big Blue', una de las grúas de pluma reticular más grandes del mundo con más de 170 metros de altura. Tres inspectores de hierro fallecieron cuando la cabina de observación suspendida fue aplastada.",
            "La grúa se encontraba izando una pesada sección de techo retráctil de 450 toneladas, con forma de abanico, que actuó aerodinámicamente como una vela gigante frente a fuertes ráfagas de viento transversal que alcanzaron los 56 km/h, superando con creces los límites de 32 km/h estipulados por el fabricante para operaciones críticas.",
            "La pluma sufrió fuerzas de torsión lateral no contempladas en las tablas de carga convencionales, doblando la estructura reticular de acero y precipitándose sobre el estadio. El accidente llevó a OSHA a establecer normas estrictas que prohíben izajes cuando el viento exceda los límites calculados y obligó a considerar el área de vela de la carga."
        ],
        "puntosClave": [
            "Omisión flagrante de los límites de velocidad del viento establecidos en el plan de izaje crítico de la grúa.",
            "Efecto vela de piezas estructurales voluminosas que multiplican las fuerzas laterales transmitidas a la pluma.",
            "Falla por pandeo y torsión lateral del brazo estructural ante cargas no axiales.",
            "Presencia injustificada de personal en la línea de fuego y plataformas de observación dentro del radio de caída."
        ],
        "pregunta": "¿Se mide la velocidad del viento con anemómetros en la punta de la pluma antes de autorizar cualquier maniobra de izaje crítico?",
        "fuente": "Occupational Safety and Health Administration (OSHA) Miller Park Crane Collapse Investigation Report (1999)",
        "guionLargo": (
            "El 16 de julio de 1999, una de las grúas más grandes del planeta, de 170 metros de altura, colapsó durante la construcción del estadio Miller Park en Milwaukee, "
            "matando a tres trabajadores. La máquina estaba levantando una enorme pieza del techo retráctil de 450 toneladas. De pronto, entraron fuertes ráfagas de viento "
            "que transformaron la pieza metálica en una gigantesca vela de barco. El viento empujó la carga de costado, retorció la pluma de acero y la derribó por completo. "
            "Los directores de obra sabían que el viento superaba el límite permitido, pero no quisieron parar. Esta tragedia dejó en claro que en maniobras de izaje, "
            "el viento manda: jamás se levanta una carga contra la advertencia del anemómetro."
        ),
        "guionReel": "16 de julio de 1999: El colapso de la grúa Big Blue en Milwaukee. Un izaje de 450 toneladas desafiando el viento que costó tres vidas."
    },
    {
        "id": "2027-198",
        "fecha": "17 JULIO",
        "fechaPublicacion": "2027-07-17",
        "expediente": "#198 (2027)",
        "carpeta": "1996-07-17-explosion-vuelo-twa-800-tanque-combustible",
        "titular": "LA CHISPA EN EL TANQUE VACÍO: LA EXPLOSIÓN DEL TWA 800",
        "palabraResaltada": "VACÍO",
        "subtitulo": "Ignición de vapores de combustible inflamables en el tanque central (CWT) por cortocircuito eléctrico: 230 fallecidos.",
        "etiquetaImagen": "ATMÓSFERAS EXPLOSIVAS · SISTEMAS OBIGGS",
        "tipoRiesgo": "Inertización de Tanques de Combustible y Seguridad Eléctrica",
        "parrafos": [
            "El 17 de julio de 1996, apenas 12 minutos después de despegar del Aeropuerto JFK de Nueva York con destino a París, el vuelo 800 de Trans World Airlines, un Boeing 747-100 con 230 personas a bordo, explotó en el aire frente a las costas de Long Island desintegrándose en el Océano Atlántico sin dejar supervivientes.",
            "Tras una investigación de cuatro años de la NTSB que recuperó y ensambló más del 95% de los restos del avión, se determinó que la causa fue la explosión de la mezcla de vapor y aire inflamable presente en el tanque central de combustible del ala (CWT). El calor de los equipos de aire acondicionado bajo el tanque calentó el combustible residual, generando una atmósfera explosiva.",
            "La fuente de ignición más probable fue un cortocircuito en el exterior del tanque que transmitió un sobrevoltaje al cableado de bajo voltaje del sensor de nivel de combustible (FQIS). El siniestro impulsó la histórica regulación de la FAA que exige la instalación obligatoria de sistemas de inertización con nitrógeno (OBIGGS) en tanques de combustible de aviones comerciales para eliminar el oxígeno."
        ],
        "puntosClave": [
            "Generación de atmósfera explosiva confinada por calentamiento de vapores de combustible residual en tanques semivacíos.",
            "Transferencia accidental de alta energía eléctrica a circuitos de instrumentación intrínsecamente seguros por envejecimiento de aislamientos.",
            "Eliminación del triángulo del fuego mediante el principio de inertización activa del espacio de vapor con gas inerte.",
            "Norma obligatoria de la FAA para sistemas de generación de nitrógeno a bordo (OBIGGS) en aeronaves de transporte."
        ],
        "pregunta": "¿Se garantiza la inertización con gas inerte o el control estricto de vapores antes de trabajar en espacios cerrados que contuvieron hidrocarburos?",
        "fuente": "National Transportation Safety Board (NTSB) Aircraft Accident Report NTSB/AAR-00/03",
        "guionLargo": (
            "El 17 de julio de 1996, un Boeing 747 de TWA con 230 pasajeros explotó en pleno vuelo minutos después de despegar de Nueva York. "
            "Durante cuatro años, los investigadores rescataron del mar miles de piezas y reconstruyeron el fuselaje para descubrir que no fue una bomba, "
            "sino una explosión interna en el tanque de combustible central. El tanque estaba casi vacío, pero el calor acumulado en la pista convirtió "
            "el combustible restante en vapores inflamables. Un cable eléctrico desgastado produjo una chispa que hizo detonar el tanque como una granada. "
            "A partir de este desastre, los aviones comerciales cuentan con sistemas que inyectan nitrógeno en los tanques para expulsar el oxígeno y evitar explosiones."
        ),
        "guionReel": "17 de julio de 1996: La tragedia del vuelo TWA 800. La explosión de un tanque de combustible casi vacío y los sistemas de nitrógeno OBIGGS."
    },
    {
        "id": "2027-199",
        "fecha": "18 JULIO",
        "fechaPublicacion": "2027-07-18",
        "expediente": "#199 (2027)",
        "carpeta": "1989-07-18-explosion-tuberia-vapor-gramercy-park-manhattan",
        "titular": "EL GOLPE BAJO EL ASFALTO: EL GOLPE DE ARIETE EN GRAMERCY",
        "palabraResaltada": "ARIETE",
        "subtitulo": "Ruptura de tubería de vapor subterránea de 24 pulgadas por golpe de ariete de condensado frío y dispersión de asbesto.",
        "etiquetaImagen": "REDES DE VAPOR · GOLPE DE ARIETE",
        "tipoRiesgo": "Transitorios Hidráulicos y Purgado Operativo de Redes Térmicas",
        "parrafos": [
            "El 18 de julio de 1989, en Gramercy Park, Manhattan, una tubería subterránea de distribución de vapor de 24 pulgadas de la empresa Consolidated Edison reventó con fuerza descomunal bajo la calzada. La explosión mató a tres personas, abrió un cráter de diez metros y lanzó escombros calientes y más de 90 kilogramos de aislamiento con asbesto a los edificios residenciales.",
            "La investigación concluyó que el colapso fue provocado por un fenómeno de golpe de ariete térmico e hidráulico (condensation-induced water hammer). Se había acumulado agua condensada fría en una sección baja de la tubería debido a una trampa de vapor obstruida.",
            "Al reanudar el flujo de vapor vivo a 200 °C y 12 bar de presión, el vapor atrapó una masa de agua formando un tapón líquido (slug) que fue disparado a cientos de kilómetros por hora contra una válvula cerrada, multiplicando la presión hasta reventar el acero fundido. El accidente transformó los procedimientos de arranque y drenaje de vapor y las respuestas ante contaminación por amianto."
        ],
        "puntosClave": [
            "Mecanismo catastrófico de golpe de ariete inducido por condensación en tuberías de vapor sobrecalentado de gran diámetro.",
            "Falla de mantenimiento y monitoreo en trampas de vapor que permitió la acumulación inadvertida de agua líquida.",
            "Fuerzas de impacto dinámico extremas generadas por tapones de agua acelerados a gran velocidad por el frente de vapor.",
            "Protocolos mandatorios de purga manual completa y calentamiento gradual antes de admitir vapor en redes frías."
        ],
        "pregunta": "¿Se aseguran sus operadores de purgar completamente el condensado acumulado antes de abrir lentamente válvulas de vapor de alta presión?",
        "fuente": "New York State Public Service Commission (PSC) Report on the Steam Explosion at Gramercy Park (1989)",
        "guionLargo": (
            "El 18 de julio de 1989, una calle céntrica de Manhattan voló por los aires cuando una tubería subterránea de vapor de alta presión estalló bajo el asfalto. "
            "Tres personas murieron y el barrio quedó cubierto de escombros y amianto. El desastre ocurrió por un golpe de ariete: una trampa de desagüe rota "
            "hizo que se acumulara agua fría dentro del caño. Al inyectar vapor caliente, este empujó ese bloque de agua fría a una velocidad brutal, "
            "estrellándolo contra una curva de la cañería como si fuera un ariete hidráulico y partiendo el acero en pedazos. Esta tragedia enseñó que el vapor "
            "jamás se abre de golpe: toda línea debe purgarse y drenarse meticulosamente antes de volver a operar."
        ),
        "guionReel": "18 de julio de 1989: Explosión de tubería de vapor en Gramercy Park, Nueva York. El destructivo golpe de ariete por condensado acumulado."
    },
    {
        "id": "2027-200",
        "fecha": "19 JULIO",
        "fechaPublicacion": "2027-07-19",
        "expediente": "#200 (2027)",
        "carpeta": "1989-07-19-vuelo-united-airlines-232-sioux-city-crm",
        "titular": "ATERRIZAJE SIN MANDOS: LA HAZAÑA DEL VUELO 232",
        "palabraResaltada": "MANDOS",
        "subtitulo": "Falla no contenida de disco de titanio, pérdida total de los tres circuitos hidráulicos y lección suprema de CRM.",
        "etiquetaImagen": "CRM SUPREMO · FALLA NO CONTENIDA",
        "tipoRiesgo": "Redundancia de Sistemas Hidráulicos y Factores Humanos en Crisis",
        "parrafos": [
            "El 19 de julio de 1989, el vuelo 232 de United Airlines, un McDonnell Douglas DC-10 con 296 ocupantes, sufrió una desintegración catastrófica del motor número 2 montado en la cola mientras volaba a 37.000 pies sobre Iowa. Los fragmentos del disco de turbina que salieron despedidos a alta velocidad cortaron de golpe los tres sistemas hidráulicos independientes del avión.",
            "Sin fluido hidráulico, todos los controles de vuelo de la aeronave —alerones, timón de dirección y timón de profundidad— quedaron completamente congelados e inoperativos. El capitán Al Haynes, junto a su copiloto, ingeniero de vuelo y un instructor de DC-10 que viajaba como pasajero, formaron un equipo coordinado sin precedentes.",
            "Descubrieron que la única forma de gobernar el avión era modulando asimétricamente la potencia de empuje de los dos motores alares restantes. Tras 44 minutos de lucha heroica, lograron dirigir el avión hasta el aeropuerto de Sioux City, logrando salvar la vida de 184 personas en el aterrizaje forzoso. El caso se convirtió en el modelo mundial supremo de Gestión de Recursos de Cabina (CRM) e impulsó válvulas fusibles hidráulicas automáticas."
        ],
        "puntosClave": [
            "Defecto microscópico de inclusión de nitrógeno en la forja de titanio que derivó en fractura por fatiga de disco no contenida.",
            "Vulnerabilidad de rutas de líneas hidráulicas redundantes que convergían en un mismo punto físico en el empenaje de cola.",
            "Éxito extraordinario de la Gestión de Recursos de Cabina (CRM): liderazgo abierto, comunicación horizontal y sinergia de equipo.",
            "Instalación de fusibles y válvulas de aislamiento hidráulico automático para retener fluido ante roturas en zonas expuestas."
        ],
        "pregunta": "¿Fomenta su cultura de liderazgo que cualquier miembro del equipo aporte soluciones operativas críticas en medio de una emergencia?",
        "fuente": "National Transportation Safety Board (NTSB) Aircraft Accident Report NTSB/AAR-90/06",
        "guionLargo": (
            "El 19 de julio de 1989, un avión comercial DC-10 con 296 personas a bordo sufrió la explosión de su motor de cola en pleno vuelo sobre Estados Unidos. "
            "Los trozos de metal destrozaron los tres circuitos hidráulicos independientes, dejando el avión sin timón, sin alerones y sin frenos: era ingobernable. "
            "El capitán no intentó ser un héroe solitario: integró a un piloto instructor que viajaba como pasajero y a toda la tripulación para trabajar en equipo. "
            "Descubrieron que acelerando un motor y frenando el otro podían girar la nave, logrando llevarla hasta una pista y salvando a 184 personas. "
            "Sioux City es hoy el mayor ejemplo mundial de que la comunicación horizontal y el trabajo en equipo salvan vidas cuando la tecnología falla."
        ),
        "guionReel": "19 de julio de 1989: El milagro del vuelo United 232 en Sioux City. Un avión sin timones gobernado solo con motores. La cumbre del CRM."
    },
    {
        "id": "2027-201",
        "fecha": "20 JULIO",
        "fechaPublicacion": "2027-07-20",
        "expediente": "#201 (2027)",
        "carpeta": "1977-07-20-gran-riada-johnstown-rotura-presas-laurel-run",
        "titular": "LA ROTURA EN SERIE: EL DESASTRE DE JOHNSTOWN DE 1977",
        "palabraResaltada": "SERIE",
        "subtitulo": "Lluvia de 300 mm en 10 horas, colapso por desbordamiento de 7 presas de tierra privadas y 84 víctimas.",
        "etiquetaImagen": "PRESAS · SEGURIDAD HIDRÁULICA",
        "tipoRiesgo": "Capacidad de Aliviaderos de Presas y Efecto en Cascada Aguas Abajo",
        "parrafos": [
            "En la madrugada del 20 de julio de 1977, una tormenta convectiva estacionaria descargó más de 300 milímetros de lluvia en menos de diez horas sobre la cuenca del río Conemaugh en Johnstown, Pensilvania. La tromba desbordó y colapsó en cadena siete presas de tierra y represas industriales, causando 84 muertos e inundando la ciudad entera.",
            "La falla principal ocurrió en la presa de tierra de Laurel Run, una estructura de 13 metros de altura que contenía más de 1,7 millones de metros cúbicos de agua. El aliviadero de crecida era totalmente insuficiente para evacuar el caudal extraordinario, haciendo que el agua rebosara por encima de la cresta de tierra (overtopping).",
            "La erosión regresiva por el agua que desbordaba la coronación erosionó el terraplén de tierra en cuestión de minutos, provocando una brecha masiva y liberando una muralla líquida que arrasó los valles inferiores. El siniestro impulsó la Ley Nacional de Inspección de Presas en Estados Unidos, obligando a censar e inspeccionar miles de presas privadas sin mantenimiento."
        ],
        "puntosClave": [
            "Colapso catastrófico de terraplenes de tierra no protegidos frente a rebosamiento por coronación (overtopping).",
            "Subdimensionamiento histórico de aliviaderos de emergencia basado en registros meteorológicos obsoletos.",
            "Efecto dominó de ruptura hidráulica: la rotura de presas aguas arriba colapsa sucesivamente las estructuras aguas abajo.",
            "Creación del Programa Nacional de Seguridad de Presas (National Dam Safety Program) y exigencia de planes de acción de emergencia (EAP)."
        ],
        "pregunta": "¿Están calculados los aliviaderos y drenajes pluviales de sus plantas para soportar tormentas extraordinarias con períodos de retorno centenarios?",
        "fuente": "U.S. Army Corps of Engineers (USACE) Inspection of Non-Federal Dams & USGS Professional Paper 1211",
        "guionLargo": (
            "La madrugada del 20 de julio de 1977, una tormenta bíblica descargó una cortina de agua brutal sobre Johnstown, Pensilvania. "
            "El volumen de lluvia fue tan inmenso que desbordó siete represas de tierra construidas sin aliviaderos suficientes para tormentas extremas. "
            "En la presa de Laurel Run, el agua saltó por encima del muro de tierra y en pocos minutos erosionó la base, rompiendo la presa "
            "y liberando una pared líquida que mató a 84 personas y destruyó la ciudad. Esta tragedia impulsó una ley nacional que obligó por primera vez "
            "a inspeccionar y reforzar miles de represas olvidadas para que nunca más un muro de contención colapse por falta de drenaje."
        ),
        "guionReel": "20 de julio de 1977: La gran riada de Johnstown. El desbordamiento y colapso en cadena de siete presas de tierra. 84 víctimas."
    },
    {
        "id": "2027-202",
        "fecha": "21 JULIO",
        "fechaPublicacion": "2027-07-21",
        "expediente": "#202 (2027)",
        "carpeta": "1988-07-21-fuga-quimica-fosgeno-complejo-bitterfeld",
        "titular": "LA NIEBLA DEL ASFIXIANTE: LA FUGA DE FOSGENO EN BITTERFELD",
        "palabraResaltada": "ASFIXIANTE",
        "subtitulo": "Fallo en sello de reactor de síntesis, emisión de gas fosgeno y carencia de equipos de respiración autónoma (ERA).",
        "etiquetaImagen": "RIESGO QUÍMICO AGUDO · FOSGENO",
        "tipoRiesgo": "Toxicidad Respiratoria Extrema y Sistemas de Neutralización Rápida",
        "parrafos": [
            "El 21 de julio de 1988, en el polo químico industrial de Bitterfeld, en la entonces República Democrática Alemana, se produjo una grave fuga de fosgeno gaseoso durante el proceso de síntesis orgánica en una unidad de producción de intermediarios para tintes y plaguicidas.",
            "Una rotura en el sello mecánico de una bomba dosificadora provocada por sobrepresión interna liberó una masa de fosgeno, un agente químico asfixiante extremadamente letal que destruye los alvéolos pulmonares con efectos retardados de edema agudo de pulmón.",
            "La respuesta inicial fue deficiente debido a la escasez de equipos de respiración autónoma (ERA) y a la falta de sistemas automáticos de cortina de agua con solución amoniacal neutralizante. El incidente puso de manifiesto la precariedad de la seguridad industrial en el bloque oriental y aceleró los estándares internacionales de confinamiento hermético para compuestos de toxicidad aguda categoría 1."
        ],
        "puntosClave": [
            "Peligrosidad letal del fosgeno por acción corrosiva retardada en los pulmones sin síntomas de alarma inmediata inicial.",
            "Fallo de confinamiento primario en sellos dinámicos sometidos a presión sin doble cierre con fluido de barrera presurizado.",
            "Inexistencia de detectores ópticos específicos de trazas de gas en tiempo real con activación de alarma comunitaria.",
            "Despliegue obligatorio de torres de lavado (scrubbers) y cortinas perimetrales de neutralización en plantas de fosgeno."
        ],
        "pregunta": "¿Cuenta su personal con equipos de respiración autónoma suficientes e inmediatamente accesibles en zonas con riesgo de gases tóxicos letales?",
        "fuente": "German Chemical Industry Safety Archives & Federal Institute for Materials Research and Testing (BAM)",
        "guionLargo": (
            "El 21 de julio de 1988, una planta química en Bitterfeld sufrió una peligrosa fuga de fosgeno, uno de los gases más letales de la industria. "
            "El sello de una bomba se rompió por sobrepresión y liberó una nube asfixiante invisible que no daña la garganta de inmediato, "
            "pero llena los pulmones de líquido horas más tarde. Los brigadistas tuvieron que improvisar porque no contaban con suficientes equipos "
            "de respiración autónoma ni sistemas para neutralizar el gas en el aire. Este suceso demostró que con sustancias de toxicidad extrema, "
            "no basta con tener un extintor: se exigen bombas selladas con doble barrera, sensores ultrasensibles y máscaras de oxígeno al alcance inmediato."
        ),
        "guionReel": "21 de julio de 1988: Fuga de fosgeno en la química Bitterfeld. Un gas letal de efecto retardado y la urgencia de equipos de respiración."
    },
    {
        "id": "2027-203",
        "fecha": "22 JULIO",
        "fechaPublicacion": "2027-07-22",
        "expediente": "#203 (2027)",
        "carpeta": "1973-07-22-accidente-vuelo-pan-am-816-tahiti",
        "titular": "EL GIRO EN EL OCÉANO OSCURO: EL VUELO PAN AM 816",
        "palabraResaltada": "OSCURO",
        "subtitulo": "Pérdida de conciencia situacional en despegue nocturno sobre aguas abiertas sin referencias visuales exteriores: 78 muertos.",
        "etiquetaImagen": "DESORIENTACIÓN ESPACIAL · FACTORES HUMANOS",
        "tipoRiesgo": "Vuelo Instrumental en la Noche y Efecto 'Agujero Negro' (Black Hole)",
        "parrafos": [
            "El 22 de julio de 1973, el vuelo 816 de Pan American World Airways, un Boeing 707-321B con 79 personas a bordo, despegó en plena noche del Aeropuerto Internacional de Faa'a en Papeete, Tahití, rumbo a Los Ángeles. Apenas 30 segundos tras levantar el vuelo, el avión viró hacia el mar y se precipitó al Océano Pacífico. Solo un pasajero sobrevivió milagrosamente.",
            "Al despegar hacia el océano en una noche sin luna y con cielo nublado, los pilotos se adentraron en lo que la aviación clasifica como ilusión del 'agujero negro' (black hole approach/departure), donde no existe ningún punto de luz en el horizonte terrestre para mantener la orientación espacial visual.",
            "Debido a un fallo instrumental o distracción en cabina por problemas en el tren de aterrizaje, los pilotos no hicieron una transición estricta al vuelo por instrumentos, permitiendo que el avión entrara en un pronunciado alabeo descendente sin advertirlo. El desastre aceleró el mandato internacional para incorporar el sistema GPWS (Ground Proximity Warning System) en toda la aviación comercial."
        ],
        "puntosClave": [
            "Pérdida fatal de referencias visuales terrestres en salidas nocturnas sobre superficies acuáticas oscuras.",
            "Falla en la disciplina de escaneo instrumental continuo (instrument cross-check) durante la fase de ascenso inicial.",
            "Efecto de desorientación espacial donde los sentidos del oído interno engañan la percepción del piloto respecto al horizonte.",
            "Impulso decisivo de la NTSB para el equipamiento mandatorio del sistema avisador de proximidad al terreno (GPWS)."
        ],
        "pregunta": "¿Se apegan estrictamente sus operadores a los parámetros del tablero de instrumentos cuando las condiciones visuales exteriores son nulas?",
        "fuente": "Bureau d'Enquêtes et d'Analyses pour la sécurité de l'aviation civile (BEA France) Rapport d'Accident Pan Am 816",
        "guionLargo": (
            "La noche del 22 de julio de 1973, un Boeing 707 de Pan Am despegó de la isla de Tahití hacia Los Ángeles con 79 personas. "
            "Apenas treinta segundos después de elevarse sobre el mar negro como carbón, el avión se inclinó de lado y cayó al océano, "
            "dejando un solo sobreviviente. Sin luces en el horizonte ni estrellas en el cielo, los pilotos sufrieron desorientación espacial: "
            "sus sentidos les decían que iban rectos, pero en realidad caían al agua porque no confiaron en el horizonte artificial del tablero. "
            "Esta tragedia obligó a la aviación a entrenar rigurosamente el despegue nocturno en aguas oscuras y aceleró la invención de las alarmas "
            "que gritan en cabina cuando el avión desciende hacia el suelo."
        ),
        "guionReel": "22 de julio de 1973: La caída del vuelo Pan Am 816 en Tahití. Desorientación espacial nocturna sobre el mar y el impulso al GPWS."
    },
    {
        "id": "2027-204",
        "fecha": "23 JULIO",
        "fechaPublicacion": "2027-07-23",
        "expediente": "#204 (2027)",
        "carpeta": "1983-07-23-planeador-de-gimli-vuelo-air-canada-143",
        "titular": "EL CÁLCULO DE COMBUSTIBLE ERRÓNEO: EL PLANEADOR DE GIMLI",
        "palabraResaltada": "PLANEADOR",
        "subtitulo": "Error en el factor de conversión métrico de libras a kilos, apagado de motores a 41.000 pies y planeo de 17 minutos.",
        "etiquetaImagen": "FACTORES HUMANOS · FACTOR DE CONVERSIÓN",
        "tipoRiesgo": "Gestión de Carga de Combustible y Transición al Sistema Métrico",
        "parrafos": [
            "El 23 de julio de 1983, el vuelo 143 de Air Canada, un flamante Boeing 767 que cubría la ruta Montreal-Edmonton con 69 ocupantes, se quedó completamente sin combustible a 41.000 pies de altitud (12.500 metros). Los dos motores se apagaron en pleno vuelo, apagando los instrumentos electrónicos de cabina.",
            "Canadá se encontraba en plena transición al sistema métrico decimal y el Boeing 767 era el primer avión de la aerolínea calibrado en kilogramos. Como el procesador de combustible (FQIS) de a bordo estaba deshabilitado por una avería menor, el personal de tierra y los pilotos calcularon manualmente el combustible usando varillas de medición volumétrica.",
            "Al calcular la masa, utilizaron el factor de conversión tradicional de 1,77 libras por litro en lugar de 0,8 kilogramos por litro. Como resultado, cargaron menos de la mitad del combustible necesario. Gracias a la extraordinaria pericia del capitán Bob Pearson, un experimentado piloto de planeadores, planearon el gigantesco reactor durante 17 minutos aterrizando a salvo en una pista abandonada en Gimli, Manitoba, sin pérdidas humanas."
        ],
        "puntosClave": [
            "Confusión catastrófica de unidades de medida (libras vs kilogramos) durante una carga manual sin validación cruzada.",
            "Despacho y despegue de una aeronave moderna con el sistema de indicación de combustible primario (FQIS) inoperativo.",
            "Despliegue automático de la turbina de aire de impacto (RAT) para proporcionar energía hidráulica de emergencia a los mandos.",
            "Revisión mundial de los procedimientos de reabastecimiento: verificación doble obligatoria y prohibición de mezclar unidades en cabina."
        ],
        "pregunta": "¿Cuenta su procedimiento de pesaje y dosificación con salvaguardas que impidan errores humanos por confusión entre unidades métricas e imperiales?",
        "fuente": "Aviation Safety Board of Canada (Report of the Board of Inquiry into the Air Canada Boeing 767 Accident at Gimli, Manitoba, 1985)",
        "guionLargo": (
            "El 23 de julio de 1983, un Boeing 767 con 69 pasajeros se convirtió en el planeador más grande del mundo cuando sus dos motores se apagaron "
            "a doce mil metros de altura en Canadá. El avión se había quedado sin una sola gota de combustible en mitad del cielo. "
            "¿La causa? Un insólito error de matemáticas: al cargar el avión a mano porque un sensor fallaba, confundieron libras con kilogramos "
            "y cargaron menos de la mitad del combustible que necesitaban. Por fortuna, el piloto era un experto en veleros sin motor: planeó la gigantesca "
            "aeronave durante diecisiete minutos en absoluto silencio y aterrizó en una pista de carreras vieja sin un solo rasguño. "
            "Gimli enseñó a la industria que una simple confusión de unidades puede dejar sin energía a la máquina más avanzada."
        ),
        "guionReel": "23 de julio de 1983: El planeador de Gimli. Un error al convertir libras a kilogramos dejó a un Boeing 767 sin motores a 12.000 metros."
    },
    {
        "id": "2027-205",
        "fecha": "24 JULIO",
        "fechaPublicacion": "2027-07-24",
        "expediente": "#205 (2027)",
        "carpeta": "2013-07-24-accidente-ferroviario-angrois-alvia-santiago",
        "titular": "LA CURVA SIN FRENO AUTOMÁTICO: LA TRAGEDIA DE ANGROIS",
        "palabraResaltada": "ANGROIS",
        "subtitulo": "Descarrilamiento a 179 km/h en curva con límite de 80 km/h: desconexión de ERTMS y distracción telefónica con 79 víctimas.",
        "etiquetaImagen": "SEGURIDAD FERROVIARIA · SISTEMAS ATP",
        "tipoRiesgo": "Sistemas de Protección de Trenes y Transiciones de Señalización",
        "parrafos": [
            "El 24 de julio de 2013, a las 20:41 horas, el tren Alvia 04155 de Renfe que cubría la ruta Madrid-Ferrol descarriló con violencia en la curva de A Grandeira, en Angrois, a las puertas de la estación de Santiago de Compostela. Murieron 79 personas y 143 resultaron heridas en el peor accidente ferroviario español en más de cuatro décadas.",
            "El tren ingresó en la curva a 179 km/h, cuando la velocidad máxima señalizada era de 80 km/h. La investigación reveló que el sistema avanzado de frenado automático y supervisión continua ERTMS había sido desconectado en esa línea por fallos de compatibilidad en cabina, quedando la marcha bajo el sistema ASFA convencional, que no supervisaba la curva en ese punto.",
            "Justo antes del tramo de reducción drástica, el maquinista recibió una llamada de servicio en el teléfono corporativo que desvió su atención durante más de 100 segundos críticos, perdiendo la referencia de frenado. La tragedia obligó a instalar balizas permanentes de frenado automático en todas las curvas con caídas de velocidad severas en la red europea."
        ],
        "puntosClave": [
            "Diseño de infraestructura con caída abrupta de velocidad de 200 a 80 km/h delegada exclusivamente a la memoria del maquinista.",
            "Desconexión prolongada del sistema de seguridad superior (ERTMS) sin adoptar medidas compensatorias de mitigación de riesgo.",
            "Distracción cognitiva en momentos críticos de frenado por uso de dispositivos de comunicación de voz en cabina.",
            "Instalación obligatoria de balizas ASFA y paradas de emergencia automáticas en puntos singulares de desaceleración fuerte."
        ],
        "pregunta": "¿Descansa la seguridad de algún punto crítico de su operación en la memoria humana sin contar con una salvaguarda automática que impida el error?",
        "fuente": "Comisión de Investigación de Accidentes Ferroviarios (CIAF) & Audiencia Provincial de A Coruña (Sentencia Caso Alvia, 2024)",
        "guionLargo": (
            "El 24 de julio de 2013, un tren de alta velocidad descarriló a 179 kilómetros por hora en una curva cerrada en Santiago de Compostela, matando a 79 personas. "
            "El límite de velocidad en esa curva era de apenas 80 kilómetros por hora, pero el tren no frenó. En ese tramo, el sistema de frenado automático más avanzado "
            "había sido desconectado meses antes por fallos informáticos, dejando la seguridad enteramente en manos del maquinista. Justo al llegar a la curva, "
            "el maquinista atendió una llamada de trabajo en el teléfono de cabina y perdió la noción de dónde estaba. Esta catástrofe demostró que jamás se debe "
            "fiar una reducción crítica de velocidad únicamente a la atención humana: hoy las vías cuentan con balizas automáticas que frenan el tren de inmediato."
        ),
        "guionReel": "24 de julio de 2013: El accidente del tren Alvia en Angrois. La curva sin frenado automático y una distracción fatal que costó 79 vidas."
    },
    {
        "id": "2027-206",
        "fecha": "25 JULIO",
        "fechaPublicacion": "2027-07-25",
        "expediente": "#206 (2027)",
        "carpeta": "2000-07-25-accidente-concorde-air-france-4590-gonesse",
        "titular": "EL DETALLE EN LA PISTA: EL FIN DEL CONCORDE",
        "palabraResaltada": "CONCORDE",
        "subtitulo": "Fragmento metálico en pista, estallido de neumático y onda de choque hidrostática en el tanque de combustible.",
        "etiquetaImagen": "FOD EN PISTA · INTEGRIDAD DE TANQUES",
        "tipoRiesgo": "Daños por Objetos Extraños (FOD) y Mecánica de Fluidos en Impactos",
        "parrafos": [
            "El 25 de julio de 2000, el vuelo 4590 de Air France, el emblemático avión supersónico Concorde, se estrelló en un hotel en Gonesse minutos después de despegar del aeropuerto Charles de Gaulle de París con destino a Nueva York. Murieron los 109 ocupantes y cuatro personas en tierra, marcando el principio del fin de la era supersónica comercial.",
            "Durante la carrera de despegue a más de 300 km/h, el neumático delantero derecho pisó una tira metálica de titanio desprendida de un DC-10 de Continental Airlines que había despegado minutos antes. La tira de titanio desgarró el neumático de alta presión, arrojando un trozo de caucho de 4,5 kilogramos contra la cara inferior del ala a velocidad destructiva.",
            "El fragmento de neumático no perforó el tanque por impacto directo, sino que transmitió una colosal onda de choque hidrostática que reventó el tanque de combustible número 5 desde adentro hacia afuera. El combustible derramado se encendió de inmediato con los gases calientes de los motores. El accidente transformó los protocolos de detección de FOD en aeropuertos e impulsó revestimientos interiores de Kevlar en tanques de combustible."
        ],
        "puntosClave": [
            "Peligro letal de objetos extraños en pista (FOD): una simple lámina de metal ajena desencadenó la catástrofe.",
            "Ruptura de tanques de combustible alares por choque hidrostático provocado por el impacto de escombros externos a alta velocidad.",
            "Inspección rigurosa y barrido automatizado con radares de detección de fragmentos en pistas de alta velocidad.",
            "Modificación técnica de revestimiento con mantas balísticas de Kevlar en el interior de los depósitos de combustible."
        ],
        "pregunta": "¿Dispone su centro operativo de inspecciones sistemáticas de 'Housekeeping' para eliminar objetos sueltos o escombros en zonas de alto tráfico?",
        "fuente": "Bureau d'Enquêtes et d'Analyses pour la sécurité de l'aviation civile (BEA France) Rapport f-sc000725",
        "guionLargo": (
            "El 25 de julio de 2000, el Concorde supersónico se estrelló envuelto en llamas tras despegar en París, cobrando 113 vidas. "
            "La causa del desastre no fue una falla del avión supersónico, sino una pequeña tira de metal caída minutos antes por otro avión en la pista. "
            "Al acelerar a más de 300 kilómetros por hora, una rueda pisó el metal y reventó, lanzando un pedazo gigante de caucho contra la parte baja del ala. "
            "El golpe no perforó el tanque, pero creó una onda de choque interna tan violenta que hizo explotar el depósito de combustible desde adentro, "
            "desatando una bola de fuego imparable. Esta tragedia enseñó al transporte que el menor desecho o basura en una vía rápida es una amenaza mortal."
        ),
        "guionReel": "25 de julio de 2000: El accidente del Concorde en París. Un pedazo de metal en la pista, una llanta destrozada y el fin del vuelo supersónico."
    },
    {
        "id": "2027-207",
        "fecha": "26 JULIO",
        "fechaPublicacion": "2027-07-26",
        "expediente": "#207 (2027)",
        "carpeta": "1956-07-26-choque-transatlanticos-andrea-doria-stockholm",
        "titular": "LA PROA EN LA NIEBLA: EL CHOQUE DEL ANDREA DORIA",
        "palabraResaltada": "ANDREA",
        "subtitulo": "Colisión frontal bajo niebla frente a Nantucket por malinterpretación del radar y cambios erróneos de rumbo: 51 muertos.",
        "etiquetaImagen": "NAVEGACIÓN MARÍTIMA · RADAR NÁUTICO",
        "tipoRiesgo": "Colisiones Asistidas por Radar y Esquemas de Separación de Tráfico",
        "parrafos": [
            "En la noche del 25 al 26 de julio de 1956, frente a las costas de Nantucket, Massachusetts, chocaron en medio de una densa niebla dos grandes transatlánticos: el buque insignia italiano SS Andrea Doria y el transatlántico sueco MS Stockholm. El Andrea Doria volcó y se hundió 11 horas después; fallecieron 51 personas.",
            "Ambos barcos navegaban a alta velocidad en condiciones de visibilidad casi nula guiándose únicamente por sus radares de navegación, una tecnología relativamente nueva en la época. Sin embargo, ninguno de los capitanes ni oficiales realizó un ploteo manual sistemático del eco en una rosa de maniobra para calcular el punto de máxima aproximación (CPA) real.",
            "Cada oficial asumió rumbos opuestos y realizaron virajes contradictorios que en lugar de separarlos los colocaron en curso de colisión directa, en lo que los peritos marítimos bautizaron como 'colisión asistida por radar'. El siniestro aceleró la creación del Reglamento Internacional para Prevenir los Abordajes (COLREGs) y los dispositivos de separación de tráfico marítimo (TSS)."
        ],
        "puntosClave": [
            "Exceso de confianza en la imagen cualitativa del radar sin cálculo trigonométrico sistemático de rumbo y velocidad del otro buque.",
            "Violación de la velocidad segura de navegación bajo niebla densa en zonas de alta densidad de tráfico marítimo.",
            "Viraje a babor en situación de vuelta encontrada, violando la regla básica de maniobra de encuentro de proa.",
            "Creación de autopistas marinas unidireccionales (Traffic Separation Schemes) para evitar cruces frontales en rutas transitadas."
        ],
        "pregunta": "¿Comprenden sus operadores a fondo la interpretación correcta de sus instrumentos o toman decisiones críticas basadas en lecturas superficiales?",
        "fuente": "United States Coast Guard (USCG) Marine Board of Investigation & Italian Maritime Commission of Inquiry",
        "guionLargo": (
            "La noche del 26 de julio de 1956, dos grandes transatlánticos, el Andrea Doria y el Stockholm, chocaron de frente en medio de una niebla espesa cerca de Nueva York. "
            "El lujoso buque italiano se hundió en el océano y murieron 51 personas. Ambos barcos tenían radares de última tecnología, pero ninguno de los capitanes "
            "calculó correctamente la trayectoria en el papel. Cada uno creyó que el otro barco estaba esquivándolo y ambos giraron hacia el mismo lado, "
            "guiándose a ciegas directo hacia el choque. Este accidente acuñó el término 'colisión asistida por radar' y demostró que una pantalla moderna "
            "no sirve de nada si el operador no sabe interpretar con rigor técnico la información que le brinda."
        ),
        "guionReel": "26 de julio de 1956: La colisión del Andrea Doria y el Stockholm. Confianza ciega en el radar sin ploteo técnico y el nacimiento del COLREG."
    },
    {
        "id": "2027-208",
        "fecha": "27 JULIO",
        "fechaPublicacion": "2027-07-27",
        "expediente": "#208 (2027)",
        "carpeta": "2002-07-27-desastre-aereo-sknyliv-leopolis-sukhoi-27",
        "titular": "EL VIBRAR DEL CAZA EN LA TIERRA: EL DESASTRE DE SKNYLIV",
        "palabraResaltada": "SKNYLIV",
        "subtitulo": "El peor accidente de exhibición aérea de la historia: maniobra acrobática con vector hacia la multitud, 77 muertos y 543 heridos.",
        "etiquetaImagen": "SEGURIDAD EN EVENTOS PÚBLICOS · AERONÁUTICA",
        "tipoRiesgo": "Gestión de Zonas de Exclusión y Límites Operativos Acrobáticos",
        "parrafos": [
            "El 27 de julio de 2002, durante una exhibición aérea militar en el aeródromo de Sknyliv cerca de Leópolis, Ucrania, un caza Sukhoi Su-27UB que realizaba maniobras acrobáticas a baja cota perdió sustentación al intentar completar un tonel descendente, rozando copas de árboles y estrellándose directamente contra la multitud de espectadores. Fallecieron 77 personas (entre ellas 28 niños) y más de 543 resultaron heridas.",
            "La investigación oficial reveló una cadena de negligencias organizativas graves: el plan de vuelo acrobático fue cambiado a última hora sin entrenamiento previo de los pilotos en la nueva trayectoria; la línea de seguridad para el público no existía o estaba groseramente adelantada, situando a miles de familias directamente bajo la vertical del eje de maniobras.",
            "Los pilotos iniciaron una maniobra con vector descendente orientado hacia el público sin altitud de seguridad suficiente. Ambos pilotos se eyectaron fracciones de segundo antes del impacto. La catástrofe redefinió mundialmente las normas de seguridad en festivales aéreos, prohibiendo taxativamente cualquier maniobra con vector orientado hacia las gradas o con sobrevuelo de público."
        ],
        "puntosClave": [
            "Orientación de maniobras acrobáticas críticas directamente hacia la zona ocupada por espectadores civiles.",
            "Modificación improvisada del perfil de vuelo acrobático sin ensayos previos en simulador ni validación colegiada.",
            "Violación de los márgenes mínimos de altitud de seguridad y fallo en la recuperación de la actitud de vuelo en pérdida.",
            "Prohibición internacional de exhibiciones con sobrevuelo de multitudes y establecimiento de líneas de demarcación infranqueables."
        ],
        "pregunta": "¿Garantizan sus eventos y pruebas operativas que nunca haya personas ubicadas dentro de la línea de fuego o trayectoria de caída de equipos?",
        "fuente": "Ministry of Defence of Ukraine Special Investigation Commission & Ukrainian Military Court Records (2002-2005)",
        "guionLargo": (
            "El 27 de julio de 2002, ocurrió el peor desastre en la historia de los espectáculos aéreos en Sknyliv, Ucrania, cuando un caza militar cayó sobre la multitud. "
            "Setenta y siete personas murieron en segundos. El piloto intentó realizar un giro acrobático muy pegado al suelo, pero perdió altura y no pudo levantar la nave. "
            "La falla mortal no fue solo de pilotaje: los organizadores colocaron al público justo debajo de la trayectoria de vuelo, sin ninguna zona de seguridad. "
            "A raíz de esta terrible tragedia, las leyes internacionales prohibieron de manera terminante que los aviones de exhibición vuelen o apunten hacia las gradas, "
            "estableciendo distancias obligatorias para proteger al público ante cualquier pérdida de control."
        ),
        "guionReel": "27 de julio de 2002: El desastre de Sknyliv en Ucrania. La caída de un caza sobre los espectadores y el rediseño mundial de las zonas de exclusión."
    },
    {
        "id": "2027-209",
        "fecha": "28 JULIO",
        "fechaPublicacion": "2027-07-28",
        "expediente": "#209 (2027)",
        "carpeta": "2010-07-28-accidente-vuelo-airblue-202-margalla-islamabad",
        "titular": "LA NIEBLA EN LAS COLINAS: EL VUELO AIRBLUE 202",
        "palabraResaltada": "COLINAS",
        "subtitulo": "Descenso por debajo de la altitud de seguridad, desacato al EGPWS y complacencia autoritaria en cabina: 152 muertos.",
        "etiquetaImagen": "CFIT · BARRERAS JERÁRQUICAS CRM",
        "tipoRiesgo": "Gradiente de Autoridad Rígido y Desacato de Alarmas de Terreno",
        "parrafos": [
            "El 28 de julio de 2010, el vuelo 202 de Airblue, un Airbus A321-231 que cubría la ruta Karachi-Islamabad con 152 ocupantes, se estrelló en medio de una densa niebla y lluvias monzónicas contra las escarpadas colinas de Margalla al norte de Islamabad, Pakistán. No hubo supervivientes.",
            "Al intentar una aproximación visual circular para aterrizar en la pista 12, el capitán desvió el avión mucho más allá del área protegida de maniobra, dirigiéndose directamente hacia el terreno montañoso. Las grabadoras de voz de cabina (CVR) revelaron que el capitán mantuvo un tono intimidatorio y humillante hacia el copiloto durante todo el vuelo, anulando su capacidad de intervención.",
            "El sistema de alerta de proximidad al terreno EGPWS emitió más de 20 alarmas consecutivas de 'Terrain Ahead, Pull Up'. El capitán desestimó las advertencias automáticas creyendo saber dónde estaba hasta que se estrellaron contra la montaña. La investigación subrayó el peligro mortal del gradiente de autoridad excesivo y la necesidad de empoderar al copiloto para tomar los mandos ante alertas de colisión inminente."
        ],
        "puntosClave": [
            "Gradiente de autoridad rígido y hostil en cabina que impidió la asertividad y el desafío correctivo por parte del copiloto.",
            "Salida no autorizada de la zona protegida de viraje durante una aproximación instrumental circular bajo mal tiempo.",
            "Fijación psicológica y desprecio directo de las alertas sonoras mandatorias del sistema EGPWS de evasión de terreno.",
            "Doctrina operativa estricta: ante una alerta de 'Pull Up', la respuesta es obligatoria e inmediata con máxima potencia de ascenso."
        ],
        "pregunta": "¿Existe en su equipo un ambiente de seguridad psicológica donde un operador subalterno pueda detener una maniobra si detecta un peligro inminente?",
        "fuente": "Pakistan Civil Aviation Authority (PCAA) Safety Investigation Board Report Ref 01/2010",
        "guionLargo": (
            "El 28 de julio de 2010, un Airbus con 152 personas chocó contra las montañas nubladas de Margalla al intentar aterrizar en Islamabad, Pakistán. "
            "El capitán se desvió hacia los cerros bajo lluvia torrencial. La alarma de colisión de a bordo sonó más de veinte veces gritando que debían subir de inmediato, "
            "pero el capitán la ignoró por completo creyendo tener el control. Las grabaciones revelaron que el copiloto vio el peligro, pero no se atrevió a contradecir "
            "al comandante porque este lo venía regañando y humillando durante todo el viaje. Este accidente demostró que la soberbia y los liderazgos autoritarios matan: "
            "en cualquier empresa, si un colaborador ve un peligro inminente, debe tener el poder absoluto de detener la operación sin temor a represalias."
        ),
        "guionReel": "28 de julio de 2010: La tragedia del vuelo Airblue 202 en Islamabad. Liderazgo tóxico en cabina, alarmas ignoradas y 152 vidas perdidas."
    },
    {
        "id": "2027-210",
        "fecha": "29 JULIO",
        "fechaPublicacion": "2027-07-29",
        "expediente": "#210 (2027)",
        "carpeta": "1967-07-29-incendio-portaaviones-uss-forrestal-cohete-zuni",
        "titular": "EL COHETE EN LA CUBIERTA: EL INFIERNO DEL USS FORRESTAL",
        "palabraResaltada": "CUBIERTA",
        "subtitulo": "Disparo accidental por sobretensión en enchufe defectuoso, detonación de bombas de 1.000 libras y 134 marineros muertos.",
        "etiquetaImagen": "ARMAMENTO Y CONTROL DE DAÑOS · MARINA",
        "tipoRiesgo": "Control de Ignición Electrostática y Capacitación en Extinción Masiva",
        "parrafos": [
            "El 29 de julio de 1967, mientras operaba en el Golfo de Tonkín, el superportaaviones USS Forrestal sufrió uno de los incendios navales más mortíferos de la historia moderna. Murieron 134 marineros, 161 resultaron mutilados y 21 aviones de combate fueron destruidos en una catástrofe que casi hunde el buque militar.",
            "La tragedia comenzó cuando una subida transitoria de tensión eléctrica al encender los sistemas de un caza F-4 Phantom disparó accidentalmente un cohete no guiado Zuni en la cubierta de vuelo. El cohete impactó contra el tanque de combustible ventral de un avión cercano pilotado por el joven John McCain, derramando cientos de litros de combustible en llamas.",
            "Al intentar apagar el fuego, los marineros no sabían que las bombas de la Segunda Guerra Mundial cargadas bajo las alas tenían un explosivo inestable (Composición B) que detonaba tras solo 90 segundos de fuego directo. Las detonaciones pulverizaron a la brigada inicial de extinción. El desastre obligó a que todos los marineros reciban entrenamiento intensivo en control de daños y rediseñó los conectores de armamento militar."
        ],
        "puntosClave": [
            "Conexión prematura de cables de armado eléctrico de proyectiles antes del posicionamiento en la catapulta de despegue.",
            "Uso de explosivos de antigua generación sensibles a la cocción térmica rápida (cook-off) en ambientes calientes.",
            "Falta de entrenamiento general de la tripulación en extinción: el uso incorrecto de agua eliminó la espuma protectora contra hidrocarburos.",
            "Instalación universal obligatoria de sistemas automáticos de aspersión de espuma en cubiertas de vuelo (AFFF wash-down)."
        ],
        "pregunta": "¿Está todo su personal de planta capacitado en control básico de fuego o depende la respuesta exclusivamente de una brigada reducida?",
        "fuente": "U.S. Navy Judge Advocate General Corps (JAG) Manual Investigation into the USS Forrestal Catastrophe (1967)",
        "guionLargo": (
            "El 29 de julio de 1967, el portaaviones USS Forrestal se convirtió en un infierno flotante en el Golfo de Tonkín, dejando 134 marineros muertos. "
            "Un fallo eléctrico disparó por error un cohete en la pista que perforó el tanque de gasolina de otro avión listo para despegar. "
            "El fuego se extendió de inmediato y los primeros bomberos acudieron a combatir las llamas sin saber que las bombas viejas atadas a las alas "
            "detonaban con el calor en menos de dos minutos. Las bombas estallaron, matando a los rescatistas especializados. "
            "Los marineros comunes no sabían usar las mangueras de espuma y empeoraron el fuego arrojando agua directa. Desde aquel desastre, "
            "la marina exige que cada marinero, sea cocinero o capitán, sea un experto entrenado en apagar incendios y controlar averías."
        ),
        "guionReel": "29 de julio de 1967: El incendio del USS Forrestal. Un cohete disparado por error en la cubierta que transformó el control de daños naval."
    },
    {
        "id": "2027-211",
        "fecha": "30 JULIO",
        "fechaPublicacion": "2027-07-30",
        "expediente": "#211 (2027)",
        "carpeta": "1971-07-30-colision-aerea-shizukuishi-boeing-727-sabre",
        "titular": "EL CHOQUE EN LA AEROVÍA: LA COLISIÓN DE SHIZUKUISHI",
        "palabraResaltada": "SHIZUKUISHI",
        "subtitulo": "Intersección no coordinada entre aerovía comercial civil y zona militar de entrenamiento táctico: 162 víctimas.",
        "etiquetaImagen": "CONTROL DE TRÁFICO AÉREO · ESPACIO AÉREO",
        "tipoRiesgo": "Segregación de Espacio Aéreo y Coordinación Militar-Civil",
        "parrafos": [
            "El 30 de julio de 1971, sobre Shizukuishi, Japón, colisionaron en vuelo un Boeing 727 de All Nippon Airways con 162 personas a bordo y un caza militar F-86 Sabre de la Fuerza Aérea de Autodefensa de Japón durante un vuelo de instrucción. Todos los ocupantes del avión comercial fallecieron al perder el empenaje y desintegrarse en el aire; el piloto militar logró eyectarse.",
            "El Boeing volaba en crucero a 28.000 pies siguiendo la aerovía comercial J11 bajo reglas de vuelo instrumental (IFR). Simultáneamente, dos cazas militares realizaban maniobras de combate visual ingresando inadvertidamente en los límites laterales de la aerovía comercial sin estar en contacto con el control aéreo civil ni contar con cobertura de radar primario.",
            "El desastre causó una conmoción nacional sin precedentes que derivó en la renuncia del ministro de defensa de Japón. Impulsó una reforma legislativa total del espacio aéreo nipón, estableciendo la separación absoluta de rutas militares y comerciales y la unificación del control de tráfico bajo radares civiles permanentes."
        ],
        "puntosClave": [
            "Coexistencia no segregada de tráfico aéreo civil comercial y vuelos de entrenamiento militar a alta velocidad.",
            "Falta de cobertura radar positiva y de transpondedores activos sincronizados en aeronaves de combate en áreas compartidas.",
            "Inobservancia de la regla de 'ver y evitar' (see and avoid) debido a las altísimas velocidades de cierre frontal de reactores.",
            "Reforma estructural del espacio aéreo: separación física de corredores de transporte de las zonas de maniobras tácticas."
        ],
        "pregunta": "¿Están físicamente segregadas y señalizadas sus áreas de circulación de vehículos pesados respecto al tráfico de personal y operaciones generales?",
        "fuente": "Aircraft Accident Investigation Commission (AAIC Japan) Official Report on ANA Flight 58 Collision (1971)",
        "guionLargo": (
            "El 30 de julio de 1971, un avión de pasajeros con 162 personas a bordo colisionó en el aire contra un caza de combate militar en Japón. "
            "El avión comercial volaba tranquilamente por su aerovía designada, mientras el avión militar realizaba maniobras de entrenamiento "
            "en una zona demasiado cercana a la ruta pública, sin estar conectado a la misma frecuencia de radio. A la velocidad que volaban, "
            "ninguno de los pilotos pudo ver al otro a tiempo para esquivarlo. El choque destruyó la cola del avión de pasajeros, cayendo al vacío sin control. "
            "Esta catástrofe obligó a rediseñar todo el espacio aéreo de Japón, separando definitivamente los vuelos civiles de las maniobras militares "
            "e imponiendo radares continuos que vigilan cada metro del cielo."
        ),
        "guionReel": "30 de julio de 1971: La colisión de Shizukuishi en Japón. Choque entre un avión comercial y un caza militar por falta de separación aérea."
    },
    {
        "id": "2027-212",
        "fecha": "31 JULIO",
        "fechaPublicacion": "2027-07-31",
        "expediente": "#212 (2027)",
        "carpeta": "1992-07-31-accidente-vuelo-thai-airways-311-katmandu",
        "titular": "PERDIDOS ENTRE MONTAÑAS: EL VUELO THAI AIRWAYS 311",
        "palabraResaltada": "MONTAÑAS",
        "subtitulo": "Falla menor de flaps, sobrecarga cognitiva y pérdida de conciencia espacial en valle montañoso del Himalaya: 113 muertos.",
        "etiquetaImagen": "CFIT · SOBRECARGA COGNITIVA CRM",
        "tipoRiesgo": "Pérdida de Conciencia Situacional en Terreno Escarpado y Reglas de Vuelo",
        "parrafos": [
            "El 31 de julio de 1992, el vuelo 311 de Thai Airways International, un Airbus A310-304 con 113 personas a bordo, se estrelló a 11.500 pies de altitud contra una cresta rocosa del Parque Nacional de Langtang en el Himalaya, mientras intentaba aproximarse al complejo aeropuerto de Katmandú, Nepal. No hubo sobrevivientes.",
            "Al iniciar el descenso, la tripulación experimentó una falla menor en el despliegue de los flaps. Mientras intentaban solucionar la anomalía técnica, los pilotos sufrieron una severa sobrecarga de trabajo y confusión espacial, solicitando virajes a un controlador nepalí inexperto que no contaba con radar para advertirles que se estaban adentrando hacia las cumbres más altas del planeta.",
            "El capitán se concentró de forma obsesiva en reprogramar la computadora de vuelo (FMS) en lugar de mantener la navegación básica y altitud segura, perdiendo la noción de hacia dónde apuntaba el morro del avión ('aviate, navigate, communicate'). El desastre subrayó la necesidad de procedimientos operativos estandarizados (SOP) rígidos en aeropuertos de montaña y la instalación obligatoria de radares de aproximación."
        ],
        "puntosClave": [
            "Fijación de la atención en un problema técnico secundario descuidando la tarea primordial de volar y vigilar el terreno.",
            "Navegación por instrumentos en valle cerrado de montaña sin apoyo de radar de vigilancia secundario en tierra.",
            "Dificultades de comunicación y barreras lingüísticas entre la tripulación y el controlador aéreo sobre la posición real.",
            "Consagración de la regla de oro operativa de la aviación moderna: primero volar (aviar), luego navegar y finalmente comunicar."
        ],
        "pregunta": "¿Mantienen sus líderes el enfoque en los parámetros críticos de seguridad cuando surgen fallas mecánicas secundarias que distraen la atención?",
        "fuente": "Civil Aviation Authority of Nepal (CAAN) Accident Investigation Commission & Airbus Technical Safety Report (1993)",
        "guionLargo": (
            "El 31 de julio de 1992, un Airbus con 113 personas chocó contra una cumbre del Himalaya al intentar aterrizar en Katmandú, Nepal. "
            "Al iniciar el descenso entre las montañas más altas del mundo, los flaps de las alas tuvieron una pequeña traba mecánica. "
            "En lugar de alejarse a una zona segura para resolverlo con calma, los pilotos se concentraron tanto en apretar botones en la computadora "
            "que perdieron la noción de hacia dónde iba el avión. Mientras discutían el fallo menor en cabina, el avión voló derecho hacia una pared "
            "rocosa cubierta de nubes. Esta tragedia reforzó la regla de oro que todo operador y piloto debe tatuarse en la memoria: ante cualquier problema, "
            "primero asegúrate de mantener el control y el rumbo seguro, y solo después ponte a resolver la avería técnica."
        ),
        "guionReel": "31 de julio de 1992: El vuelo Thai Airways 311 en el Himalaya. Una falla menor, distracción en cabina e impacto contra la montaña."
    }
]

print(f"Total de casos en JULIO_2027: {len(CASOS_JULIO)}")

# Generamos el archivo completo tools/batch_efemerides_2027_julio.py
# usando como plantilla la misma estructura de junio

with open(r"C:\D DCT\programas\hsefemeride\tools\batch_efemerides_2027_junio.py", "r", encoding="utf-8") as f:
    junio_code = f.read()

# Buscamos la parte del helper y de la logica
pos_data_start = junio_code.find("JUNIO_2027_DATA = [")
pos_helper_start = junio_code.find("def procesar_caso(")

header_code = junio_code[:pos_data_start]
# Adaptamos header
header_code = header_code.replace("MES DE JUNIO COMPLETO (Casos #152 al #181)", "MES DE JULIO COMPLETO (Casos #182 al #212)")
header_code = header_code.replace("CIERRE TOTAL DEL PRIMER SEMESTRE (181 DÍAS COMPLETOS DE 2027)", "INICIO DEL SEGUNDO SEMESTRE S2 (212 DÍAS DE 2027)")

helper_code = junio_code[pos_helper_start:]
# Adaptamos helper
helper_code = helper_code.replace("JUNIO_2027_DATA", "JULIO_2027_DATA")
helper_code = helper_code.replace("nuevos expedientes de Junio", "nuevos expedientes de Julio")
helper_code = helper_code.replace("181 expedientes (Primer semestre S1 100% completo)", "212 expedientes (Julio 100% completado)")
helper_code = helper_code.replace("151 expedientes (Cinco meses completos: Ene a May)", "181 expedientes (Primer semestre S1 100% completo)")
helper_code = helper_code.replace("Primer semestre S1 completo: Ene a Jun (181 expedientes)", "Siete meses completos: Ene a Jul (212 expedientes)")
helper_code = helper_code.replace("Primeros cinco meses completos: Ene a May (151 expedientes)", "Primer semestre S1 completo: Ene a Jun (181 expedientes)")
helper_code = helper_code.replace("2027 con 181 casos", "2027 con 212 casos")
helper_code = helper_code.replace("MES DE JUNIO COMPLETO", "MES DE JULIO COMPLETO")
helper_code = helper_code.replace("CASOS #152 AL #181", "CASOS #182 AL #212")
helper_code = helper_code.replace("CIERRE DEL PRIMER SEMESTRE (S1)", "AVANCE DEL SEGUNDO SEMESTRE (S2)")
helper_code = helper_code.replace("feat: Integrar Mes de Junio 2027 completo (#152 a #181 - Semestre 1 completo) en produccion", "feat: Integrar Mes de Julio 2027 completo (#182 a #212) en produccion")
helper_code = helper_code.replace("PRIMER SEMESTRE 2027 (ENE A JUN) COMPLETADO AL 100%! (Expedientes #001 al #181 en producción)", "MES DE JULIO 2027 COMPLETADO AL 100%! (Expedientes #001 al #212 en producción)")

casos_json_str = json.dumps(CASOS_JULIO, indent=4, ensure_ascii=False)
data_block = f"JULIO_2027_DATA = {casos_json_str}\n\n"

full_julio_code = header_code + data_block + helper_code

with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
    f.write(full_julio_code)

print(f"✓ {SCRIPT_PATH} creado exitosamente con {len(CASOS_JULIO)} casos de Julio.")
