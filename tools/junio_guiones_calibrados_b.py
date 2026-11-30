# -*- coding: utf-8 -*-
"""
Guiones Calibrados para Junio 2027 - Parte B (#167 al #181)
Estructura rigurosa en 4 actos:
1. Contexto operacional y antecedentes
2. Desarrollo de los hechos minuto a minuto
3. Dimensión humana y consecuencias del siniestro
4. Causa raíz sistémica y lección transferible hoy
Calibración: 380 a 430 palabras por guion (2:15 a 2:50 min reales con Kokoro ONNX a 0.86).
CIERRE DEL PRIMER SEMESTRE 2027 (181 DÍAS COMPLETOS).
"""

JUNIO_EXPANDED_B = {
    # Caso #167 - 16 de Junio: Derrumbe del Túnel de Vierzy
    "2027-167": (
        "La tarde del dieciséis de junio de mil novecientos setenta y dos, en el túnel ferroviario de Vierzy, un histórico paso subterráneo de mil cuatrocientos "
        "metros de longitud excavado en mil ochocientos sesenta y dos en la línea que conecta París con Laon en el norte de Francia, la infraestructura centenaria "
        "acusaba un desgaste silencioso pero crítico. Durante décadas, filtraciones continuas de aguas freáticas no canalizadas y la vibración constante del tráfico "
        "habían disuelto y desmoronado los morteros de cal que unían las piedras y ladrillos de la bóveda semicircular superior. "
        "Alrededor de las dieciocho horas con cincuenta minutos, sin ninguna advertencia sísmica previa, un tramo de sesenta metros de la bóveda colapsó súbitamente "
        "sobre las dos vías férreas principales, arrojando una montaña de cientos de toneladas de rocas, escombros y tierra compactada que taponó por completo el tubo oscuro. "
        "Apenas cinco minutos después del derrumbe, dos trenes de pasajeros repletos con cientos de trabajadores y familias que cruzaban en sentidos opuestos "
        "a más de ciento diez kilómetros por hora entraron a ciegas al túnel. Al carecer la línea de sensores de presencia de vía, cables de rotura continua "
        "o sistemas automáticos de bloqueo que alertaran a las tripulaciones de una obstrucción en el túnel, el primer convoy impactó de lleno contra el muro de piedra, "
        "descarrilando violentamente y doblándose sobre sí mismo. Segundos después, el segundo tren procedente de Laon embistió los restos del primero en un choque "
        "en cadena aterrador dentro de la galería estrecha. "
        "Ciento ocho personas perdieron la vida y ciento once resultaron con heridas graves y mutilaciones en el peor desastre de túneles en la historia moderna de Francia. "
        "La comisión investigadora ministerial sancionó la complacencia institucional respecto al mantenimiento preventivo de obras civiles históricas: "
        "las inspecciones de la época eran puramente visuales y superficiales, omitiendo auscultaciones geotécnicas profundas de la roca envolvente. "
        "La tragedia obligó a la compañía ferroviaria SNCF y a los operadores de transporte subterráneo del mundo a implementar brigadas técnicas de auscultación "
        "endoscópica periódica, georradares de penetración y sistemas de enclavamiento de señales automáticas acoplados a la integridad estructural de las bóvedas. "
        "Para los gestores de activos industriales, la lección es inapelable: toda obra de ingeniería, por monumental y sólida que parezca al ser construida, "
        "envejece inexorablemente; las estructuras históricas demandan un monitoreo geotécnico continuo para prevenir colapsos catastróficos."
    ),

    # Caso #168 - 17 de Junio: Explosión de la Refinería Pembroke
    "2027-168": (
        "La mañana del diecisiete de junio de mil novecientos noventa y cuatro, la refinería Texaco en Pembroke, en la costa de Gales, era una de las instalaciones "
        "petroquímicas más complejas del Reino Unido. A las siete horas con treinta minutos, una fuerte perturbación operativa provocó la detención de la unidad "
        "de craqueo catalítico fluido, generando la apertura automática de una válvula de control de condensado hacia el sistema colector de la antorcha o flare. "
        "Debido a un desperfecto mecánico interno no advertido, la válvula de mariposa quedó trabada en posición totalmente abierta al cien por ciento; sin embargo, "
        "en la pantalla gráfica de la sala de control computarizada, el software del sistema SCADA mostraba erróneamente un estado de válvula cerrada. "
        "Confiando ciegamente en la indicación falsa del monitor y desconcertados por una avalancha incesante de cientos de alarmas simultáneas que saturaron "
        "la capacidad cognitiva de los técnicos, los operadores continuaron recirculando hidrocarburos livianos durante más de cinco horas consecutivas. "
        "El tambor acumulador de antorcha o knock-out drum, diseñado únicamente para separar gotas ocasionales de líquido, se sobrellenó por completo. "
        "Los hidrocarburos líquidos inundaron la línea de gas de alivio de treinta pulgadas: sometida a un brutal golpe de ariete hidrostático y a una sobrepresión "
        "descomunal para la que no estaba calculada, la tubería de acero reventó violentamente en un codo elevado. "
        "Una densa nube de vapores inflamables de nafta y butano cubrió las unidades adyacentes y encontró una fuente de calor en un calentador de proceso cercano, "
        "detonando en una explosión masiva con una energía devastadora equivalente a varias toneladas de TNT. "
        "Veintiséis trabajadores resultaron gravemente heridos por quemaduras y metralla, destruyéndose múltiples secciones de la planta y desatándose un incendio "
        "que ardió descontrolado durante más de cuarenta y ocho horas. "
        "La exhaustiva investigación del Health and Safety Executive, HSE, del Reino Unido sentó precedentes de cumplimiento obligatorio para la industria petroquímica mundial: "
        "forzó la colocación de interruptores de nivel alto independientes con calificación SIL acoplados al corte automático de emergencia, y exigió la separación "
        "física absoluta entre los sistemas de control básico de procesos y los sistemas instrumentados de seguridad. "
        "La lección de Pembroke es fundamental para la seguridad de procesos: la red de antorcha es la última barrera de defensa de una planta; jamás debe tratarse "
        "como un depósito de descarte y ningún operador debe fiarse de un indicador visual sin confirmación física independiente en el terreno."
    ),

    # Caso #169 - 18 de Junio: Implosión del Sumergible Titan
    "2027-169": (
        "El dieciocho de junio de dos mil veintitrés, en medio de las gélidas aguas del Atlántico Norte a setecientos kilómetros de la costa de Terranova, "
        "el sumergible experimental Titan, operado por la empresa privada OceanGate, descendía hacia las profundidades abisales para realizar una inmersión turística "
        "comercial hacia el pecio del transatlántico Titanic a tres mil ochocientos metros de profundidad. "
        "A bordo viajaban cinco personas, entre ellas el fundador y director ejecutivo de la empresa, Stockton Rush, quien durante años había promovido públicamente "
        "el sumergible como una obra maestra de la innovación disruptiva. Sin embargo, detrás del discurso corporativo se escondía un desprecio temerario "
        "por la física de materiales y las normas de seguridad consolidadas: el casco cilíndrico de presión estaba construido con fibra de carbono de bobinado filamentoso "
        "de cinco pulgadas de espesor acoplada con anillos de titanio en los extremos. "
        "A diferencia de los metales isotrópicos como el titanio macizo o el acero forjado, la fibra de carbono compuesta es extremadamente vulnerable a los esfuerzos "
        "de compresión hidrostática cíclica profunda: cada inmersión previa a casi cuatrocientos bares de presión generaba microfracturas internas acumuladas "
        "y un fenómeno invisible de delaminación progresiva entre las capas de resina epóxica. "
        "OceanGate se negó deliberadamente a certificar el submarino con sociedades de clasificación naval independientes autorizadas, como DNV o el American Bureau of Shipping, "
        "calificando las normativas de 'obstáculo a la innovación', y despidió a sus directores técnicos que advirtieron por escrito sobre la debilidad del casco. "
        "A las nueve horas con cuarenta y cinco minutos de la mañana, mientras la nave alcanzaba los tres mil cuatrocientos metros, la estructura degradada colapsó "
        "instantáneamente bajo la brutal presión hidrostática: la implosión catastrófica pulverizó el sumergible en menos de treinta milisegundos, matando a sus cinco ocupantes "
        "de forma instantánea sin darles tiempo a percibir dolor. "
        "La investigación de la Guardia Costera de Estados Unidos y de organismos internacionales desnudó los peligros mortales de la arrogancia corporativa "
        "y el debilitamiento deliberado de los filtros de control de calidad bajo la bandera de la innovación tecnológica sin sustento científico. "
        "La tragedia del Titan dejó una advertencia imborrable para la ingeniería mundial: las leyes de la física y la resistencia de materiales no negocian "
        "con el marketing empresarial, y en ambientes extremos la certificación independiente es la única barrera ética que protege la vida humana."
    ),

    # Caso #170 - 19 de Junio: Explosión de Council Bluffs
    "2027-170": (
        "La tarde del diecinueve de junio de mil novecientos ochenta y dos, en la terminal de almacenamiento y despacho de granos de la empresa Scoular "
        "en Council Bluffs, Iowa, las faenas de trasvase de cereal operaban a máxima capacidad operativa para cumplir con los despachos ferroviarios de maíz. "
        "El complejo constaba de una batería de silos verticales de hormigón armado de más de treinta metros de altura interconectados por galerías subterráneas "
        "y torres de elevación de cangilones. En el cabezal superior de una de las fajas transportadoras, un rodamiento mecánico de alta velocidad que no había recibido "
        "lubricación preventiva en meses comenzó a desgastarse y friccionar metal contra metal, alcanzando temperaturas críticas superiores a los cuatrocientos grados centígrados. "
        "Alrededor de las catorce horas con quince minutos, la chumacera al rojo vivo encendió la densa nube de polvo fino de maíz en suspensión confinada "
        "dentro del conducto cerrado del elevador. "
        "La deflagración primaria provocó una onda de presión que recorrió las canalizaciones metálicas a velocidad sónica; al penetrar en las galerías inferiores "
        "y en las tolvas de hormigón, la onda expansiva levantó violentamente hacia el aire miles de toneladas de polvo orgánico acumulado durante años en vigas, "
        "pisos y repisas no limpiadas. Se desató la temida explosión secundaria en cadena: una bola de fuego colosal detonó dentro de la estructura confinada "
        "generando sobrepresiones internas descomunales que reventaron los muros de concreto macizo de dos pies de grosor como si fueran cáscaras de huevo. "
        "Cinco trabajadores perdieron la vida de forma fulminante y diez sufrieron quemaduras extremas, aplastamiento y mutilaciones graves, quedando la planta reducida a ruinas. "
        "La conmoción pública y las presiones sindicales obligaron a la Administración de Seguridad y Salud Ocupacional, OSHA, a emitir el histórico estándar federal "
        "veintinueve CFR mil novecientos diez punto doscientos setenta y dos, dedicado específicamente a la prevención de catástrofes en instalaciones de manejo de granos. "
        "La norma impuso la obligatoriedad de instalar monitores térmicos continuos en rodamientos, detectores de desalineación en fajas, sistemas de ventilación "
        "y aspiración de polvo certificados ATEX, y programas estrictos de orden y limpieza industrial permanente. "
        "La lección para la industria manufacturera y agropecuaria es universal: el polvo orgánico de cereales, azúcar o madera es un explosivo latente de enorme potencia; "
        "la limpieza implacable y el mantenimiento preventivo de componentes rotativos son las únicas barreras que evitan que una chispa destruya un complejo industrial."
    ),

    # Caso #171 - 20 de Junio: Vuelo RusAir 9605
    "2027-171": (
        "La noche del veinte de junio de dos mil once, el vuelo novecientos sesenta y cinco de RusAir, un trirreactor soviético Tupolev Tu-134 "
        "con cincuenta y dos ocupantes que cubría la ruta entre Moscú y Petrozavodsk en la República de Carelia, Rusia, inició su aproximación final "
        "hacia la pista uno nueve en medio de una meteorología pésima, con lluvias intensas, niebla cerrada y una visibilidad horizontal reducida "
        "a apenas trescientos metros con techo de nubes a treinta metros del suelo. "
        "Las condiciones imperantes estaban muy por debajo de los mínimos legales autorizados para ese aeródromo, el cual además carecía de un sistema "
        "de aterrizaje por instrumentos ILS moderno y solo disponía de balizas no direccionales rudimentarias. "
        "Al descender a través de la capa de nubes densas en plena oscuridad, el copiloto notó que no tenían ningún contacto visual con las luces de pista "
        "y sugirió con claridad al comandante iniciar de inmediato una maniobra de aproximación frustrada para dar la vuelta y dirigirse al aeropuerto alterno. "
        "Sin embargo, el comandante, dominado por una actitud autoritaria y una obstinación peligrosa, rechazó la sugerencia de su subordinado y decidió continuar descendiendo. "
        "Para intentar orientarse en la niebla, la tripulación utilizó informalmente un navegador satelital GPS portátil de consumo no homologado para aviación civil comercial. "
        "Apenas segundos después, mientras volaban a ciegas a doscientos ochenta kilómetros por hora, el tren de aterrizaje y las alas comenzaron a cercenar "
        "las copas de una hilera de pinos altos; el avión arrancó cables de alta tensión y se estrelló brutalmente contra una carretera situada a escasos metros "
        "de una zona residencial, incendiándose y partiéndose en múltiples secciones. "
        "Cuarenta y siete personas murieron en el impacto y entre las llamas, sobreviviendo únicamente cinco ocupantes con lesiones de extrema gravedad. "
        "El informe final del Comité Interestatal de Aviación, MAK, determinó que el comandante violó deliberadamente los procedimientos de seguridad aérea "
        "y que el navegante presentaba alcohol en la sangre, evidenciando una degradación total de la disciplina operativa y de la asertividad en la cabina. "
        "La tragedia forzó al gobierno ruso a retirar de forma definitiva toda la flota histórica de aviones Tupolev Tu-134 del servicio regular de pasajeros. "
        "La lección operativa es ineludible: en cualquier proceso crítico, si un miembro del equipo detecta una desviación de los parámetros seguros y solicita abortar la maniobra, "
        "la detención debe ser automática, respetada y acatada sin discusión por el resto de la organización."
    ),

    # Caso #172 - 21 de Junio: Explosión en Mina Beatrix
    "2027-172": (
        "La madrugada del veintiuno de junio de mil novecientos noventa y siete, en la mina de oro Beatrix, ubicada en la provincia del Estado Libre en Sudáfrica, "
        "una brigada de perforistas y operarios de extracción avanzaba en las labores de desarrollo de una galería profunda a más de ochocientos metros bajo la superficie. "
        "Históricamente, en la minería subterránea de roca dura y vetas auríferas del Witwatersrand, el gas metano o grisú se consideraba un riesgo prácticamente inexistente, "
        "reservado únicamente a las minas de carbón. Sin embargo, las fallas geológicas y diques tectónicos profundos intersecaban estratos sedimentarios carboníferos "
        "antiguos, permitiendo que el gas metano a alta presión migrara hacia las cavidades y frentes ciegos de la mina de oro, acumulándose en bolsas invisibles bajo el techo. "
        "Durante el turno anterior, los ventiladores auxiliares de manga que suministraban aire fresco al frente de avance habían sido apagados para realizar traslados de material "
        "y no fueron reencendidos por negligencia de los supervisores de turno. "
        "Al ingresar al frente ciego, los operarios omitieron realizar la medición atmosférica obligatoria con el explosímetro portátil antes de iniciar las labores. "
        "A las tres horas de la mañana, cuando un minero comenzó a accionar la perforadora neumática pesada, la fricción del barreno contra el cuarzo de roca generó chispas "
        "mecánicas que detonaron instantáneamente la bolsa de metano confinada en el techo. "
        "La explosión sacudió la galería subterránea desatando una onda de choque violenta que arrojó maquinaria y rocas sobre los operarios, desatando una llamarada "
        "que consumió el escaso oxígeno y generó niveles letales de monóxido de carbono. Diecisiete mineros perdieron la vida calcinados y asfixiados, "
        "y varios más resultaron con quemaduras críticas. "
        "La investigación del Departamento de Minerales y Energía de Sudáfrica sacudió a la industria minera internacional al derribar el mito de que las minas metálicas "
        "están exentas de atmósferas explosivas: demostró que la migración geológica de hidrocarburos es un peligro real en cualquier excavación subterránea profunda. "
        "El siniestro forzó la modificación de los códigos mineros en el continente, imponiendo la ventilación mecánica forzada continua e ininterrumpida las veinticuatro horas "
        "y la obligatoriedad de medir gases inflamables antes de autorizar cualquier tarea en frentes de trabajo. "
        "La lección para la ingeniería de túneles y minería es contundente: el gas metano no distingue de minerales; donde no hay ventilación activa y monitoreo riguroso, "
        "cualquier espacio subterráneo se convierte en una trampa explosiva mortal."
    ),

    # Caso #173 - 22 de Junio: El Río Cuyahoga en Llamas
    "2027-173": (
        "El mediodía del domingo veintidós de junio de mil novecientos sesenta y nueve, en la ciudad industrial de Cleveland, Ohio, el río Cuyahoga, "
        "que serpentea a través del corazón fabril de la urbe hacia el lago Erie, se prendió fuego de forma espectacular. "
        "Alimentadas por una densa capa flotante de aceites industriales residuales, lodos petroquímicos, pinturas y solventes vertidos de forma indiscriminada "
        "durante décadas por acerías, refinerías y fábricas químicas ribereñas, las llamas alcanzaron la altura de un edificio de cinco pisos sobre la superficie del agua, "
        "calcinando dos puentes ferroviarios de acero y amenazando depósitos industriales cercanos antes de que las lanchas de bomberos lograran sofocar el incendio. "
        "Aunque el río Cuyahoga ya se había incendiado al menos una decena de veces desde finales del siglo diecinueve sin generar mayor revuelo oficial, "
        "el siniestro de mil novecientos sesenta y nueve coincidió con el despertar de la conciencia ciudadana moderna. "
        "Un demoledor reportaje fotográfico publicado semanas después por la revista Time retrató la desolación ecológica del curso fluvial: describió al Cuyahoga "
        "como un río que 'no fluye, rezuma lodo negro' y donde no existía ninguna forma de vida marina vegetal o animal. "
        "El titular gráfico de un río de agua ardiendo en llamas causó una conmoción pública y política sin precedentes en toda la sociedad estadounidense. "
        "La indignación social fue el detonante decisivo que forzó al Congreso de los Estados Unidos a actuar con contundencia frente a décadas de complacencia corporativa: "
        "impulsó la creación formal de la Agencia de Protección Ambiental, la EPA, a finales de mil novecientos setenta, y llevó a la aprobación histórica "
        "de la Ley de Agua Limpia o Clean Water Act en mil novecientos setenta y dos, la cual prohibió el vertido directo de efluentes contaminantes a cauces navegables "
        "sin tratamiento previo certificado e impuso penalizaciones millonarias a las empresas infractoras. "
        "La imagen del Cuyahoga en llamas se convirtió en el símbolo universal del movimiento ecologista contemporáneo y de la responsabilidad ambiental corporativa. "
        "La lección para la industria contemporánea es innegociable: los ríos, lagos y mares no son vertederos de descarte gratuito; toda operación productiva "
        "tiene la obligación ética y legal de neutralizar sus residuos y proteger los recursos naturales hídricos compartidos por toda la sociedad."
    ),

    # Caso #174 - 23 de Junio: Atentado del Vuelo Air India 182
    "2027-174": (
        "La madrugada del veintitrés de junio de mil novecientos ochenta y cinco, el vuelo ciento ochenta y dos de Air India, un Boeing 747-237B "
        "bautizado Emperor Kanishka con trescientas veintinueve personas a bordo que volaba desde Montreal hacia Londres con destino final en Bombay, "
        "se desintegró súbitamente a treinta y un mil pies de altitud sobre el océano Atlántico frente a las costas suroccidentales de Irlanda. "
        "Una bomba de dinamita de grado militar, oculta en el interior de un sintoamplificador empaquetado en una maleta de equipaje en la bodega de carga delantera, "
        "detonó por la acción de un temporizador de relojería barométrica, abriendo un boquete en el fuselaje y cortando los controles vitales. "
        "No hubo sobrevivientes: las trescientas veintinueve personas perecieron en el acto o en la caída al mar, en lo que constituyó el peor acto de terrorismo "
        "en la historia de la aviación comercial hasta los atentados del once de septiembre de dos mil uno. "
        "La posterior investigación policial y de la Real Comisión Canadiense descubrió una vulnerabilidad de seguridad inconcebible en el sistema de facturación aeroportuaria: "
        "en el aeropuerto de Vancouver, un terrorista compró un billete bajo el nombre falso de M. Singh y exigió a la agente de facturación de Canadian Pacific "
        "que ingresara su maleta para los vuelos de conexión de Air India en Toronto y Montreal, a pesar de que el individuo no tenía un asiento confirmado en el vuelo transatlántico. "
        "Presionada por las largas colas y el retraso en el mostrador, la empleada cedió y despachó el equipaje sin comprobar la reserva confirmada. "
        "El terrorista jamás subió a bordo del avión, pero su maleta cargada de explosivos fue transferida y cargada sin ningún pasajero asociado a su control. "
        "La tragedia de Air India transformó para siempre los protocolos de seguridad aeroportuaria en el planeta: la Organización de Aviación Civil Internacional, "
        "OACI, aprobó la histórica norma de Conciliación Positiva de Pasajeros y Equipajes, conocida como Passenger-Baggage Reconciliation. "
        "Desde entonces, rige una regla universal estricta: ningún avión comercial puede despegar si la totalidad de las maletas en bodega no corresponden a pasajeros "
        "que hayan abordado físicamente el avión. Para la gestión de logística y seguridad de la cadena de suministro, la lección es absoluta: "
        "ninguna carga, bulto o paquete puede viajar en un sistema de transporte sin una verificación fehaciente de la custodia e identidad del remitente."
    ),

    # Caso #175 - 24 de Junio: Vuelo British Airways 009
    "2027-175": (
        "La noche del veinticuatro de junio de mil novecientos ochenta y dos, el vuelo cero cero nueve de British Airways, un Boeing 747-200 apodado City of Edinburgh "
        "con doscientos sesenta y tres ocupantes que cubría la ruta entre Kuala Lumpur y Perth, navegaba plácidamente a treinta y siete mil pies de altitud "
        "en medio de la noche cerrada sobre el océano Índico, al sur de la isla de Java en Indonesia. "
        "Súbitamente, los tripulantes comenzaron a observar un brillo electrostático azulado que envolvía las alas y el parabrisas de cabina, "
        "conocido como fuego de San Telmo, acompañado de un persistente olor a azufre y humo fino que penetró a través de los conductos de aire acondicionado. "
        "Sin que los pilotos lo supieran, el colosal jumbo había entrado de lleno en una nube invisible de ceniza volcánica seca expulsada horas antes por la erupción "
        "repentina del volcán Monte Galunggung. Al carecer las partículas de ceniza de humedad líquida, la columna volcánica no devolvía ecos en el radar meteorológico "
        "convencional de a bordo, el cual estaba diseñado únicamente para detectar gotas de agua y tormentas de lluvia. "
        "A las veintidós horas con cuarenta y cuatro minutos, el motor número cuatro comenzó a toser y lanzar llamaradas, apagándose de inmediato; "
        "en cuestión de dos minutos, los otros tres motores turbofán Rolls-Royce se apagaron en cadena uno tras otro. "
        "El jumbo de doscientas toneladas se transformó en un gigantesco planeador silencioso que comenzó a perder altitud de forma dramática a razón de dos mil pies por minuto. "
        "La causa física fue devastadora: al ingresar en las cámaras de combustión a más de mil cuatrocientos grados, la ceniza de roca silícea se fundió en vidrio líquido "
        "que cubrió y bloqueó los álabes de las turbinas, asfixiando el flujo de aire. "
        "Durante doce minutos agónicos de planeo hacia el mar, los pilotos mantuvieron la serenidad y ejecutaron las listas de emergencia; al descender a doce mil pies "
        "y salir de la nube, el aire más denso y frío solidificó y desprendió el vidrio quebradizo, permitiendo reencender milagrosamente los cuatro motores y aterrizar "
        "en Yakarta con el parabrisas completamente esmerilado por la abrasión. "
        "El incidente forzó a la OACI a crear el sistema mundial de Centros de Asesoramiento sobre Cenizas Volcánicas, VAAC, obligando a desviar y cancelar vuelos "
        "ante cualquier erupción. La lección operativa es contundente: jamás debe confiarse únicamente en sensores diseñados para un solo tipo de amenaza; "
        "en atmósferas con partículas reactivas, la información satelital externa es indispensable para salvaguardar las máquinas."
    ),

    # Caso #176 - 25 de Junio: Atentado de las Torres Khobar
    "2027-176": (
        "La noche del veinticinco de junio de mil novecientos noventa y seis, en la ciudad de Dhahran en la costa oriental de Arabia Saudita, "
        "el complejo residencial militar de las Torres Khobar albergaba a cientos de oficiales y aviadores de la Fuerza Aérea de los Estados Unidos "
        "que participaban en operaciones de patrullaje de exclusión aérea. A las veintidós horas con diez minutos, un camión cisterna para transporte de aguas residuales "
        "se estacionó sospechosamente junto a la valla perimetral de seguridad exterior, a escasos veinticinco metros del edificio residencial número ciento treinta y uno, "
        "un inmueble multifamiliar de hormigón armado de ocho plantas. Los dos ocupantes huyeron en un vehículo de escape secundario. "
        "A pesar de que los guardias del techo detectaron la amenaza e iniciaron una evacuación apresurada, apenas cuatro minutos después el camión detonó con una carga "
        "masiva de más de dos mil trescientos kilogramos de explosivo plástico militar. "
        "La colosal onda de choque pulverizó la fachada de hormigón más cercana; sin embargo, gracias a su robusto diseño antisísmico, el edificio no sufrió "
        "un colapso progresivo estructural total. La tragedia humana se gestó en un componente secundario no protegido: los millones de fragmentos de vidrio común "
        "de las ventanas de los dormitorios, que se quebraron en forma de lanzas afiladas y fueron proyectados al interior a velocidades supersónicas por la onda expansiva. "
        "Diecinueve militares estadounidenses murieron y cerca de quinientas personas de diversas nacionalidades resultaron heridas, en su gran mayoría con cortes profundos, "
        "pérdida de visión y mutilaciones causadas exclusivamente por la metralla de los cristales rotos. "
        "La investigación oficial del Departamento de Defensa de Estados Unidos, plasmada en el célebre Informe Downing, transformó los criterios mundiales de seguridad física "
        "y diseño arquitectónico de edificaciones críticas: estableció distancias mínimas obligatorias de alejamiento o standoff distance frente a perímetros externos "
        "y consagró el uso generalizado de láminas de poliéster de alta resistencia antiesquirlas en ventanas y el uso de vidrios laminados estructurales. "
        "La lección para la ingeniería de seguridad patrimonial y de instalaciones industriales es categórica: ante explosiones exteriores o sobrepresiones repentinas, "
        "el vidrio convencional no protegido se convierte en la principal arma mortal; la instalación de láminas antiesquirlas es una barrera pasiva económica que salva vidas."
    ),

    # Caso #177 - 26 de Junio: Accidente del Airbus A320 en Habsheim
    "2027-177": (
        "La tarde del veintiséis de junio de mil novecientos ochenta y ocho, durante el concurrido festival aéreo celebrado en el aeródromo de Habsheim "
        "en la región de Alsacia, Francia, más de quince mil espectadores aguardaban el debut en vuelo público del flamante Airbus A320, el primer avión comercial "
        "de pasajeros del mundo equipado con controles digitales fly-by-wire y una innovadora cabina de cristal gobernada por computadoras. "
        "La aeronave de Air France, con ciento treinta y seis pasajeros a bordo que disfrutaban de un vuelo chárter promocional, debía realizar una pasada rasante "
        "a baja velocidad a una altitud autorizada de cien pies sobre la pista con tren extendido y flaps abajo. "
        "Sin embargo, el comandante descendió deliberadamente muy por debajo de la cota mínima hasta alcanzar apenas treinta pies del suelo, prácticamente a ras de césped. "
        "Para mantener esa velocidad extremadamente baja, los motores turbofán CFM56 habían sido reducidos al ralentí mínimo de aproximación. "
        "A escasos metros del final de la pista, cuando el piloto divisó con alarma la masa de árboles del bosque circundante e intentó ascender, empujó las palancas "
        "de empuje a fondo para activar la potencia máxima de despegue y tiró de la palanca de mando hacia atrás. "
        "En ese instante se conjugaron dos factores críticos: los motores a reacción tardaron entre cuatro y cinco segundos en acelerar desde el ralentí hasta la potencia máxima "
        "debido a la inercia termomecánica natural de las turbinas, y las leyes de protección de envolvente de vuelo de la computadora del A320 impidieron al piloto "
        "elevar más el morro para evitar que la aeronave entrara en pérdida aerodinámica. "
        "Sin potencia suficiente ni altura para superar los obstáculos, el avión rozó las copas de los árboles, taló el bosque y se estrelló estrepitosamente incendiándose en el acto. "
        "Tres personas, entre ellas dos niños y una mujer con movilidad reducida, fallecieron atrapadas por el humo tóxico y treinta y seis sufrieron quemaduras y lesiones graves. "
        "El siniestro de Habsheim fue el primer accidente de una aeronave digital fly-by-wire en la historia comercial. "
        "Transformó radicalmente la filosofía de entrenamiento en cabinas automatizadas: enseñó a las tripulaciones que las computadoras de protección no pueden violar "
        "las leyes básicas de la física ni compensar el retardo de aceleración de las turbinas, e impuso la prohibición absoluta de realizar maniobras acrobáticas rasantes "
        "con pasajeros a bordo en espectáculos aéreos. Para la automatización industrial, la lección es rotunda: los sistemas de control digital son aliados formidables, "
        "pero los operadores deben comprender siempre los límites físicos reales de la maquinaria que gobiernan."
    ),

    # Caso #178 - 27 de Junio: Incendio de la Plataforma Enchova
    "2027-178": (
        "El dieciséis de agosto de mil novecientos ochenta y cuatro, cuyas recomendaciones regulatorias y directivas navales de pescantes se oficializaron "
        "un veintisiete de junio, la plataforma central Enchova PCE-1, operada por la estatal Petrobras en la cuenca de Campos frente a las costas de Río de Janeiro, "
        "era una de las instalaciones de extracción petrolera marina más estratégicas de Brasil. "
        "Durante las operaciones de perforación del pozo submarino siete-EN-dieciocho, se produjo un descontrol violento de pozo o blowout por una bolsa de gas a alta presión. "
        "El gas invadió la cubierta de perforación y detonó en una llamarada colosal que desató un incendio incontrolable, forzando la evacuación inmediata "
        "de más de doscientos trabajadores hacia los medios de salvamento marítimo. "
        "La tripulación se dirigió de manera ordenada a las cápsulas salvavidas cerradas suspendidas de pescantes metálicos. "
        "El bote salvavidas número cinco, una cápsula esférica de supervivencia cargada a su máxima capacidad con cuarenta y seis personas, fue izado por el pescante "
        "y comenzó a ser arriado por cables de acero hacia la superficie del mar desde una altura de más de veinte metros. "
        "En pleno descenso, sometido al peso dinámico de los ocupantes y al balanceo del viento, uno de los cables de sustentación del pescante, "
        "debilitado por una severa corrosión salina interna y falta de lubricación adecuada, se partió repentinamente con un sonido sordo. "
        "La cápsula quedó colgando verticalmente de un solo anclaje en una posición desesperada; segundos después, la tensión excesiva desgarró el enganche secundario, "
        "precipitando el bote en una caída libre mortal que impactó boca abajo contra el mar y chocó contra las vigas de acero sumergidas de la plataforma. "
        "Cuarenta y dos petroleros murieron aplastados y ahogados en el interior del bote cerrado en el peor desastre de evacuación de la industria offshore sudamericana. "
        "La catástrofe de Enchova forzó a Petrobras y a la Marina de Brasil a revolucionar por completo los estándares de seguridad de escape en alta mar: "
        "se aceleró la transición tecnológica mundial hacia los botes salvavidas cerrados de caída libre o free-fall lifeboats, que se lanzan al mar deslizándose "
        "por rampas inclinadas por gravedad sin cables vulnerables, y se impusieron ensayos no destructivos por partículas magnéticas obligatorios en todos los aparejos de izaje. "
        "La lección para toda la industria es contundente: los equipos de evacuación y rescate deben recibir un mantenimiento más riguroso que la propia maquinaria operativa; "
        "un sistema de emergencia que falla durante la evacuación transforma una maniobra de escape en una trampa fatal."
    ),

    # Caso #179 - 28 de Junio: Colapso del Puente del Río Mianus
    "2027-179": (
        "La madrugada del veintiocho de junio de mil novecientos ochenta y tres, en la transitada autopista Interestatal noventa y cinco sobre el río Mianus "
        "en la localidad de Greenwich, Connecticut, el flujo de vehículos comerciales y particulares avanzaba en la oscuridad de la noche. "
        "El puente, una estructura de acero construida en mil novecientos cincuenta y ocho por la que circulaban diariamente más de ochenta mil vehículos, "
        "incorporaba un diseño estructural con vanos suspendidos apoyados sobre conjuntos articulados de pasador y orejeta, conocidos en ingeniería como pin and hanger assemblies. "
        "A la una con treinta minutos de la madrugada, un tramo suspendido de calzada de treinta metros de longitud colapsó súbitamente y se desplomó al vacío hacia el río "
        "desde una altura de más de veinticinco metros. Dos camiones de gran tonelaje y dos automóviles cayeron al abismo antes de que se pudiera cortar el tráfico; "
        "tres conductores murieron en el acto y otros tres resultaron gravemente heridos. "
        "La exhaustiva investigación de la Junta Nacional de Seguridad en el Transporte, NTSB, determinó que el desastre se debió a la fractura de un solo pasador de acero "
        "en la viga exterior norte. Durante años, los tubos de drenaje pluvial del puente se habían obstruido con sedimentos y asfalto derramado durante repavimentaciones rutinarias, "
        "canalizando el agua de lluvia cargada de sales corrosivas de deshielo directamente sobre el conjunto mecánico del pasador oculto. "
        "El fenómeno electroquímico de corrosión expansiva u óxido empaquetado, conocido como rust packing, ejerció una tremenda fuerza lateral hacia afuera "
        "que empujó la placa de retención, rompió la chaveta y cortó el perno, permitiendo que la viga suspendida se saliera de su apoyo y cayera. "
        "El puente estaba clasificado como una estructura con elementos de fractura crítica, lo que significaba que la falla de un único componente aislaba el soporte "
        "y provocaba el colapso catastrófico de todo el vano al carecer de trayectorias alternativas de carga o redundancia estructural. "
        "El desastre del río Mianus conmocionó a los organismos de transporte de Norteamérica y forzó al Congreso a reformar el Programa Nacional de Inspección de Puentes, "
        "imponiendo ensayos no destructivos por ultrasonidos cada dos años en pasadores no visibles y prohibiendo la construcción de viaductos críticos sin redundancia. "
        "La lección para los ingenieros de mantenimiento es vital: ningún diseño mecánico debe depender de un solo punto de fractura crítica sin respaldo, "
        "y el mantenimiento rutinario de drenajes y desagües es tan vital para la estabilidad estructural como el propio acero resistente."
    ),

    # Caso #180 - 29 de Junio: Desastre Ferroviario de Viareggio
    "2027-180": (
        "La noche del veintinueve de junio de dos mil nueve, a las veintitrés horas con cuarenta y ocho minutos, un tren de mercancías pesadas compuesto por catorce vagones "
        "cisterna cargados con gas licuado de petróleo propano a presión transitaba a noventa kilómetros por hora ingresando a la estación ferroviaria de Viareggio, "
        "en la pintoresca región costera de la Toscana, Italia. "
        "Al cruzar las agujas de entrada a la estación, el eje delantero de ruedas del primer vagón cisterna, perteneciente a una empresa de arrendamiento ferroviario multinacional, "
        "se fracturó por completo de forma catastrófica. La rueda rota desestabilizó la cisterna, la cual descarriló violently, volcó sobre su lateral izquierdo "
        "y fue arrastrada sobre el balasto durante cientos de metros hasta golpear la punta afilada de una barandilla metálica de cambio de vía, la cual perforó el tanque "
        "de acero provocando una fisura de casi medio metro de longitud. "
        "Más de cuarenta toneladas de gas propano líquido sobrecalentado escaparon masivamente a la atmósfera en cuestión de segundos. Al ser un hidrocarburo más pesado "
        "que el aire, el propano frío no ascendió, sino que se arrastró a ras de suelo como una densa niebla blanca invisible que invadió los andenes de la estación "
        "y penetró por puertas y ventanas abiertas en los barrios residenciales adyacentes de Via Ponchielli, donde los vecinos dormían con las ventanas abiertas por el calor veraniego. "
        "Apenas tres minutos después de la fuga, una chispa eléctrica o un motor encendido detonó la colosal nube de gas en una gigantesca explosión de vapor no confinada. "
        "Una bola de fuego arrolladora barrió dos manzanas residenciales completas, derrumbando edificios de departamentos y calcinando automóviles a su paso. "
        "Treinta y dos personas murieron calcinadas o aplastadas mientras dormían en sus hogares, y más de cien resultaron con quemaduras devastadoras y amputaciones. "
        "La histórica investigación judicial italiana descubrió que el eje se fracturó por fatiga cíclica del metal originada en una microfisura corrosiva profunda "
        "que no había sido detectada durante la revisión de mantenimiento en talleres alemanes debido al uso deficiente de ensayos por ultrasonido. "
        "El juicio culminó con condenas penales sin precedentes a altos ejecutivos de las empresas ferroviarias y de mantenimiento. "
        "La catástrofe de Viareggio transformó la normativa europea de mercancías peligrosas: impuso la trazabilidad metalúrgica de ejes, auditorías independientes "
        "y la colocación de escudos protectores contra perforaciones en cisternas. Para el transporte hazmat, la lección es irrenunciable: "
        "la integridad de los componentes mecánicos de rodadura es la primera y última defensa contra catástrofes químicas en comunidades pobladas."
    ),

    # Caso #181 - 30 de Junio: Colisión Aérea del Gran Cañón
    "2027-181": (
        "La soleada mañana del treinta de junio de mil novecientos cincuenta y seis, dos de los aviones comerciales más modernos de la época despegaron "
        "con minutos de diferencia desde el Aeropuerto Internacional de Los Ángeles con destino a la costa este de los Estados Unidos: "
        "un Lockheed L-mil cuarenta y nueve Super Constellation de Trans World Airlines con setenta personas a bordo y un Douglas DC-7 de United Airlines "
        "con cincuenta y ocho ocupantes. Ambas aeronaves de largo alcance surcaban el cielo sobre el estado de Arizona a más de quinientos kilómetros por hora. "
        "En aquella época pionera de la aviación comercial, el control de tránsito aéreo por radar en tierra se limitaba exclusivamente a las áreas terminales "
        "de los grandes aeropuertos; una vez que los aviones ascendían a altitud de crucero sobre el interior del país, ingresaban en lo que se denominaba "
        "'espacio aéreo no controlado', donde la separación entre aeronaves dependía enteramente de la doctrina visual conocida como ver y ser visto. "
        "Para ofrecer a sus pasajeros una espectacular vista panorámica de las majestuosas gargantas del Gran Cañón y evitar imponentes nubes de tormenta aisladas, "
        "ambos capitanes solicitaron de manera independiente permiso a los controladores para volar a veintiún mil pies de altitud en condiciones de vuelo visual libre, "
        "sin que los centros de control tuvieran ninguna herramienta para advertir que las trayectorias de ambos aparatos convergían inexorablemente en el mismo punto geográfico. "
        "A las diez horas con treinta y dos minutos de la mañana, entre cúmulos de nubes a veintiún mil pies de altura sobre el abismo del cañón, los dos colosos del aire "
        "colisionaron violentamente en pleno vuelo: el plano exterior del ala izquierda y los empenajes del DC-7 cercenaron la triple cola del Super Constellation. "
        "Ambas aeronaves perdieron sustentación y se precipitaron en espirales incontrolables hacia el fondo de las gargantas rocosas, estrellándose a toda velocidad. "
        "Las ciento veintiocho personas a bordo de ambos aviones perecieron en el peor desastre de la aviación comercial del mundo hasta esa fecha. "
        "La conmoción pública y las audiencias en el Congreso forzaron una revolución institucional total en la navegación aérea: en mil novecientos cincuenta y ocho "
        "se aprobó la histórica Ley Federal de Aviación, disolviendo los viejos organismos ineficientes y creando la Administración Federal de Aviación, la FAA. "
        "Se destinaron cientos de millones de dólares para implementar la cobertura radar continua en todo el espacio aéreo, se impuso el control positivo obligatorio "
        "en altitud y se aceleró el desarrollo de transpondedores y sistemas anticolisión TCAS en cabina. "
        "La colisión del Gran Cañón consagró el principio sagrado del transporte aéreo moderno: la vigilancia pasiva humana es insuficiente a altas velocidades; "
        "solo el control positivo, la telemetría continua y la separación automatizada garantizan la seguridad de la vida humana en los cielos."
    ),
}
