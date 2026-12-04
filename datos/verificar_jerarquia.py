"""Audita dependencias funcionales y prefijos del dataset original sin alterar el Excel."""
from collections import defaultdict
from datetime import date
from pathlib import Path
import csv
import json
from openpyxl import load_workbook

BASE = Path(__file__).resolve().parents[1]
ARCHIVO = BASE / "datos" / "originales" / "dataset.xlsx"
SALIDA = BASE / "resultados" / "jerarquia_verificada.csv"

# Una DF X -> Y se satisface si todas las filas completas con igual X tienen igual Y.
DEPENDENCIAS = [
    (("DPA_PARROQ",), ("DPA_CANTON",)),
    (("DPA_CANTON",), ("DPA_PROVIN",)),
    (("DPA_PARROQ",), ("DPA_PROVIN",)),
    (("DPA_PROVIN",), ("DPA_DESPRO",)),
    (("DPA_CANTON",), ("DPA_DESCAN",)),
    (("DPA_PARROQ",), ("DPA_DESPAR",)),
    (("DPA_PARROQ",), ("DESCRIP_1",)),
    (("DPA_DESPRO",), ("DPA_PROVIN",)),
    (("DPA_DESCAN",), ("DPA_CANTON",)),
    (("DPA_DESPAR",), ("DPA_PARROQ",)),
    (("DIA",), ("MES",)),
    (("MES",), ("ANIO",)),
    (("ANIO", "MES", "DIA"), ("ANIO", "MES")),
    (("ANIO", "MES"), ("ANIO",)),
    (("ANIO",), ("ANIO_REPORT",)),
]
CAMPOS = ["tipo", "comprobacion", "filas_evaluadas", "filas_omitidas",
          "claves_distintas", "claves_o_filas_conflictivas", "filas_en_conflicto",
          "cumple", "ejemplos"]

def es_vacio(v):
    return v is None or (isinstance(v, str) and not v.strip())

def codigo(v):
    # El Excel conserva los códigos como texto; no quitar ceros iniciales.
    return str(v).strip()

def ejecutar():
    libro = load_workbook(ARCHIVO, read_only=True, data_only=True)
    try:
        hoja = libro["Hoja1"]
        iterator = hoja.iter_rows(values_only=True)
        encabezados = next(iterator)
        idx = {nombre: i for i, nombre in enumerate(encabezados)}
        relaciones = [{ "map": defaultdict(lambda: defaultdict(int)), "n": 0, "omitidas": 0}
                      for _ in DEPENDENCIAS]
        checks = {"prefijo_canton_provincia": [0,0,0,[]],
                  "prefijo_parroquia_canton": [0,0,0,[]],
                  "longitud_formato_codigo": [0,0,0,[]],
                  "fecha_valida": [0,0,0,[]]}
        n_registros = 0
        def check(nombre, valores, condicion):
            a = checks[nombre]
            if any(es_vacio(x) for x in valores):
                a[1] += 1
                return
            a[0] += 1
            if not condicion(*valores):
                a[2] += 1
                if len(a[3]) < 3:
                    a[3].append(valores)
        def fecha_valida(a,m,d):
            try:
                date(int(a), int(m), int(d))
                return all(float(v) == int(v) for v in (a,m,d))
            except (ValueError,TypeError,OverflowError):
                return False
        for fila in iterator:
            if not any(not es_vacio(x) for x in fila):
                continue
            n_registros += 1
            for ((xs, ys), acc) in zip(DEPENDENCIAS, relaciones):
                x = tuple(fila[idx[c]] for c in xs)
                y = tuple(fila[idx[c]] for c in ys)
                if any(es_vacio(v) for v in x+y):
                    acc["omitidas"] += 1
                    continue
                acc["n"] += 1
                acc["map"][x][y] += 1
            prov, canton, parr = (fila[idx[c]] for c in ("DPA_PROVIN","DPA_CANTON","DPA_PARROQ"))
            check("prefijo_canton_provincia",(canton,prov),lambda c,p: codigo(c)[:2]==codigo(p))
            check("prefijo_parroquia_canton",(parr,canton),lambda p,c: codigo(p)[:4]==codigo(c))
            check("longitud_formato_codigo",(prov,canton,parr),
                  lambda p,c,r: all(s.isascii() and s.isdigit() and len(s)==n
                                    for s,n in ((codigo(p),2),(codigo(c),4),(codigo(r),6))))
            check("fecha_valida",tuple(fila[idx[c]] for c in ("ANIO","MES","DIA")),fecha_valida)
    finally:
        libro.close()

    salida = []
    for (xs,ys), acc in zip(DEPENDENCIAS, relaciones):
        conflicto = {x:y for x,y in acc["map"].items() if len(y)>1}
        ejemplos = [{"clave": x, "valores_distintos": list(y)[:4]}
                    for x,y in list(conflicto.items())[:3]]
        salida.append(["dependencia_funcional", "+".join(xs)+" -> "+"+".join(ys),
                       acc["n"], acc["omitidas"], len(acc["map"]), len(conflicto),
                       sum(sum(v.values()) for v in conflicto.values()),
                       "SIN_DATOS" if not acc["n"] else ("SI" if not conflicto else "NO"),
                       json.dumps(ejemplos, ensure_ascii=False,default=str)])
    for nombre,(evaluadas,omitidas,malas,ejemplos) in checks.items():
        salida.append(["consistencia_filas", nombre,evaluadas,omitidas,"",malas,malas,
                       "SIN_DATOS" if not evaluadas else ("SI" if not malas else "NO"),
                       json.dumps(ejemplos,ensure_ascii=False,default=str)])
    SALIDA.parent.mkdir(exist_ok=True)
    with SALIDA.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(CAMPOS);w.writerows(salida)
    print(f"Registros no vacíos: {n_registros}")
    for r in salida:
        print(f"{r[1]:50s} {r[7]:8s} conflictos={r[5]} filas_conflicto={r[6]} omitidas={r[3]}")
    print(f"CSV: {SALIDA}")

if __name__=="__main__":
    ejecutar()
