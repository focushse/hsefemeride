# -*- coding: utf-8 -*-
with open("src_dev/index.html", "r", encoding="utf-8") as f:
    html = f.read()

scriptStartTag = '<script>'
scriptEndTag = '</script>'
startIdx = html.rfind(scriptStartTag)
endIdx = html.rfind(scriptEndTag)
jsCode = html[startIdx + len(scriptStartTag):endIdx]

lines = jsCode.split("\n")
print(f"Total lines in extracted JS: {len(lines)}")
# let's look around line 8262
for i in range(max(0, 8255), min(len(lines), 8275)):
    print(f"{i+1}: {lines[i]}")
