# -*- coding: utf-8 -*-
with open("src_dev/index.html", "r", encoding="utf-8") as f:
    text = f.read()

pos20 = text.find('"id": "2027-020"')
pos21 = text.find('"id": "2027-021"')
print("Between 2027-020 and 2027-021:")
print(text[pos20+500:pos21+50])

pos31 = text.find('"id": "2027-031"')
pos32 = text.find('"id": "2027-032"')
print("\nBetween 2027-031 and 2027-032:")
print(text[pos31+500:pos32+50])
