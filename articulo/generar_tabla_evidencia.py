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
guion="demo/GUION_FINAL.md"
rows=[
 ("Recursividad","explicar_todas/2",ref(r,"explicar_todas([],","explicar_todas(Cs, Ts)."),"Explica cada alerta de la lista.","1:46","2:07"),
 ("Aprendizaje persistente","historial/4",ref(a_pl,":- persistent","db_attach(Archivo, []).")+r"\newline "+ref(a_pl,"aplicar_correccion(D, Ronda, Retirar, Agregar) :-","assert_historial(D, Ronda, agregado, H) ))."),"Registra cambios y los recupera al reiniciar.","2:26","3:11"),
 ("Recursividad","ruta/5",ref(r,"ruta(D, A, Meta, _,","ruta(D, B, Meta, [B|Vis], R)."),"Recorre la jerarquía geográfica.","3:12","3:23"),
 ("Negación por fallo",r"\+",ref(r,r"\+ memberchk(B, Vis)"),"Evita volver a un nodo ya visitado.","3:23","3:31"),
 ("Backtracking","desc/2",ref(guion,"desc(dataset_ec,rol(C,dimension))."),"Enumera las siete dimensiones.","3:31","3:45"),
 ("Unificación","desc/2",ref(guion,"desc(dataset_ec,rol(area_ha,R))."),"Obtiene el rol de area_ha.","3:47","3:55"),
 ("Consultas multidireccionales","desc/2",ref(guion,"desc(dataset_ec,rol(area_ha,R)).","desc(dataset_ec,rol(C,medida))."),"Busca la columna por su rol.","3:55","4:01"),
 ("Segundo orden","findall/3",ref(r,"contradicciones(D, Lista) :-","sort(L0, Lista)."),"Reúne las alertas de la ronda 0.","4:03","4:11")
]
lines=[r"\begin{tabular}{@{}p{3.2cm}p{3.3cm}p{3.27cm}p{1.74cm}@{}}",r"\hline",r"Característica & Archivo y líneas & Uso en PD8 & Tiempo \\",r"\hline"]
for feature,pred,location,use,start,end in rows:
    m,s=map(int,start.split(":"))
    link=r"\href{https://youtu.be/VrP56GQXrfM?t="+str(60*m+s)+"}{"+start+"--"+end+"}"
    label=r"$\backslash$+" if pred==r"\+" else tex(pred)
    cells=[tex(feature)+r"\newline\texttt{"+label+"}",location,tex(use)]
    lines.append(" & ".join([r"\raggedright "+cell for cell in cells]+[link])+r" \\[2pt]")
lines += [r"\hline",r"\end{tabular}"]
a.salida.write_text("\n".join(lines)+"\n",encoding="utf-8")
print(a.salida)
