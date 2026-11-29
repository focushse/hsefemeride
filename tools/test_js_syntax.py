# -*- coding: utf-8 -*-
import subprocess

with open("src_dev/index.html", "r", encoding="utf-8") as f:
    html = f.read()

scriptStartTag = '<script>'
scriptEndTag = '</script>'
startIdx = html.rfind(scriptStartTag)
endIdx = html.rfind(scriptEndTag)
jsCode = html[startIdx + len(scriptStartTag):endIdx]

with open("temp_test.js", "w", encoding="utf-8") as f:
    f.write(jsCode)

res = subprocess.run(["node", "-c", "temp_test.js"], capture_output=True, text=True)
print("Node check exit code:", res.returncode)
print("Output:\n", res.stderr)
