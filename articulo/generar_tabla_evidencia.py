"""Calcula referencias de líneas del código fuente local, no números predefinidos."""
from pathlib import Path
import argparse

p = argparse.ArgumentParser()
p.add_argument("--proyecto", type=Path, default=Path(__file__).resolve().parent.parent)
p.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent / "tabla_evidencia.tex")
a = p.parse_args()
def loc(file, start, end=None):
    lines = (a.proyecto / file).read_text(encoding="utf-8-sig").splitlines()
    matches = [i for i,x in enumerate(lines,1) if x.strip().startswith(start)]
    if len(matches) != 1:
        raise ValueError(f"{file}: se esperaba una coincidencia para {start!r}, {matches}")
    lo = matches[0]
    hi = lo
    if end:
        hi = next(i for i in range(lo,len(lines)+1) if lines[i-1].strip().startswith(end))
    return file, f"{lo}--{hi}" if lo != hi else str(lo)
def tex(s):
    return s.replace("_",r"\_").replace("&",r"\&")
def ref(file, start, end=None):
    file, span = loc(file, start, end)
    file = file.split("/")[-1]
    return r"\texttt{" + tex(file).replace("/",r"/\allowbreak ") + "}" + r":\allowbreak " + span
r="prolog/reglas.pl"
a_pl="prolog/aprendizaje.pl"
rows=[
 ("Recursividad", "ruta/5; explicar_todas/2", ref(r,"ruta(D, A, Meta, _,","ruta(D, B, Meta, [B|Vis], R).")+r"; "+ref(r,"explicar_todas([],","explicar_todas(Cs, Ts)."),"Recorre aristas y transforma listas."),
 ("Aprendizaje", "desc/2; historial/4; reemplazar/3", ref(a_pl,":- persistent","db_attach(Archivo, []).")+r";\newline "+ref(a_pl,"aplicar_correccion(D, Ronda, Retirar, Agregar) :-","assert_historial(D, Ronda, agregado, H) )).")+r";\newline "+ref(a_pl,"reemplazar(D, Ronda, Archivo) :-","aplicar_correccion(D, Ronda, Retirar, Agregar)."),"Actualiza y conserva los hechos y el historial."),
 ("Unificación", "contradiccion/2", ref(r,"contradiccion(D, jerarquia_no_funcional","dependencia_refutada(D, H, P)."),"Enlaza la arista y la DF refutada."),
 ("Backtracking", "ruta/5", ref(r,"ruta(D, A, Meta, _,","ruta(D, B, Meta, [B|Vis], R)."),"Explora aristas alternativas."),
 ("Negación por fallo", "ruta/5; contradiccion/2", ref(r,r"\+ memberchk(B, Vis)")+r";\newline "+ref(r,r"\+ columna_dataset(D, C)."),"Evita nodos repetidos y detecta columnas ausentes."),
 ("Segundo orden", "contradicciones/2", ref(r,"contradicciones(D, Lista) :-","sort(L0, Lista)."),"Reúne y depura soluciones."),
 ("Consultas multidireccionales", "desc/2", ref("demo/consultas_video.pl","% ?- desc(dataset_ec_practica,rol(area_ha,Rol)).","% ?- desc(dataset_ec_practica,rol(Columna,medida))."),"Consulta por columna o rol.")
]
lines=[r"\begin{tabular}{@{}p{3.03cm}p{3.34cm}p{3.05cm}p{2.13cm}@{}}",r"\hline",r"Característica y predicado & Archivo:línea & Uso en PD8 & Minuto en el video \\",r"\hline"]
for feature,pred,location,use in rows:
    lines.append(tex(feature)+r"\newline\texttt{"+tex(pred).replace("; ",r";\allowbreak ")+"} & "+location+" & "+tex(use)+r" & {\scriptsize [COMPLETAR]} \\")
lines += [r"\hline",r"\end{tabular}"]
a.salida.write_text("\n".join(lines)+"\n",encoding="utf-8")
print(a.salida)
