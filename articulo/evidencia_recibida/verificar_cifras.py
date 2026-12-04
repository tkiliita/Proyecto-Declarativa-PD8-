from pathlib import Path
import csv
import math

root = Path(__file__).parent
for f in sorted(root.glob("metricas*_transcripcion.csv")):
    rows = list(csv.DictReader(f.open(encoding="utf-8", newline="")))
    for row in rows:
        tp, fp, fn = (int(row[k]) for k in ("tp", "fp", "fn"))
        assert tp + fp == int(row["hechos"])
        assert tp + fn == int(row["oro"])
        p, r = tp/(tp+fp), tp/(tp+fn)
        f1 = 2*p*r/(p+r)
        for k, value in (("precision",p),("exhaustividad",r),("f1",f1)):
            assert math.isclose(value, float(row[k]), abs_tol=1e-12), (f,k,row)
        keys=("ciclo","doble_rol","padre_multiple","medida_en_jerarquia","columna_desconocida","jerarquia_no_funcional")
        assert sum(int(row.get(k,0)) for k in keys) == int(row["contradicciones"])
    print(f"{f.name}: {len(rows)} condiciones verificadas")
    if "v2" in f.name:
        d0, d1 = rows[1:]
        for name in ("precision","exhaustividad","f1"):
            print(f"Cambio {name}: {100*(float(d1[name])-float(d0[name])):.2f} puntos porcentuales")
        assert math.isclose(float(d1["f1"]),float(rows[0]["f1"]))
