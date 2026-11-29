# -*- coding: utf-8 -*-
with open("tools/build_enero_21_31_extended.py", "r", encoding="utf-8") as f:
    code = f.read()

import re

# Add to 2027-031
add_31 = (
    " Del mismo modo, la tragedia reforzó la obligación ineludible de capacitar a todo el personal administrativo "
    "y a los equipos de mantenimiento en la identificación temprana de olores extraños a gas, estableciendo canales "
    "de evacuación inmediata sin esperar a confirmar la magnitud de una fuga subterránea para salvar vidas en cualquier tipo de edificio."
)

m = re.search(r'("2027-031": \()(.*?)(\)\s*\n\})', code, re.DOTALL)
if m:
    content = m.group(2).strip()
    if content.endswith('"'):
        content = content[:-1]
    new_content = content + add_31 + '"'
    code = code[:m.start(2)] + new_content + code[m.end(2):]

# Add to 2027-022
add_22 = (
    " Por último, el accidente impulsó la creación de barreras de contención de hormigón celular y lechos de frenado "
    "especiales (EMAS) al final de las pistas de aterrizaje comerciales para desacelerar y atrapar con seguridad a las aeronaves "
    "que no logren detenerse a tiempo sobre superficies contaminadas."
)
m2 = re.search(r'("2027-022": \()(.*?)(\)\s*,)', code, re.DOTALL)
if m2:
    content2 = m2.group(2).strip()
    if content2.endswith('"'):
        content2 = content2[:-1]
    new_content2 = content2 + add_22 + '"'
    code = code[:m2.start(2)] + new_content2 + code[m2.end(2):]

with open("tools/build_enero_21_31_extended.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated 2027-031 and 2027-022")
