"""Evalúa snapshots de una reproducción real, con referencia aprobada o borrador explícito."""
import argparse, csv, json, re, shutil, subprocess, sys, tempfile, hashlib
from pathlib import Path

RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ))
from app import localizar_swipl

CAMPOS=["condicion","ronda","referencia","version_reglas","precision","exhaustividad","f1","hechos","oro",
        "tp","fp","fn","contradicciones","ciclo","doble_rol","padre_multiple",
        "medida_en_jerarquia","columna_desconocida","jerarquia_no_funcional"]

def comprobar_experimento(run):
    if not run.is_dir(): raise RuntimeError(f"No existe la carpeta de reproducción: {run}")
    version=run/"version_experimento.json"
    if not version.is_file():
        raise RuntimeError("Esta reproducción es anterior a V2. Conserven sus resultados; creen una reproducción V2 aparte.")
    manifiesto=json.loads(version.read_text(encoding="utf-8"))
    if manifiesto.get("version_reglas")!="v2":
        raise RuntimeError("La reproducción no corresponde a V2.")
    for archivo,digest in manifiesto["hash_reglas"].items():
        if hashlib.sha256((RAIZ/archivo).read_bytes()).hexdigest()!=digest:
            raise RuntimeError(f"El código {archivo} cambió desde la reproducción. Repita el experimento V2.")
    for archivo,digest in manifiesto["hash_respuestas"].items():
        if not (RAIZ/archivo).is_file() or hashlib.sha256((RAIZ/archivo).read_bytes()).hexdigest()!=digest:
            raise RuntimeError(f"Respuesta modificada o faltante: {archivo}. Reproduzca las respuestas reales de nuevo.")
    rondas=sorted(int(m.group(1)) for p in run.glob("ronda*_hechos.pl")
                  if (m:=re.fullmatch(r"ronda([0-3])_hechos\.pl",p.name)))
    if not rondas or rondas!=list(range(rondas[-1]+1)):
        raise RuntimeError("No hay snapshots consecutivos desde ronda 0. Ejecute antes el experimento real.")
    if manifiesto["ultima_ronda"]!=rondas[-1]: raise RuntimeError("Las rondas no coinciden con el manifiesto V2.")
    for i in rondas:
        if not (run/f"ronda{i}.json").is_file():
            raise RuntimeError(f"Falta evidencia real de ronda {i} (.json).")
        if not (RAIZ/f"ia/respuestas/ronda{i}/dataset_ec.pl").is_file():
            raise RuntimeError(f"Falta la respuesta original en hechos de ronda {i}.")
    return rondas

def evaluar(run,borrador):
    rondas=comprobar_experimento(run)
    labels=RAIZ/"pruebas/etiquetas.pl"
    if not labels.exists(): raise RuntimeError("No existe pruebas/etiquetas.pl.")
    texto_etiquetas=labels.read_text(encoding="utf-8")
    if not borrador and not re.search(r"^referencia_aprobada\(dataset_ec,\s*si\)\.", texto_etiquetas,re.M):
        raise RuntimeError("Referencia no aprobada. Revisen las etiquetas y documenten su aprobación; --borrador es solo para práctica.")
    swipl=localizar_swipl()
    modo="borrador" if borrador else "aprobado"
    filas=[]
    with tempfile.TemporaryDirectory(prefix="pd8_eval_") as t:
        root=Path(t)
        def nueva_copia(nombre):
            tmp=root/nombre; tmp.mkdir()
            shutil.copytree(RAIZ/"prolog",tmp/"prolog")
            (tmp/"conocimiento").mkdir()
            (tmp/"pruebas").mkdir()
            shutil.copyfile(labels,tmp/"pruebas/etiquetas.pl")
            return tmp
        def medir(tmp,*args):
            p=subprocess.run([swipl,"-q","-s",str(tmp/"prolog/evaluacion_cli.pl"),"--",*map(str,args)],
                             cwd=tmp,capture_output=True,encoding="utf-8",timeout=60)
            if p.returncode: raise RuntimeError(p.stderr.strip() or p.stdout.strip())
            try: retorno=json.loads(p.stdout)
            except json.JSONDecodeError as e: raise RuntimeError(f"Prolog no devolvió métricas: {p.stderr}") from e
            return retorno
        base=nueva_copia("base")
        filas.append(dict(condicion="linea_base",ronda="",referencia=modo,version_reglas="v2",**medir(base,"base","dataset_ec",modo)))
        ia=nueva_copia("rondas")
        for i in rondas:
            snap=run/f"ronda{i}_hechos.pl"
            datos=medir(ia,"ronda","dataset_ec",modo,i,snap.resolve())
            previo=json.loads((run/f"ronda{i}.json").read_text(encoding="utf-8"))
            if datos["contradicciones"]!=len(previo["contradicciones"]):
                raise RuntimeError(f"Reglas cambiadas desde la reproducción de ronda {i}: repita el experimento.")
            filas.append(dict(condicion="ia",ronda=i,referencia=modo,version_reglas="v2",**datos))
    # No se escribe ninguna métrica ni figura hasta tener todas las evaluaciones.
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as e: raise RuntimeError("Instale matplotlib: python -m pip install matplotlib") from e
    sufijo="_v2_borrador" if borrador else "_v2"
    csv_path=run/f"metricas_por_ronda{sufijo}.csv"
    with csv_path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=CAMPOS)
        w.writeheader();w.writerows(filas)
    fig,ax=plt.subplots(figsize=(7.5,4.2))
    ax.plot(rondas,[x["f1"] for x in filas[1:]],marker="o",linewidth=2.2,color="#087e83",label="IA + reglas")
    ax.axhline(filas[0]["f1"],color="#596c7a",linestyle="--",label="Línea base sin IA")
    ax.set_ylim(0,1.05);ax.set_xticks(rondas);ax.set_xlabel("Ronda ejecutada");ax.set_ylabel("F1 (0–1)")
    ax.set_title("F1 por ronda frente a línea base — V2 exploratoria"+(" — BORRADOR" if borrador else ""))
    ax.grid(axis="y",alpha=.25);ax.legend(loc="best");fig.tight_layout()
    png=run/f"f1_por_ronda{sufijo}.png"
    fig.savefig(png,dpi=180,bbox_inches="tight");plt.close(fig)
    shutil.copyfile(csv_path,RAIZ/f"resultados/metricas_por_ronda{sufijo}.csv")
    fdir=RAIZ/"articulo/figuras";fdir.mkdir(exist_ok=True)
    shutil.copyfile(png,fdir/png.name)
    print(f"Métricas: {csv_path}\nFigura: {fdir/png.name}")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--experimento",required=True,type=Path,help="Carpeta resultados/experimento_...")
    p.add_argument("--borrador",action="store_true",help="Permite referencia NO aprobada; resultados marcados como borrador.")
    args=p.parse_args()
    try: evaluar(args.experimento.resolve(),args.borrador)
    except (OSError,RuntimeError,ValueError,KeyError,subprocess.SubprocessError) as e:
        print(f"Evaluación detenida: {e}",file=sys.stderr);raise SystemExit(1)
