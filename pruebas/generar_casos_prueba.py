"""Ejecuta casos Prolog y reinicio real en un directorio temporal. Escribe CSV solo tras ejecutar."""
import csv, json, shutil, subprocess, sys, tempfile
from pathlib import Path
RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ))
from app import localizar_swipl

def ejecutar():
    swipl=localizar_swipl()
    with tempfile.TemporaryDirectory(prefix="pd8_casos_") as t:
        copia=Path(t)
        for d in ("prolog","pruebas","demo"):
            shutil.copytree(RAIZ/d,copia/d,ignore=shutil.ignore_patterns("__pycache__"))
        (copia/"conocimiento").mkdir()
        def invocar(archivo,*args):
            p=subprocess.run([swipl,"-q","-s",str(copia/archivo),"--",*map(str,args)],
                             cwd=copia,capture_output=True,encoding="utf-8",timeout=45,check=True)
            if p.stderr.strip(): print(p.stderr.strip(),file=sys.stderr)
            return json.loads(p.stdout)
        filas=invocar("pruebas/casos_cli.pl")["casos"]
        # Ejecutar procesos separados, cerrar uno antes de iniciar el siguiente.
        a=invocar("prolog/puente.pl","analizar","dataset_ec_practica",0,copia/"demo/dataset_ec_incorrecto.pl")
        b=invocar("prolog/puente.pl","analizar","dataset_ec_practica",1,copia/"demo/dataset_ec_corregido.pl")
        c=invocar("prolog/puente.pl","estado","dataset_ec_practica")
        esperados={"alertas_antes":3,"alertas_despues":0,"hechos_persisten":True,"historial_persiste":True}
        obtenidos={"alertas_antes":a.get("contradicciones"),"alertas_despues":b.get("contradicciones"),
                   "hechos_persisten":bool(b.get("hechos")) and b.get("hechos")==c.get("hechos"),
                   "historial_persiste":bool(b.get("historial")) and b.get("historial")==c.get("historial")}
        filas.append({"caso":"persistencia_tras_reinicio","esperado":json.dumps(esperados),
                      "obtenido":json.dumps(obtenidos),"ok":esperados==obtenidos})
        # Una entrada con un hecho válido seguido por otro inválido no cambia nada.
        mala=copia/"entrada_invalida.pl"
        mala.write_text("hecho(dataset_ec_practica,rol(anio,dimension)).\nhecho(dataset_ec_practica,rol(X,medida)).\n",encoding="utf-8")
        d=invocar("prolog/puente.pl","analizar","dataset_ec_practica",2,mala)
        e=invocar("prolog/puente.pl","estado","dataset_ec_practica")
        obt=not d.get("ok",True) and e.get("hechos")==c.get("hechos") and e.get("historial")==c.get("historial")
        filas.append({"caso":"rechazo_atomico_entrada","esperado":"true","obtenido":str(obt).lower(),"ok":obt})
    salida=RAIZ/"resultados/casos_prueba_v2.csv"
    salida.parent.mkdir(exist_ok=True)
    with salida.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["caso","esperado","obtenido","ok"])
        w.writeheader()
        for fila in filas: w.writerow({**fila,"ok":"SI" if fila["ok"] in (True,"true") else "NO"})
    exitos=sum(fila["ok"] in (True,"true") for fila in filas)
    print(f"Casos ejecutados: {len(filas)} | aprobados: {exitos} | CSV: {salida}")
    return 0 if exitos==len(filas) and filas else 1

if __name__=="__main__":
    try: raise SystemExit(ejecutar())
    except (OSError,RuntimeError,subprocess.SubprocessError,ValueError,KeyError) as e:
        print(f"Pruebas detenidas (no se generó un CSV nuevo): {e}",file=sys.stderr)
        raise SystemExit(1)
