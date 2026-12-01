# -*- coding: utf-8 -*-
"""
Migración segura y reanudable de estructura de carpetas en assets/efemerides/:
  Antes:  assets/efemerides/<YYYY-MM-DD-slug>/
  Ahora:  assets/efemerides/2026/<MM-DD>_<YYYY-MM-DD-slug>/
          assets/efemerides/2027/<MM-DD>_<YYYY-MM-DD-slug>/

Garantías:
- Totalmente reanudable y tolerante a bloqueos momentáneos de Windows (WinError 32).
- Preserva intactos TODOS los archivos internos de cada carpeta (portada.png, portada.jpeg, audios, dossiers).
- Actualiza carpetaAssets en historias_2026 y historias_2027 dentro de src_dev/index.html.
"""

import os
import re
import sys
import time
import json
import shutil

BASE_DIR = r"C:\D DCT\programas\hsefemeride"
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "efemerides")
SRC_DEV_INDEX_PATH = os.path.join(BASE_DIR, "src_dev", "index.html")


def extract_json_array(html: str, var_name: str):
    tag = f"const {var_name} = ["
    s_idx = html.find(tag)
    if s_idx == -1:
        raise ValueError(f"No se encontró {tag}")
    e_idx = html.find("];", s_idx)
    if e_idx == -1:
        raise ValueError(f"No se encontró cierre ]; para {var_name}")
    arr_start = s_idx + len(tag) - 1
    arr_end = e_idx + 1
    data = json.loads(html[arr_start:arr_end])
    return data, arr_start, arr_end


def safe_move_dir(src_abs: str, dst_abs: str, locked_empty: list):
    """Mueve src_abs -> dst_abs con reintentos y soporte para reanudación limpia."""
    if src_abs == dst_abs:
        return "unchanged"

    src_exists = os.path.isdir(src_abs)
    dst_exists = os.path.isdir(dst_abs)

    if dst_exists and not src_exists:
        return "already_moved"

    if dst_exists and src_exists:
        # Si ya se movió antes y quedó vacío por bloqueo, intentar borrar carpeta vacía
        rem = os.listdir(src_abs)
        if not rem:
            for _ in range(5):
                try:
                    os.rmdir(src_abs)
                    return "cleaned_empty"
                except PermissionError:
                    time.sleep(0.4)
            locked_empty.append(src_abs)
            return "locked_empty"
        else:
            # Mover archivos restantes sin sobrescribir innecesariamente
            for fname in rem:
                s_f = os.path.join(src_abs, fname)
                d_f = os.path.join(dst_abs, fname)
                if not os.path.exists(d_f):
                    shutil.move(s_f, d_f)
                else:
                    os.remove(s_f)
            try:
                os.rmdir(src_abs)
                return "merged_and_cleaned"
            except PermissionError:
                locked_empty.append(src_abs)
                return "locked_empty"

    # Caso normal: src existe y dst no existe
    for attempt in range(5):
        try:
            os.rename(src_abs, dst_abs)
            return "renamed"
        except PermissionError:
            time.sleep(0.5)

    # Fallback seguro: copiar contenido a dst y vaciar src
    os.makedirs(dst_abs, exist_ok=True)
    for fname in os.listdir(src_abs):
        s_f = os.path.join(src_abs, fname)
        d_f = os.path.join(dst_abs, fname)
        shutil.copy2(s_f, d_f)
        try:
            os.remove(s_f)
        except PermissionError:
            pass
    try:
        os.rmdir(src_abs)
        return "copied_and_removed"
    except PermissionError:
        locked_empty.append(src_abs)
        return "copied_locked_empty"


def main():
    dry_run = "--execute" not in sys.argv
    print("=" * 72, flush=True)
    print(f"REORGANIZACIÓN DE CARPETAS POR AÑO + ORDEN CORRELATIVO ({'DRY-RUN' if dry_run else 'EJECUCIÓN REAL'})", flush=True)
    print("=" * 72, flush=True)

    with open(SRC_DEV_INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    h26, _, _ = extract_json_array(html, "historias_2026")
    h27, _, _ = extract_json_array(html, "historias_2027")
    print(f"Historias cargadas -> 2026: {len(h26)} | 2027: {len(h27)} | Total: {len(h26) + len(h27)}", flush=True)

    plan = []
    seen_dests = set()

    for edition, arr in [("2026", h26), ("2027", h27)]:
        for h in arr:
            fp = h.get("fechaPublicacion", "")
            assert re.match(rf"^{edition}-\d{{2}}-\d{{2}}$", fp), f"fechaPublicacion inválida en {h['id']}: {fp}"
            mm_dd = fp[5:10]

            old_rel = h["carpetaAssets"]
            assert old_rel.startswith("assets/efemerides/"), f"Ruta inesperada en {h['id']}: {old_rel}"
            sub = old_rel[len("assets/efemerides/"):].strip("/")

            if sub.startswith(f"{edition}/"):
                base_name = sub.split("/", 1)[1]
            else:
                base_name = sub
            if re.match(r"^\d{2}-\d{2}_", base_name):
                slug = base_name[6:]
            else:
                slug = base_name

            src_abs = os.path.normpath(os.path.join(ASSETS_DIR, sub))
            new_folder_name = f"{mm_dd}_{slug}"
            new_rel = f"assets/efemerides/{edition}/{new_folder_name}/"
            dst_abs = os.path.normpath(os.path.join(ASSETS_DIR, edition, new_folder_name))

            assert os.path.isdir(src_abs) or os.path.isdir(dst_abs), f"No existe ni origen ni destino para {h['id']}: {src_abs}"
            assert dst_abs not in seen_dests, f"Carpeta destino duplicada: {dst_abs}"
            seen_dests.add(dst_abs)

            plan.append((edition, h, src_abs, dst_abs, old_rel, new_rel))

    if dry_run:
        print(f"✓ DRY-RUN EXITOSO: {len(plan)} carpetas listas.", flush=True)
        return

    os.makedirs(os.path.join(ASSETS_DIR, "2026"), exist_ok=True)
    os.makedirs(os.path.join(ASSETS_DIR, "2027"), exist_ok=True)

    stats = {}
    locked_empty = []
    for edition, h, src_abs, dst_abs, old_rel, new_rel in plan:
        status = safe_move_dir(src_abs, dst_abs, locked_empty)
        stats[status] = stats.get(status, 0) + 1
        h["carpetaAssets"] = new_rel

    print(f"✓ Resultado de movimientos: {stats}", flush=True)
    if locked_empty:
        print(f"⚠ Carpetas vacías temporalmente bloqueadas por Windows ({len(locked_empty)}):", flush=True)
        for le in locked_empty:
            print(f"   - {le}", flush=True)

    # Actualizar historias_2026 y historias_2027 en src_dev/index.html
    _, s26, e26 = extract_json_array(html, "historias_2026")
    _, s27, e27 = extract_json_array(html, "historias_2027")
    replacements = sorted(
        [(s26, e26, json.dumps(h26, indent=2, ensure_ascii=False)),
         (s27, e27, json.dumps(h27, indent=2, ensure_ascii=False))],
        key=lambda x: x[0],
        reverse=True
    )
    new_html = html
    for s_pos, e_pos, blob in replacements:
        new_html = new_html[:s_pos] + blob + new_html[e_pos:]

    with open(SRC_DEV_INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)
    print("✓ src_dev/index.html actualizado con todas las nuevas rutas carpetaAssets.", flush=True)

    # Verificación post-migración exhaustiva
    missing_post = []
    for edition, h, _, dst_abs, _, new_rel in plan:
        if not os.path.isdir(dst_abs):
            missing_post.append((h["id"], dst_abs, "CARPETA"))
        elif not os.path.isfile(os.path.join(dst_abs, "historia.m4a")):
            missing_post.append((h["id"], dst_abs, "AUDIO"))

    remaining_root = sorted(
        d for d in os.listdir(ASSETS_DIR)
        if os.path.isdir(os.path.join(ASSETS_DIR, d))
    )
    c26 = len(os.listdir(os.path.join(ASSETS_DIR, "2026")))
    c27 = len(os.listdir(os.path.join(ASSETS_DIR, "2027")))

    print(f"✓ Verificación post-migración: raíz={remaining_root} | 2026={c26} | 2027={c27} | faltantes={len(missing_post)}", flush=True)
    if missing_post or c26 != 189 or c27 != 365:
        print("✗ ERROR POST-MIGRACIÓN:", missing_post[:10], flush=True)
        sys.exit(1)

    print("\n✓ MIGRACIÓN COMPLETADA.", flush=True)


if __name__ == "__main__":
    main()
