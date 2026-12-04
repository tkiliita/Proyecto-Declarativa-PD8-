"""Reproduce únicamente rondas reales ya archivadas. No genera respuestas IA."""
import argparse
from datetime import datetime, timezone
import json
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from app import localizar_swipl

def ejecutar(ultima):
    rondas = [RAIZ / "ia" / "respuestas" / f"ronda{r}" / "dataset_ec.pl" for r in range(ultima + 1)]
    faltan = [str(f.relative_to(RAIZ)) for f in rondas if not f.is_file()]
    if faltan:
        raise RuntimeError("Faltan respuestas reales obligatorias; no se simulará nada:\n" + "\n".join(faltan))
    swipl = localizar_swipl()
    archivos_reglas = ["prolog/reglas.pl", "prolog/cargar.pl", "prolog/dependencias_refutadas.pl"]
    manifiesto = {"version_reglas": "v2",
        "ultima_ronda": ultima,
        "hash_reglas": {a: hashlib.sha256((RAIZ/a).read_bytes()).hexdigest() for a in archivos_reglas},
        "hash_respuestas": {str(f.relative_to(RAIZ)).replace(chr(92),"/"):hashlib.sha256(f.read_bytes()).hexdigest() for f in rondas}}
    with tempfile.TemporaryDirectory(prefix="pd8_experimento_") as t:
        tmp = Path(t)
        shutil.copytree(RAIZ / "prolog", tmp / "prolog")
        # No reutiliza la base de práctica: cada réplica comienza vacía.
        (tmp/"conocimiento").mkdir()
        salida = tmp / "salida"
        salida.mkdir()
        for i, archivo in enumerate(rondas):
            copia = tmp / f"ronda{i}.pl"
            shutil.copyfile(archivo, copia)
            proceso = subprocess.run(
                [swipl, "-q", "-s", str(tmp/"prolog"/"experimento_cli.pl"),
                 "--", "dataset_ec", str(i), str(copia)],
                cwd=tmp, capture_output=True, encoding="utf-8", timeout=60
            )
            if proceso.returncode != 0:
                raise RuntimeError(f"Error en ronda {i}: {proceso.stderr.strip() or proceso.stdout.strip()}")
            try:
                datos = json.loads(proceso.stdout)
            except json.JSONDecodeError as error:
                raise RuntimeError(f"Salida de Prolog inválida en ronda {i}: {proceso.stderr}\n{proceso.stdout}") from error
            (salida/f"ronda{i}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
            (salida/f"ronda{i}_hechos.pl").write_text("\n".join(datos["hechos"])+"\n", encoding="utf-8")
            print(f"Ronda {i}: {len(datos['hechos'])} hechos, {len(datos['contradicciones'])} contradicciones")
        # Publica solamente una reproducción completa de las rondas solicitadas.
        db = tmp/"conocimiento"/"aprendido.db"
        if db.exists():
            shutil.copyfile(db, salida/"aprendido.db")
        (salida/"version_experimento.json").write_text(json.dumps(manifiesto,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        sello = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        destino = RAIZ/"resultados"/f"experimento_v2_{sello}"
        destino.parent.mkdir(exist_ok=True)
        shutil.copytree(salida, destino)
        print(f"Resultados de reproducción: {destino}")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ultima-ronda", type=int, choices=range(4), default=3,
                   help="Última ronda realmente ejecutada (default: 3).")
    args = p.parse_args()
    try:
        ejecutar(args.ultima_ronda)
    except (RuntimeError, OSError, subprocess.TimeoutExpired) as e:
        print(f"Experimento detenido: {e}",file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
