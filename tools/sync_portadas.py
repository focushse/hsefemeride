# -*- coding: utf-8 -*-
"""
Auditor y Sincronizador Completo de Portadas para Archivo HSE:
1. Escanea cada expediente en src_dev/index.html.
2. Si existe portada.jpeg o portada.jpg en la carpeta del disco, actualiza la propiedad 'imagen'.
3. Recompila index.html con build_protected.js.
4. Hace git add, git commit y git push automático a GitHub Pages.
"""

import os
import sys
import re
import json
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")
SRC_DEV_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")

def main():
    print("Iniciando escaneo y sincronización de portadas...")
    with open(SRC_DEV_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    start_tag = "const historias = ["
    start_idx = content.find(start_tag)
    end_idx = content.find("];", start_idx)

    if start_idx == -1 or end_idx == -1:
        print("❌ Error: No se pudo localizar el array historias en src_dev/index.html")
        return

    # Usar node para parsear el array fielmente
    parse_script = f"""
    const fs = require('fs');
    const content = fs.readFileSync('{SRC_DEV_PATH.replace(os.sep, '/')}', 'utf8');
    const startIdx = content.indexOf('{start_tag}');
    const endIdx = content.indexOf('];', startIdx);
    const scriptStr = content.substring(startIdx, endIdx + 2) + '; return historias;';
    const historias = new Function(scriptStr)();
    console.log(JSON.stringify(historias));
    """
    node_res = subprocess.run(["node", "-e", parse_script], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    historias = json.loads(node_res.stdout)

    cambios = 0
    historias_actualizadas = []

    for h in historias:
        carpeta_rel = h.get("carpetaAssets", "").strip("/").replace("assets/efemerides/", "")
        folder_path = os.path.join(ASSETS_DIR, carpeta_rel)
        files = os.listdir(folder_path) if os.path.exists(folder_path) else []

        img_ideal = "portada.png"
        if "portada.jpeg" in files:
            img_ideal = "portada.jpeg"
        elif "portada.jpg" in files:
            img_ideal = "portada.jpg"
        elif "portada.png" in files:
            img_ideal = "portada.png"

        img_actual = h.get("imagen", "portada.png")
        if img_actual != img_ideal:
            cambios += 1
            print(f"  📸 [#{h['id']} - {h['fecha']}] {h['titular'][:35]}: {img_actual} -> {img_ideal}")
            h["imagen"] = img_ideal

        historias_actualizadas.append(h)

    print(f"\nTotal de portadas actualizadas a JPEG/JPG: {cambios}")

    if cambios > 0:
        # Reconstruir array en src_dev/index.html
        js_items = []
        for h in historias_actualizadas:
            js_str = json.dumps(h, ensure_ascii=False, indent=8)
            js_str = "      " + js_str.replace("\n", "\n      ")
            js_items.append(js_str)

        nuevo_array = "\n" + ",\n".join(js_items) + "\n    "
        nuevo_html = content[:start_idx + len(start_tag)] + nuevo_array + content[end_idx:]

        with open(SRC_DEV_PATH, "w", encoding="utf-8") as f:
            f.write(nuevo_html)
        print("✓ src_dev/index.html guardado con las nuevas referencias de portada.")

        # Recompilar para producción
        print("\nEjecutando build_protected.js para compilar producción...")
        subprocess.run(["node", BUILD_PROTECTED_PATH], cwd=BASE_DIR, check=True)

    # Verificar si hay archivos en git para subir (imágenes nuevas o index.html modificado)
    status_res = subprocess.run(["git", "status", "--porcelain"], cwd=BASE_DIR, stdout=subprocess.PIPE, text=True)
    if status_res.stdout.strip():
        print("\n🚀 Cambios detectados. Enviando imágenes y código a GitHub Pages...")
        subprocess.run(["git", "add", "-A"], cwd=BASE_DIR, check=True)
        commit_msg = f"feat: Sincronizar {cambios} nuevas portadas graficas en alta resolucion y desplegar"
        subprocess.run(["git", "commit", "-m", commit_msg], cwd=BASE_DIR, check=True)
        push_res = subprocess.run(["git", "push", "origin", "main"], cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        print(push_res.stdout)
        if push_res.stderr:
            print(push_res.stderr)
        print("\n🎉 ¡Todas las imágenes y cambios quedaron sincronizados y subidos a GitHub Pages!\n")
    else:
        print("\n✓ No hay archivos pendientes en git; el repositorio ya está al día.")

if __name__ == "__main__":
    main()
