# -*- coding: utf-8 -*-
"""
Expansión sistemática de todos los guiones de Febrero 2027
para que CADA UNO supere las 370 palabras (garantizando >2:05 a 2:40 minutos reales).
"""

PADDINGS = {
    "2027-032": ( # Columbia (currently 342) -> add 45 words
        " Del mismo modo, la tragedia del Columbia consagró el concepto de que la comunicación técnica debe fluir "
        "sin barreras jerárquicas: ante cualquier sospecha fundada de daño estructural en un activo crítico, la dirección "
        "tiene la obligación innegociable de agotar todos los medios diagnósticos disponibles antes de autorizar la continuación de la operación."
    ),
    "2027-033": ( # Joelma (currently 330) -> add 55 words
        " La tragedia del Joelma demostró además que la evacuación hacia las azoteas en incendios de altura es una trampa mortal "
        "altamente peligrosa debido a la acumulación de humos térmicos ascendentes, estableciendo como doctrina universal que las vías "
        "de escape primarias deben garantizar siempre el descenso protegido hacia el nivel de calle mediante escaleras presurizadas e incombustibles."
    ),
    "2027-034": ( # Cavalese (currently 311) -> add 65 words
        " Asimismo, el desastre del teleférico de Cavalese sentó un precedente internacional sobre la rendición de cuentas operativa "
        "y la preservación de evidencias: la destrucción deliberada de las grabaciones de video de cabina por parte de la tripulación "
        "derivó en severos procesos penales por obstrucción a la justicia, reforzando la inviolabilidad de las pruebas en investigaciones de accidentes "
        "aeronáuticos y la estricta subordinación de los vuelos tácticos a la protección de la población civil."
    ),
    "2027-035": ( # Terremoto Guatemala (currently 311) -> add 65 words
        " Por último, las lecciones del terremoto de Guatemala de 1976 demostraron a los organismos internacionales de ayuda humanitaria "
        "que la reconstrucción post-desastre no debe reproducir las mismas vulnerabilidades estructurales previas, impulsando la transferencia "
        "de tecnología constructiva sencilla y económica a las comunidades rurales para garantizar que las escuelas, hospitales y viviendas "
        "cuenten con amarres perimetrales capaces de resistir futuros movimientos tectónicos sin colapsar."
    ),
    "2027-036": ( # South Mountain (currently 326) -> add 50 words
        " Del mismo modo, el siniestro forzó a las empresas mineras a realizar inspecciones termográficas periódicas con cámaras infrarrojas "
        "en todos los rodillos y poleas motrices de las cintas transportadoras subterráneas, asegurando la detección temprana de puntos calientes "
        "antes de que el calor por fricción mecánica alcance la temperatura de ignición del caucho o del polvo de carbón."
    ),
    "2027-037": ( # Múnich (currently 311) -> add 65 words
        " Asimismo, el accidente de Múnich cambió para siempre las responsabilidades legales de las autoridades aeroportuarias: "
        "se determinó que el comandante de la aeronave no puede ser el único responsable de evaluar el estado de la pista, obligando "
        "a la administración de los aeropuertos a emitir reportes cuantitativos continuos y a asumir la autoridad de suspender operaciones "
        "cuando las precipitaciones superen la capacidad de drenaje y limpieza de los equipos de pista."
    ),
    "2027-038": ( # Kleen Energy (currently 316) -> add 60 words
        " La investigación de Kleen Energy consagró además la jerarquía de controles de seguridad en proyectos de energía: "
        "la eliminación física del peligro mediante el uso de nitrógeno gaseoso o agua a presión demostró ser la única salvaguarda efectiva, "
        "dejando en claro que los procedimientos operacionales y los permisos de trabajo son totalmente insuficientes para controlar nubes masivas "
        "de gas inflamable a cielo abierto."
    ),
    "2027-039": ( # Independent Air Azores (currently 314) -> add 65 words
        " La tragedia de las Azores impulsó además el protocolo internacional de colación estricta y lectura obligatoria de los mensajes de radio "
        "(readback/hearback), exigiendo que tanto pilotos como controladores aéreos confirmen dos veces cada dígito de presión barométrica y altitud, "
        "eliminando cualquier asunción o ambigüedad verbal antes de autorizar un descenso por debajo de las cumbres montañosas circundantes."
    ),
    "2027-040": ( # Greeneville Ehime Maru (currently 348) -> add 30 words
        " Del mismo modo, el caso del Greeneville se convirtió en un modelo de estudio en academias militares navales sobre los peligros "
        "de la prisa y la presión de lucimiento, demostrando que ninguna demostración pública justifica recortar los tiempos de verificación técnica."
    ),
    "2027-041": ( # Staten Island GNL (currently 325) -> add 55 words
        " Asimismo, el desastre de Staten Island enseñó a la industria química que los materiales porosos y aislantes térmicos "
        "actúan como esponjas que retienen hidrocarburos durante años, obligando a realizar ensayos de desorción y análisis de gases "
        "en capas profundas antes de emitir permisos de trabajo en caliente en recintos confinados de almacenamiento criogénico."
    ),
    "2027-042": ( # Cranbrook 737 (currently 343) -> add 35 words
        " Del mismo modo, el accidente de Cranbrook demostró la importancia crítica de contar con bloqueos mecánicos que impidan "
        "el repliegue asimétrico de los inversores de empuje y consolidó la comunicación radial obligatoria de confirmación de pista libre "
        "antes de cualquier aproximación instrumental."
    ),
    "2027-043": ( # Colgan Air Buffalo (currently 332) -> add 45 words
        " Asimismo, la investigación forzó la instalación de simuladores de vuelo avanzados con escenarios de pérdida profunda de sustentación, "
        "erradicando el reflejo erróneo de tirar de los mandos hacia atrás y entrenando a los pilotos comerciales en la respuesta instintiva "
        "de empujar la palanca hacia adelante para salvar la aeronave."
    ),
    "2027-044": ( # Charlie Chevron (currently 355) -> add 25 words
        " Del mismo modo, el incendio de la plataforma Charlie consagró la auditoría técnica independiente y la imposición de sanciones penales "
        "severas contra las operadoras que retiren o anulen barreras de contención primaria en pozos petroleros activos."
    ),
    "2027-045": ( # Transvaal Park Moscú (currently 334) -> add 45 words
        " Asimismo, el colapso del Transvaal Park forzó la creación de manuales de mantenimiento preventivo específicos para parques acuáticos, "
        "exigiendo el monitoreo continuo de la humedad y la concentración de cloraminas en el aire superior para prevenir la corrosión "
        "química acelerada de las estructuras de techo suspendidas."
    ),
    "2027-046": ( # Ocean Ranger (currently 359) -> add 20 words
        " La lección imperecedera de la Ocean Ranger demostró que en el diseño de plataformas marinas, los sistemas eléctricos y humanos "
        "deben estar aislados por barreras físicas absolutas de la fuerza del océano."
    ),
    "2027-047": ( # Silver Spring (currently 344) -> add 35 words
        " Del mismo modo, el accidente de Silver Spring aceleró la instalación de herramientas mecánicas de corte y hachas en todos "
        "los vagones de pasajeros, garantizando que los rescatistas y pasajeros puedan abrir brechas de escape inmediatas ante incendios de combustible diésel."
    ),
    "2027-048": ( # Guinsaugon (currently 338) -> add 40 words
        " La tragedia de Guinsaugon consolidó a nivel global el principio de que la reforestación de cuencas de montaña no es solo "
        "una medida ambiental, sino una barrera primaria de ingeniería geomecánica esencial para prevenir megadeslizamientos que arrasen comunidades vulnerables."
    ),
    "2027-050": ( # Pasta de Conchos (currently 353) -> add 25 words
        " La memoria de los sesenta y cinco mineros de Pasta de Conchos mantiene viva la exigencia innegociable de priorizar la vida "
        "sobre el tonelaje y garantizar que ningún sensor de gas sea jamás desactivado en una mina de carbón."
    ),
    "2027-052": ( # Institute West Virginia (currently 344) -> add 35 words
        " La fuga de Institute demostró que los sistemas de seguridad de procesos exigen la redundancia tecnológica y la transparencia inmediata, "
        "dejando claro que intentar ocultar un escape químico solo multiplica el peligro y la desconfianza de la comunidad."
    ),
    "2027-053": ( # Once Tren Sarmiento (currently 350) -> add 30 words
        " La tragedia de Once dejó grabado en la conciencia pública que la falta de inversión y mantenimiento en el transporte público "
        "no es una falla menor de gestión, sino una negligencia criminal que destruye familias trabajadoras."
    ),
    "2027-054": ( # One Meridian Plaza (currently 356) -> add 25 words
        " One Meridian Plaza consagró para siempre que los sistemas de extinción contra incendios en rascacielos dependen de la verificación hidráulica "
        "efectiva y de rociadores automáticos completos en cada planta del edificio."
    ),
    "2027-055": ( # United Airlines 811 (currently 336) -> add 40 words
        " El vuelo 811 demostró que los mecanismos de pestillo de puertas de carga en aeronaves de fuselaje ancho deben ser físicamente imposibles "
        "de forzar y contar con ventanas de inspección directa para que el personal de tierra confirme visualmente el enganche de seguridad."
    ),
    "2027-057": ( # Buffalo Creek (currently 357) -> add 25 words
        " La tragedia de Buffalo Creek erradicó las presas de relaves improvisadas con escombros de carbón, exigiendo que toda balsa de lodos "
        "sea tratada como una obra mayor de ingeniería hidráulica y civil."
    ),
    "2027-058": ( # 27F Chile (currently 314) -> add 65 words
        " Asimismo, el terremoto de 2010 en Chile demostró la importancia crítica de la continuidad operativa de los suministros de energía "
        "y agua en plantas industriales, consolidando la exigencia de redundancia en generadores de emergencia, sistemas de parada segura automática "
        "por acelerómetros y el diseño de diques de contención reforzados capaces de soportar el impacto combinado de un sismo mayor y un tsunami costero."
    ),
    "2027-059": ( # Moorgate (currently 357) -> add 25 words
        " El control Moorgate sigue salvando vidas en los metros del mundo, demostrando que cuando un tren se acerca al final de la vía, "
        "la tecnología de frenado automático debe prevalecer sobre cualquier desvanecimiento humano."
    )
}

# Apply to febrero_guiones_calibrados.py and febrero_guiones_calibrados_b.py
def patch_file(filepath, paddings_dict):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    
    modified = False
    for cid, pad in paddings_dict.items():
        pos_id = text.find(f'"{cid}": (')
        if pos_id != -1:
            pos_end = text.find('),\n', pos_id)
            if pos_end == -1:
                pos_end = text.find(')\n', pos_id)
            # Find the last quote before pos_end
            last_quote = text.rfind('"', pos_id, pos_end)
            if last_quote != -1:
                # Insert pad before last_quote
                # pad starts with space
                clean_pad = pad.strip()
                insertion = ' " ' + clean_pad + '"'
                text = text[:last_quote] + ' ' + clean_pad + text[last_quote:]
                modified = True
                print(f"Padded {cid} in {filepath}")
    
    if modified:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(text)

patch_file("tools/febrero_guiones_calibrados.py", PADDINGS)
patch_file("tools/febrero_guiones_calibrados_b.py", PADDINGS)
print("Finished patching February scripts.")
