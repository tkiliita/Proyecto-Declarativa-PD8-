"""Genera entrada de la IA y hechos de esquema a partir del Excel del grupo.
Requiere openpyxl solo para esta preparación (no para ejecutar la interfaz).
No infiere roles ni jerarquías: esas son propuestas de la IA que Prolog revisa.
"""
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import random
import unicodedata
from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[1]
ARCHIVO = RAIZ / "datos" / "originales" / "dataset.xlsx"
ID = "dataset_ec"

def normalizar(valor):
    nombre = unicodedata.normalize("NFKD", str(valor)).encode("ascii", "ignore").decode().lower()
    nombre = re.sub(r"[^a-z0-9]+", "_", nombre).strip("_")
    if not nombre or not nombre[0].isalpha():
        raise ValueError(f"Encabezado no convertible: {valor!r}")
    return nombre

def preparar():
    wb = load_workbook(ARCHIVO, read_only=True, data_only=True)
    try:
        hoja = wb["Hoja1"]
        filas = hoja.iter_rows(values_only=True)
        originales = list(next(filas))
        if any(x is None for x in originales):
            raise ValueError("El encabezado contiene columnas sin nombre.")
        columnas = [normalizar(x) for x in originales]
        if len(columnas) != len(set(columnas)):
            raise ValueError("Los identificadores normalizados deben ser únicos.")
        total = 0
        muestra = []
        rng = random.Random(2026)
        for fila in filas:
            if not any(v is not None for v in fila):
                continue
            total += 1
            if len(muestra) < 8:
                muestra.append(fila)
            else:
                indice = rng.randrange(total)
                if indice < 8:
                    muestra[indice] = fila
        titulo = hoja.title
    finally:
        wb.close()
    directorio = RAIZ / "datos" / "entradas"
    directorio.mkdir(parents=True, exist_ok=True)
    csv_mem = io.StringIO()
    writer = csv.writer(csv_mem, delimiter=";", lineterminator="\n")
    writer.writerow(columnas)
    writer.writerows(muestra)
    tabla = csv_mem.getvalue()
    (directorio / "muestra_dataset_ec.csv").write_text(tabla, encoding="utf-8")
    perfil = {
        "id": ID, "archivo": "datos/originales/dataset.xlsx", "hoja": titulo,
        "registros": total, "columnas": list(zip(originales, columnas)),
        "muestra_csv": tabla,
        "sha256_archivo": hashlib.sha256(ARCHIVO.read_bytes()).hexdigest()
    }
    (directorio / "perfil_dataset_ec.json").write_text(json.dumps(perfil, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    plantilla = (RAIZ / "ia" / "prompts" / "prompt_ronda0.txt").read_text(encoding="utf-8")
    datos = (f"Archivo: dataset.xlsx | Hoja: {titulo} | Registros no vacíos: {total} | Columnas: {len(columnas)}.\n"
             "Los datos incluyen fecha, divisiones territoriales y un campo de área en hectáreas. "
             "No se dispone de diccionario oficial; no inventes significados si son ambiguos.\n"
             "Correspondencia de nombres originales e identificadores Prolog:\n"
             + "\n".join(f"{a} = {b}" for a,b in zip(originales, columnas))
             + "\n\nMuestra de 8 filas reales (muestreo reproducible, semilla 2026; CSV separado por punto y coma):\n" + tabla)
    prompt = plantilla.replace("[escribir aquí]", ID).replace("[pegar aquí]", datos)
    prompt += ("\nUsa únicamente los identificadores de columna mostrados arriba. "
               "Asigna exactamente un rol a cada columna y propone solo jerarquías que tengan sentido. "
               "Si no estás seguro de una relación, omítela. Devuelve todos los hechos, sin explicaciones fuera de los hechos.\n")
    (directorio / "prompt_dataset_ec.txt").write_text(prompt, encoding="utf-8")
    # Estos hechos describen el esquema observado, no las conclusiones semánticas.
    hechos = ["% Generado desde dataset.xlsx por datos/preparar_dataset.py.",
              "% Cada hecho refleja un encabezado observado en el archivo original."]
    hechos += [f"columna_dataset({ID}, {c})." for c in columnas]
    hechos += ["", "% La práctica utiliza el mismo esquema, con un ID separado.",
               f"columna_dataset(dataset_ec_practica, C) :- columna_dataset({ID}, C)."]
    (RAIZ / "prolog" / "datos_dataset.pl").write_text("\n".join(hechos)+"\n", encoding="utf-8")
    print(f"Dataset: {total} registros no vacíos; {len(columnas)} columnas; {len(muestra)} filas de muestra.")

if __name__ == "__main__":
    preparar()
