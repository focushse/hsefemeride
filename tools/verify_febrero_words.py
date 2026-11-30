# -*- coding: utf-8 -*-
from febrero_guiones_calibrados import FEBRERO_EXPANDED
from febrero_guiones_calibrados_b import FEBRERO_EXPANDED_B

all_feb = {}
all_feb.update(FEBRERO_EXPANDED)
all_feb.update(FEBRERO_EXPANDED_B)

print(f"Total casos en Febrero: {len(all_feb)}")
all_over_360 = True
for cid in sorted(all_feb.keys()):
    text = all_feb[cid]
    words = len(text.split())
    est_dur = words * 0.334
    status = "OK (>2m)" if words >= 360 else "BAJO (<360)"
    if words < 360:
        all_over_360 = False
    print(f"  {cid}: {words} palabras -> Est: {est_dur:.1f}s ({int(est_dur//60)}:{int(est_dur%60):02d}) [{status}]")

print(f"\n¿Todos superan 360 palabras (>=2 minutos)? {all_over_360}")
