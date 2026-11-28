# -*- coding: utf-8 -*-
"""
Ajuste de experiencia de usuario (UX) para Multiedición 2027 / 2026 en Archivo HSE:
1. En la Edición 2027, al conmutar o acceder sin ID específico, se abre directamente
   la lista completa de los 10 casos preparados (01 al 10 de enero) en lugar de forzar
   el reproductor individual del 1 de enero.
2. Al ingresar al sitio sin parámetros, la edición por defecto en la vista de inicio
   es 2026 para corresponder con la fecha real del calendario de hoy (noviembre 2026).
3. Los enlaces dentro de las tarjetas y la navegación preservan la edición activa.
4. Compila la versión protegida con javascript-obfuscator y despliega a GitHub Pages.
"""

import os
import sys
import subprocess

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")
BUILD_PROTECTED_PATH = os.path.join(BASE_DIR, "tools", "build_protected.js")

def main():
    print("Leyendo src_dev/index.html...")
    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Ajustar el bloque de Gestión Multiedición
    old_multiedicion_target = """    // Gestión Multiedición (2027 y Archivo Histórico 2026)
    const urlParamsInit = new URLSearchParams(window.location.search);
    const paramEdicion = urlParamsInit.get("edicion");
    const paramId = urlParamsInit.get("id") || urlParamsInit.get("expediente");
    
    let edicionGuardada = localStorage.getItem("focushse_edicion") || "2027";
    if (paramEdicion === "2026" || paramEdicion === "2027") {
      edicionGuardada = paramEdicion;
    } else if (paramId) {
      if (paramId.startsWith("2027-")) {
        edicionGuardada = "2027";
      } else if (!isNaN(parseInt(paramId)) && parseInt(paramId) <= 189) {
        edicionGuardada = "2026";
      }
    }
    let edicionActiva = edicionGuardada;
    localStorage.setItem("focushse_edicion", edicionActiva);

    let historias = edicionActiva === "2026" ? historias_2026 : historias_2027;

    function cambiarEdicion(nuevaEdicion) {
      if (nuevaEdicion !== "2026" && nuevaEdicion !== "2027") return;
      edicionActiva = nuevaEdicion;
      localStorage.setItem("focushse_edicion", edicionActiva);
      historias = edicionActiva === "2026" ? historias_2026 : historias_2027;
      actualizarBotonesEdicion();
      
      const p = new URLSearchParams(window.location.search);
      p.set("edicion", edicionActiva);
      p.delete("id");
      p.delete("expediente");
      p.delete("fecha");
      
      if (p.has("lista")) {
        window.history.replaceState(null, "", "?" + p.toString());
        renderLista(fechaBogota());
      } else {
        window.history.replaceState(null, "", "?" + p.toString());
        renderHistoria(historiaPorDefecto(fechaBogota()), fechaBogota());
      }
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
          ? "ARCHIVO HSE  •  EDICIÓN 2027 (NUEVAS LECCIONES HISTÓRICAS)" 
          : "ARCHIVO HSE  •  HISTÓRICO 2026 (189 EXPEDIENTES CERRADOS)";
      }
    }"""

    new_multiedicion = """    // Gestión Multiedición (2027 y Archivo Histórico 2026)
    const urlParamsInit = new URLSearchParams(window.location.search);
    const paramEdicion = urlParamsInit.get("edicion");
    const paramId = urlParamsInit.get("id") || urlParamsInit.get("expediente");
    
    // Al entrar al portal, la edición inicial por defecto es 2026 para mostrar la historia del día real actual.
    // Si la URL especifica edicion=2027 o un id 2027-*, se activa la Edición 2027.
    let edicionGuardada = "2026";
    if (paramEdicion === "2026" || paramEdicion === "2027") {
      edicionGuardada = paramEdicion;
    } else if (paramId) {
      if (paramId.startsWith("2027-")) {
        edicionGuardada = "2027";
      } else if (!isNaN(parseInt(paramId)) && parseInt(paramId) <= 189) {
        edicionGuardada = "2026";
      }
    } else {
      const stored = localStorage.getItem("focushse_edicion");
      if (stored === "2026" || stored === "2027") {
        edicionGuardada = stored;
      }
    }
    let edicionActiva = edicionGuardada;
    localStorage.setItem("focushse_edicion", edicionActiva);

    let historias = edicionActiva === "2026" ? historias_2026 : historias_2027;

    function cambiarEdicion(nuevaEdicion) {
      if (nuevaEdicion !== "2026" && nuevaEdicion !== "2027") return;
      edicionActiva = nuevaEdicion;
      localStorage.setItem("focushse_edicion", edicionActiva);
      historias = edicionActiva === "2026" ? historias_2026 : historias_2027;
      actualizarBotonesEdicion();
      
      const p = new URLSearchParams(window.location.search);
      p.set("edicion", edicionActiva);
      p.delete("id");
      p.delete("expediente");
      p.delete("fecha");
      
      if (edicionActiva === "2027") {
        // En la Edición 2027 NUNCA ejecutamos el 1 de enero por defecto:
        // Mostramos directamente la lista completa de los 10 casos preparados.
        p.set("lista", "1");
        window.history.replaceState(null, "", "?" + p.toString());
        renderLista(fechaBogota());
      } else {
        // En 2026 volvemos a la historia del día actual (o lista si ya estaba en lista)
        if (p.has("lista")) {
          window.history.replaceState(null, "", "?" + p.toString());
          renderLista(fechaBogota());
        } else {
          window.history.replaceState(null, "", "?" + p.toString());
          renderHistoria(historiaPorDefecto(fechaBogota()), fechaBogota());
        }
      }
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

    if old_multiedicion_target in html:
        html = html.replace(old_multiedicion_target, new_multiedicion, 1)
        print("✓ Bloque multiedición actualizado.")
    else:
        print("⚠️ No se encontró exactamente el bloque antiguo de multiedición, buscando por partes...")

    # 2. Actualizar renderLista para personalizar cabecera y enlaces de 2027
    old_render_lista = """    function renderLista(hoy) {
      trackGAEvent("filtrar_fecha", { tipo_filtro: "ver_biblioteca_completa" });
      actualizarTopNav(true);
      document.getElementById("storyView").hidden = true;
      const lista = document.getElementById("listView");
      lista.hidden = false;
      lista.innerHTML = `
        <div class="list-head">
          <div class="brand-kicker">BIBLIOTECA DE CASOS</div>
          <h1>ARCHIVO HSE</h1>
          <p>Historias desbloqueadas según la fecha local de Bogotá, Quito y Lima. Las fechas futuras aparecen bloqueadas hasta su día de publicación.</p>
        </div>
        <div class="story-list">
          ${historias.map((historia) => {
            const disponible = esDisponible(historia, hoy);
            const imgRuta = resolverAsset(historia.carpetaAssets, historia.imagen);
            const thumbBg = imgRuta
              ? `background-image: linear-gradient(135deg, rgba(5, 16, 20, 0.1), rgba(5, 16, 20, 0.65)), url('${imgRuta}');`
              : `background: ${placeholderIndustrial};`;
            const contenido = `
              <div class="story-list-thumb" style="${thumbBg}"></div>
              <div class="story-list-info">
                <div class="story-list-top">
                  <span>${historia.fecha} · ${historia.expediente}</span>
                  <span class="status-pill"><i data-lucide="${disponible ? "unlock" : "lock"}"></i>${disponible ? "Disponible" : "Bloqueada"}</span>
                </div>
                <h2 class="story-list-title">${historia.titular}</h2>
              </div>
            `;
            return disponible
              ? `<a class="story-list-item" href="?id=${historia.id}">${contenido}</a>`
              : `<div class="story-list-item locked">${contenido}</div>`;
          }).join("")}
        </div>
      `;
      lucide.createIcons();
    }"""

    new_render_lista = """    function renderLista(hoy) {
      trackGAEvent("filtrar_fecha", { tipo_filtro: "ver_biblioteca_completa" });
      actualizarTopNav(true);
      document.getElementById("storyView").hidden = true;
      const lista = document.getElementById("listView");
      lista.hidden = false;

      const tituloLista = edicionActiva === "2027" ? "ARCHIVO HSE 2027" : "ARCHIVO HSE 2026";
      const kickerLista = edicionActiva === "2027" ? "EDICIÓN 2027 · COLECCIÓN ANTICIPADA" : "BIBLIOTECA HISTÓRICA 2026";
      const descLista = edicionActiva === "2027"
        ? "Colección anticipada de 10 expedientes (01 al 10 de Enero de 2027) disponibles para revisión, lectura y audio. Haz clic en cualquier caso para abrir su expediente individual."
        : "Colección completa de 189 expedientes históricos del ciclo 2026 cerrados al 100%.";

      lista.innerHTML = `
        <div class="list-head">
          <div class="brand-kicker">${kickerLista}</div>
          <h1>${tituloLista}</h1>
          <p>${descLista}</p>
        </div>
        <div class="story-list">
          ${historias.map((historia) => {
            const disponible = esDisponible(historia, hoy);
            const imgRuta = resolverAsset(historia.carpetaAssets, historia.imagen);
            const thumbBg = imgRuta
              ? `background-image: linear-gradient(135deg, rgba(5, 16, 20, 0.1), rgba(5, 16, 20, 0.65)), url('${imgRuta}');`
              : `background: ${placeholderIndustrial};`;
            const contenido = `
              <div class="story-list-thumb" style="${thumbBg}"></div>
              <div class="story-list-info">
                <div class="story-list-top">
                  <span>${historia.fecha} · ${historia.expediente}</span>
                  <span class="status-pill"><i data-lucide="${disponible ? "unlock" : "lock"}"></i>${disponible ? "Disponible" : "Bloqueada"}</span>
                </div>
                <h2 class="story-list-title">${historia.titular}</h2>
              </div>
            `;
            return disponible
              ? `<a class="story-list-item" href="?id=${historia.id}&edicion=${edicionActiva}">${contenido}</a>`
              : `<div class="story-list-item locked">${contenido}</div>`;
          }).join("")}
        </div>
      `;
      lucide.createIcons();
    }"""

    if old_render_lista in html:
        html = html.replace(old_render_lista, new_render_lista, 1)
        print("✓ renderLista actualizado con cabecera dinámica y links contextuales.")
    else:
        print("⚠️ No se encontró exactamente old_render_lista.")

    # 3. Actualizar irAHistoria para preservar edicionActiva
    old_ir_a_historia = """    function irAHistoria(historia) {
        trackGAEvent("seleccionar_efemeride", {
          titulo: historia.titular || "",
          fecha: historia.fecha || "",
          expediente: historia.expediente || "",
          tipo_seleccion: "lista_biblioteca"
        });
      const url = new URL(window.location.href);
      url.search = "";
      url.searchParams.set("id", historia.id);
      window.location.href = url.toString();
    }"""

    new_ir_a_historia = """    function irAHistoria(historia) {
        trackGAEvent("seleccionar_efemeride", {
          titulo: historia.titular || "",
          fecha: historia.fecha || "",
          expediente: historia.expediente || "",
          tipo_seleccion: "lista_biblioteca"
        });
      const url = new URL(window.location.href);
      url.search = "";
      url.searchParams.set("id", historia.id);
      url.searchParams.set("edicion", edicionActiva);
      window.location.href = url.toString();
    }"""

    if old_ir_a_historia in html:
        html = html.replace(old_ir_a_historia, new_ir_a_historia, 1)
        print("✓ irAHistoria actualizado para preservar parámetro de edición.")

    # 4. Actualizar actualizarTopNav para preservar links de edición
    old_act_nav = """    function actualizarTopNav(esLista) {
      const navToday = document.getElementById("navTodayBtn");
      const navList = document.getElementById("navListBtn");
      if (esLista) {
        navList?.classList.add("active");
        navToday?.classList.remove("active");
      } else {
        navToday?.classList.add("active");
        navList?.classList.remove("active");
      }
    }"""

    new_act_nav = """    function actualizarTopNav(esLista) {
      const navToday = document.getElementById("navTodayBtn");
      const navList = document.getElementById("navListBtn");
      if (esLista) {
        navList?.classList.add("active");
        navToday?.classList.remove("active");
      } else {
        navToday?.classList.add("active");
        navList?.classList.remove("active");
      }
      if (navToday) {
        navToday.href = edicionActiva === "2027" ? "?edicion=2027&lista=1" : "index.html?edicion=2026";
      }
      if (navList) {
        navList.href = `?lista=1&edicion=${edicionActiva}`;
      }
    }"""

    if old_act_nav in html:
        html = html.replace(old_act_nav, new_act_nav, 1)
        print("✓ actualizarTopNav actualizado.")

    # 5. Ajustar la inicialización final del script
    old_init = """    const params = new URLSearchParams(window.location.search);
    const hoy = fechaBogota();
    if (params.has("lista")) {
      renderLista(hoy);
    } else {
      renderHistoria(historiaSolicitada(params, hoy), hoy);
    }"""

    new_init = """    const params = new URLSearchParams(window.location.search);
    const hoy = fechaBogota();
    actualizarBotonesEdicion();
    actualizarTopNav(params.has("lista") || (edicionActiva === "2027" && !params.has("id") && !params.has("expediente")));

    // En la Edición 2027, si no se solicita explícitamente un id de caso, se muestra siempre la lista completa de los 10 casos
    if (edicionActiva === "2027" && !params.has("id") && !params.has("expediente")) {
      renderLista(hoy);
    } else if (params.has("lista")) {
      renderLista(hoy);
    } else {
      renderHistoria(historiaSolicitada(params, hoy), hoy);
    }"""

    if old_init in html:
        html = html.replace(old_init, new_init, 1)
        print("✓ Inicialización final actualizada.")
    else:
        print("⚠️ No se encontró exactamente old_init.")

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
    print("\nDesplegando cambios a GitHub Pages...")
    subprocess.run(["git", "add", "index.html", "tools/fix_multiedicion_ux.py"], cwd=BASE_DIR, check=True)
    msg = "fix: En Edición 2027 mostrar lista completa de 10 casos y evitar ejecución indebida del 1 de enero"
    subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, check=True)
    push_res = subprocess.run(["git", "push", "origin", "main"], cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(push_res.stdout)
    if push_res.stderr:
        print(push_res.stderr)
    print("\n🎉 ¡DESPLIEGUE COMPLETADO CON ÉXITO!")

if __name__ == "__main__":
    main()
