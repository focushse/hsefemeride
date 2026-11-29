# -*- coding: utf-8 -*-
with open("tools/build_enero_21_31_extended.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's adjust scripts that are below 365 words

# 2027-023 (Shell Montreal) - currently 331 words -> add 40 words
add_023 = (
    " Del mismo modo, la catástrofe demostró la importancia crítica de instalar detectores fijos de mezclas "
    "inflamables con alarmas sonoras vinculadas a válvulas de corte automático a control remoto, evitando que "
    "una fuga en una tubería secundaria se convierta en una conflagración que consuma la refinería entera."
)

# 2027-024 (Coalbrook) - currently 353 words -> add 20 words
add_024 = (
    " La tragedia de Coalbrook sigue siendo recordada en la minería mundial como la prueba irrefutable de que la geomecánica "
    "y la estabilidad del terreno son barreras de vida o muerte que jamás deben someterse a la rentabilidad económica."
)

# 2027-025 (Brumadinho) - currently 335 words -> add 35 words
add_025 = (
    " Asimismo, el desastre aceleró el monitoreo satelital por radar interferométrico en tiempo real para detectar "
    "deformaciones milimétricas en presas críticas, garantizando que ante cualquier indicio de inestabilidad geomecánica "
    "se evacúe inmediatamente a las comunidades aguas abajo."
)

# 2027-026 (Gujarat Bhuj) - currently 318 words -> add 50 words
add_026 = (
    " Por último, el sismo de Gujarat evidenció la necesidad imperiosa de contar con protocolos de aislamiento y drenaje "
    "rápido de líneas de combustible ante movimientos telúricos, garantizando que las instalaciones industriales cuenten con "
    "sistemas de extinción independientes con fuentes de energía auxiliar totalmente redundantes y protegidas contra el sismo."
)

# 2027-027 (Apolo 1) - currently 346 words -> add 25 words
add_027 = (
    " Esta dolorosa lección demostró que ante atmósferas enriquecidas con oxígeno, los márgenes de seguridad convencionales "
    "se anulan por completo, requiriendo un control estricto de cualquier fuente de energía estática o eléctrica."
)

# 2027-028 (Challenger) - currently 338 words -> add 35 words
add_028 = (
    " Challenger transformó para siempre la cultura industrial aeroespacial, instaurando la doctrina de que los límites "
    "operativos de diseño y las recomendaciones de los ingenieros en el terreno son mandatorios y tienen prioridad absoluta "
    "sobre cualquier presión comercial o política de calendario."
)

# 2027-029 (West Pharmaceutical) - currently 331 words -> add 40 words
add_029 = (
    " A partir de este desastre, la norma NFPA 654 consagró la obligación de instalar paneles de venteo de explosión certificados, "
    "sistemas de supresión de llama y programas de aspiración neumática de polvos en áreas elevadas para impedir que el polvo latente "
    "destruya una planta industrial."
)

# 2027-030 (Baia Mare) - currently 309 words -> add 60 words
add_030 = (
    " La tragedia demostró además que los efectos de un vertido químico de relaves no reconocen fronteras políticas ni territoriales, "
    "consolidando la exigencia internacional de planes de contingencia transfronterizos coordinados y de auditorías técnicas independientes "
    "sobre la estabilidad física y química de todas las presas de residuos tóxicos antes de cada temporada de lluvias y deshielos."
)

# 2027-031 (Torre Pemex) - currently 324 words -> add 45 words
add_031 = (
    " Asimismo, el evento obligó a las empresas a incorporar planes de gestión de riesgos en instalaciones corporativas no fabriles, "
    "exigiendo permisos de trabajo en caliente y monitoreo de atmósferas explosivas incluso en tareas rutinarias de mantenimiento "
    "eléctrico en sótanos y espacios confinados para proteger permanentemente a todo el personal."
)

import re

def append_to_case(code_text, case_id, extra_text):
    # Find the end of the string for case_id
    pattern = rf'("{case_id}": \([^\)]+)"'
    # Find match
    m = re.search(rf'("{case_id}": \()(.*?)(\)\s*,)', code_text, re.DOTALL)
    if m:
        content = m.group(2).strip()
        # strip trailing quote
        if content.endswith('"'):
            content = content[:-1]
        new_content = content + extra_text + '"'
        return code_text[:m.start(2)] + new_content + code_text[m.end(2):]
    return code_text

code = append_to_case(code, "2027-023", add_023)
code = append_to_case(code, "2027-024", add_024)
code = append_to_case(code, "2027-025", add_025)
code = append_to_case(code, "2027-026", add_026)
code = append_to_case(code, "2027-027", add_027)
code = append_to_case(code, "2027-028", add_028)
code = append_to_case(code, "2027-029", add_029)
code = append_to_case(code, "2027-030", add_030)
code = append_to_case(code, "2027-031", add_031)

with open("tools/build_enero_21_31_extended.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build_enero_21_31_extended.py")
