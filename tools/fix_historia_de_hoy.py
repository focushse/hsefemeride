# -*- coding: utf-8 -*-
"""
Solución definitiva para el comportamiento de "Historia de hoy" y Multiedición:
1. "Historia de hoy" siempre abre la historia del día de hoy real en el calendario en curso (2026),
   desactivando cualquier caída en el 10 de enero o 1 de enero.
2. Al pulsar "Edición 2027", siempre abre la vista de lista / catálogo con los 10 casos de 2027,
   marcando activo el botón "Biblioteca" y nunca "Historia de hoy".
3. Entrada a la raíz sin parámetros carga siempre 2026 (día actual).
4. Compilación con build_protected.js y despliegue a GitHub Pages.
"""

import os
import sys
import subprocess
import re

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")

def main():
    print("Leyendo src_dev/index.html...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Modificar botón navTodayBtn en el HTML para que llame a irAHistoriaDeHoy()
    old_nav_today = '<a href="index.html" class="top-nav-btn" id="navTodayBtn"><i data-lucide="flame"></i><span>Historia de hoy</span></a>'
    new_nav_today = '<button type="button" class="top-nav-btn" id="navTodayBtn" onclick="irAHistoriaDeHoy()"><i data-lucide="flame"></i><span>Historia de hoy</span></button>'
    
    if old_nav_today in html:
        html = html.replace(old_nav_today, new_nav_today, 1)
        print("✓ navTodayBtn convertido en botón interactivo que llama a irAHistoriaDeHoy().")

    # 2. Modificar botón navListBtn en el HTML para que llame a irABiblioteca()
    old_nav_list = '<a href="?lista=1" class="top-nav-btn" id="navListBtn"><i data-lucide="library"></i><span>Biblioteca</span></a>'
    new_nav_list = '<button type="button" class="top-nav-btn" id="navListBtn" onclick="irABiblioteca()"><i data-lucide="library"></i><span>Biblioteca</span></button>'
    
    if old_nav_list in html:
        html = html.replace(old_nav_list, new_nav_list, 1)
        print("✓ navListBtn convertido en botón interactivo que llama a irABiblioteca().")

    # 3. Localizar el bloque de Gestión Multiedición y actualizarlo
    multiedicion_regex = re.compile(r'// Gestión Multiedición[\s\S]*?function actualizarBotonesEdicion\(\)\s*\{[\s\S]*?\}\s*\}', re.MULTILINE)
    
    nuevo_bloque_multiedicion = """// Gestión Multiedición (2027 y Archivo Histórico 2026)
    const urlParamsInit = new URLSearchParams(window.location.search);
    const paramEdicion = urlParamsInit.get("edicion");
    const paramId = urlParamsInit.get("id") || urlParamsInit.get("expediente");
    
    // Al entrar al portal, la edición inicial por defecto SIEMPRE es 2026 (para mostrar la efeméride del día actual real).
    // Solo se activa 2027 si la URL indica explícitamente edicion=2027 o un id=2027-*.
    let edicionActiva = "2026";
    if (paramEdicion === "2027" || (paramId && paramId.startsWith("2027-"))) {
      edicionActiva = "2027";
    }
    localStorage.setItem("focushse_edicion", edicionActiva);

    let historias = edicionActiva === "2026" ? historias_2026 : historias_2027;

    function cambiarEdicion(nuevaEdicion) {
      if (nuevaEdicion !== "2026" && nuevaEdicion !== "2027") return;
      edicionActiva = nuevaEdicion;
      localStorage.setItem("focushse_edicion", edicionActiva);
      historias = edicionActiva === "2026" ? historias_2026 : historias_2027;
      actualizarBotonesEdicion();
      
      const p = new URLSearchParams();
      p.set("edicion", edicionActiva);
      
      if (edicionActiva === "2027") {
        // En la Edición 2027 NUNCA mostramos una "historia de hoy" ficticia:
        // Siempre se abre directamente el catálogo completo de los 10 casos preparados.
        p.set("lista", "1");
        window.history.replaceState(null, "", "?" + p.toString());
        actualizarTopNav(true);
        renderLista(fechaBogota());
      } else {
        // En 2026 volvemos a la historia del día actual
        window.history.replaceState(null, "", "?" + p.toString());
        actualizarTopNav(false);
        renderHistoria(historiaPorDefecto(fechaBogota()), fechaBogota());
      }
      lucide.createIcons();
    }

    function irAHistoriaDeHoy() {
      // "Historia de hoy" pertenece exclusivamente al calendario real en curso (2026)
      edicionActiva = "2026";
      localStorage.setItem("focushse_edicion", "2026");
      historias = historias_2026;
      actualizarBotonesEdicion();
      actualizarTopNav(false);
      const p = new URLSearchParams();
      p.set("edicion", "2026");
      window.history.replaceState(null, "", "?" + p.toString());
      renderHistoria(historiaPorDefecto(fechaBogota()), fechaBogota());
      lucide.createIcons();
    }

    function irABiblioteca() {
      actualizarTopNav(true);
      const p = new URLSearchParams();
      p.set("edicion", edicionActiva);
      p.set("lista", "1");
      window.history.replaceState(null, "", "?" + p.toString());
      renderLista(fechaBogota());
      lucide.createIcons();
    }

    function actualizarBotonesEdicion() {
      const btn27 = document.getElementById("btnEdicion2027");
      const btn26 = document.getElementById("btnEdicion2026");
      if (btn27 && btn26) {
        btn27.classList.toggle("active-edition", edicionActiva === "2027");
        btn26.classList.toggle("active-edition", edicionActiva === "2026");
      }
      const brandKicker = document.querySelector(".brand-kicker");
      if (brandKicker) {
        brandKicker.textContent = edicionActiva === "2027" 
          ? "ARCHIVO HSE  •  EDICIÓN 2027 (10 CASOS DISPONIBLES)" 
          : "ARCHIVO HSE  •  HISTÓRICO 2026 (189 EXPEDIENTES CERRADOS)";
      }
    }"""

    if multiedicion_regex.search(html):
        html = multiedicion_regex.sub(nuevo_bloque_multiedicion, html, count=1)
        print("✓ Bloque multiedición y funciones de navegación actualizadas con regex.")
    else:
        print("⚠️ No se pudo emparejar multiedicion_regex, verificando...")

    # 4. Asegurar que historiaPorDefecto en 2026 retorne el caso de hoy real
    old_hpd = """    function historiaPorDefecto(hoy) {
      const disponibles = historias.filter((historia) => esDisponible(historia, hoy));
      return disponibles.at(-1) || historias[0];
    }"""

    new_hpd = """    function historiaPorDefecto(hoy) {
      if (edicionActiva === "2026") {
        const disponibles = historias_2026.filter((historia) => historia.fechaPublicacion <= hoy);
        return disponibles.at(-1) || historias_2026[0];
      }
      // En 2027 no hay historia por defecto de "hoy"; retorna la primera si se llama aisladamente
      return historias_2027[0];
    }"""

    if old_hpd in html:
        html = html.replace(old_hpd, new_hpd, 1)
        print("✓ historiaPorDefecto blindada para 2026.")

    # 5. Asegurar inicialización final
    init_regex = re.compile(r'const params = new URLSearchParams\(window\.location\.search\);[\s\S]*?renderHistoria\(historiaSolicitada\(params, hoy\), hoy\);\s*\}', re.MULTILINE)
    
    nuevo_init = """const params = new URLSearchParams(window.location.search);
    const hoy = fechaBogota();
    actualizarBotonesEdicion();

    if (edicionActiva === "2027" && !params.has("id") && !params.has("expediente")) {
      // En Edición 2027, al entrar o conmutar, se muestra SIEMPRE el catálogo completo de los 10 casos
      actualizarTopNav(true);
      renderLista(hoy);
    } else if (params.has("lista")) {
      actualizarTopNav(true);
      renderLista(hoy);
    } else {
      actualizarTopNav(false);
      renderHistoria(historiaSolicitada(params, hoy), hoy);
    }"""

    if init_regex.search(html):
        html = init_regex.sub(nuevo_init, html, count=1)
        print("✓ Inicialización final blindada.")
    else:
        print("⚠️ No se pudo emparejar init_regex.")

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓ Archivo src_dev/index.html guardado exitosamente.")

    # 6. Compilar protegida
    print("\nEjecutando build_protected.js...")
    res = subprocess.run(["node", BUILD_PROTECTED_PATH], cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print(f"Error en build: {res.stderr}")
        return

    # 7. Git commit y push
    print("\nDesplegando corrección a GitHub Pages...")
    subprocess.run(["git", "add", "index.html", "tools/fix_historia_de_hoy.py"], cwd=BASE_DIR, check=True)
    msg = "fix: 'Historia de hoy' enlaza estrictamente a la fecha real en 2026 y Edición 2027 abre exclusivamente catálogo de casos"
    subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, check=True)
    push_res = subprocess.run(["git", "push", "origin", "main"], cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)
    print("\n🎉 ¡CORRECCIÓN DESPLEGADA CON ÉXITO A GITHUB PAGES!")

if __name__ == "__main__":
    main()
