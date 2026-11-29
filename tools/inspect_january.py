# -*- coding: utf-8 -*-
import json
import re

for filename in ['batch_efemerides_2027_001_010.py', 'batch_efemerides_2027_011_020.py', 'batch_efemerides_2027_021_031.py']:
    path = f'tools/{filename}'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    matches = re.findall(r'"id":\s*"(2027-\d+)"', content)
    print(f"{filename}: {len(matches)} casos -> {matches}")
