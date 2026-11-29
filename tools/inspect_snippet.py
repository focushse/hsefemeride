# -*- coding: utf-8 -*-
with open("src_dev/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Let's inspect around 2027-021 in src_dev/index.html
pos21 = html.find('"id": "2027-021"')
print("Snippet around 2027-021:")
print(html[pos21-100:pos21+1200])
