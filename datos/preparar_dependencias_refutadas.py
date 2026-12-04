"""Genera dependencias simples REFUTADAS exclusivamente desde la auditoría del Excel."""
import csv
import re
from pathlib import Path
RAIZ=Path(__file__).resolve().parents[1]
FUENTE=RAIZ/"resultados/jerarquia_verificada.csv"
SALIDA=RAIZ/"prolog/dependencias_refutadas.pl"

def generar():
    pares=set()
    with FUENTE.open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            if (r["tipo"]!="dependencia_funcional" or r["cumple"]!="NO" or
                    int(r["filas_evaluadas"])<=0 or int(r["filas_omitidas"])!=0 or
                    int(r["claves_o_filas_conflictivas"])<=0):
                continue
            partes=r["comprobacion"].lower().split(" -> ")
            if len(partes)!=2 or any(not re.fullmatch(r"[a-z][a-z0-9_]*",p) for p in partes):
                continue  # Solo dependencias entre dos columnas simples.
            pares.add(tuple(partes))
    if not pares:
        raise RuntimeError("La auditoría no contiene dependencias simples refutadas y completas.")
    hechos=["% Generado desde resultados/jerarquia_verificada.csv; no usa etiquetas oro ni IA.",
            "% Evidencia empírica: la columna hija no determina un único valor de la columna padre."]
    hechos.extend(f"dependencia_refutada(dataset_ec, {h}, {p})." for h,p in sorted(pares))
    hechos.extend(["", "% Las pruebas de práctica usan el mismo esquema.",
                   "dependencia_refutada(dataset_ec_practica, H, P) :- dependencia_refutada(dataset_ec, H, P)."])
    SALIDA.write_text("\n".join(hechos)+"\n",encoding="utf-8")
    print(f"Dependencias refutadas: {len(pares)} | {SALIDA}")
if __name__=="__main__": generar()
