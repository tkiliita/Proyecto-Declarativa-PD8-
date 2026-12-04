"""Reproduce las cifras publicadas a partir de los hechos archivados, sin llamar a una IA."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import csv
import math
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def ejecutar(root, script, *args):
    print(f"\n> {script} {' '.join(map(str,args))}", flush=True)
    subprocess.run([sys.executable, str(root / script), *map(str,args)], cwd=root, check=True)

def corrida(root, script, ultima, patron):
    carpeta = root / "resultados"
    antes = set(carpeta.glob(patron))
    ejecutar(root, script, "--ultima-ronda", ultima)
    nuevas = set(carpeta.glob(patron)) - antes
    if len(nuevas) != 1:
        raise RuntimeError(f"Se esperaba una sola carpeta nueva de experimento; se encontraron {len(nuevas)}.")
    return nuevas.pop()

def cotejar(generado, referencia):
    with generado.open(encoding="utf-8-sig", newline="") as f:
        obtenidas = list(csv.DictReader(f))
    with referencia.open(encoding="utf-8-sig", newline="") as f:
        esperadas = list(csv.DictReader(f))
    if len(obtenidas) != len(esperadas):
        raise RuntimeError(f"Número incorrecto de filas: {generado}")
    for obtenido, esperado in zip(obtenidas, esperadas):
        for clave, valor in esperado.items():
            real = obtenido.get(clave)
            if clave in ("precision", "exhaustividad", "f1"):
                coincide = real is not None and math.isclose(float(real), float(valor), abs_tol=1e-10)
            else:
                coincide = real == valor
            if not coincide:
                raise RuntimeError(f"Resultado distinto de la referencia: {clave}: {real!r} frente a {valor!r}.")
    print(f"Métricas reproducidas coinciden con {referencia.name}.", flush=True)

def comprobar_pruebas(path, total):
    with path.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    if len(filas) != total or any(f["ok"] != "SI" for f in filas):
        raise RuntimeError(f"No coinciden los {total} casos aprobados esperados: {path}")
    print(f"Pruebas verificadas: {total}/{total}.", flush=True)

def v1():
    # Se recuperan los archivos cambiados de la versión anterior, sin editar V2.
    with tempfile.TemporaryDirectory(prefix="pd8_v1_") as directorio:
        tmp = Path(directorio)
        for carpeta in ("prolog", "pruebas", "demo", "ia"):
            shutil.copytree(ROOT / carpeta, tmp / carpeta, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy2(ROOT / "app.py", tmp / "app.py")
        for archivo in (ROOT / "versiones/v1").rglob("*"):
            if archivo.is_file():
                rel = archivo.relative_to(ROOT / "versiones/v1")
                shutil.copy2(archivo, tmp / rel)
        (tmp / "prolog/dependencias_refutadas.pl").unlink(missing_ok=True)
        (tmp / "conocimiento").mkdir()
        (tmp / "resultados").mkdir()
        (tmp / "articulo/figuras").mkdir(parents=True)
        ejecutar(tmp, "pruebas/generar_casos_prueba.py")
        comprobar_pruebas(tmp / "resultados/casos_prueba.csv", 22)
        run = corrida(tmp, "pruebas/ejecutar_experimento.py", 0, "experimento_*")
        ejecutar(tmp, "pruebas/evaluar_experimento.py", "--experimento", run)
        cotejar(run / "metricas_por_ronda.csv", ROOT / "resultados/metricas_por_ronda_v1_comunicadas.csv")
        fecha = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        destino = ROOT / "resultados" / f"reproduccion_v1_{fecha}"
        shutil.copytree(run, destino)
        shutil.copy2(tmp / "resultados/casos_prueba.csv", destino / "casos_prueba.csv")
        print(f"Resultados V1: {destino}")

def v2():
    ejecutar(ROOT, "pruebas/generar_casos_prueba.py")
    comprobar_pruebas(ROOT / "resultados/casos_prueba_v2.csv", 24)
    run = corrida(ROOT, "pruebas/ejecutar_experimento.py", 1, "experimento_v2_*")
    ejecutar(ROOT, "pruebas/evaluar_experimento.py", "--experimento", run)
    cotejar(run / "metricas_por_ronda_v2.csv", ROOT / "resultados/metricas_por_ronda_v2_comunicadas.csv")
    print(f"Resultados V2: {run}")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", choices=["ambas", "v1", "v2"], default="ambas")
    a = p.parse_args()
    from app import localizar_swipl
    swipl = localizar_swipl()
    subprocess.run([swipl, "--version"], check=True)
    for script in ("datos/preparar_dataset.py", "datos/verificar_jerarquia.py", "datos/preparar_linea_base.py", "datos/preparar_dependencias_refutadas.py"):
        ejecutar(ROOT, script)
    if a.version in ("ambas", "v1"):
        v1()
    if a.version in ("ambas", "v2"):
        v2()
    print("\nReproducción finalizada y métricas cotejadas con los resultados comunicados.")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as e:
        print(f"Reproducción detenida: {e}", file=sys.stderr)
        sys.exit(1)
