"""Extrae tipos observados y dependencias funcionales verificadas para una base sin IA.
No carga etiquetas ni respuestas de IA: usa solamente el Excel y su auditoría.
"""
import csv
from pathlib import Path
from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[1]
from collections import defaultdict
from datetime import date,datetime

def tipo(v):
    if isinstance(v,bool): return "booleano"
    if isinstance(v,(int,float)): return "numerica"
    if isinstance(v,(date,datetime)): return "fecha"
    return "texto"

def ejecutar():
    wb=load_workbook(RAIZ/"datos/originales/dataset.xlsx",read_only=True,data_only=True)
    try:
        it=wb["Hoja1"].iter_rows(values_only=True)
        columnas=[str(x).lower() for x in next(it)]
        tipos=defaultdict(set)
        for fila in it:
            for c,v in zip(columnas,fila):
                if v is not None and v!="": tipos[c].add(tipo(v))
    finally: wb.close()
    pl=["% Generado por datos/preparar_linea_base.py sin consultar etiquetas ni IA."]
    for c in columnas:
        ts=tipos[c]
        t=next(iter(ts)) if len(ts)==1 else ("mixta" if ts else "sin_datos")
        pl.append(f"tipo_columna(dataset_ec, {c}, {t}).")
    with (RAIZ/"resultados/jerarquia_verificada.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if (r["tipo"]=="dependencia_funcional" and r["cumple"]=="SI" and
                    int(r["filas_evaluadas"])>0 and int(r["filas_omitidas"])==0):
                a,b=r["comprobacion"].lower().split(" -> ")
                if a in columnas and b in columnas:
                    pl.append(f"dependencia_verificada(dataset_ec, {a}, {b}).")
    (RAIZ/"prolog/perfil_base.pl").write_text("\n".join(pl)+"\n",encoding="utf-8")
    print(f"Perfil de línea base: {len(columnas)} columnas")
if __name__=="__main__": ejecutar()
