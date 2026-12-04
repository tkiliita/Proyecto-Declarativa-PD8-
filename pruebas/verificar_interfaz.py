"""Prueba opcional de integración: requiere SWI-Prolog. Usa una copia temporal."""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import sys

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from app import localizar_swipl

def main():
    swipl = localizar_swipl()
    with tempfile.TemporaryDirectory(prefix="pd8_prueba_") as temporal:
        copia = Path(temporal) / "proyecto"
        shutil.copytree(RAIZ, copia, ignore=shutil.ignore_patterns("aprendido.db", "__pycache__"))
        puente = copia / "prolog" / "puente.pl"
        def invocar(*args):
            r = subprocess.run([swipl, "-q", "-s", str(puente), "--", *map(str, args)],
                               cwd=copia, capture_output=True, encoding="utf-8",
                               timeout=25, check=True)
            if r.stderr.strip():
                print(r.stderr.strip())
            return json.loads(r.stdout)
        inicial = invocar("analizar", "ventas_demo", 0, copia / "demo" / "incorrecto.pl")
        assert inicial["ok"] and inicial["contradicciones"] == 2, inicial
        assert inicial["prompt"], inicial
        corregida = invocar("analizar", "ventas_demo", 1, copia / "demo" / "corregido.pl")
        assert corregida["ok"] and corregida["contradicciones"] == 0, corregida
        assert len(corregida["hechos"]) == 2, corregida
        nuevo_proceso = invocar("estado", "ventas_demo")
        assert nuevo_proceso["hechos"] == corregida["hechos"], nuevo_proceso
        assert nuevo_proceso["historial"] == corregida["historial"], nuevo_proceso
        mala = copia / "demo" / "invalida.pl"
        mala.write_text("hecho(ventas_demo, rol(X, medida)).\n", encoding="utf-8")
        assert not invocar("analizar", "ventas_demo", 2, mala)["ok"]
        assert invocar("estado", "ventas_demo")["hechos"] == corregida["hechos"]
        schema = invocar("analizar", "dataset_ec_practica", 0, copia / "demo" / "dataset_ec_incorrecto.pl")
        assert schema["ok"] and schema["contradicciones"] == 3, schema
        assert any("columna_inventada" in x for x in schema["explicaciones"]), schema
        reparada = invocar("analizar", "dataset_ec_practica", 1, copia / "demo" / "dataset_ec_corregido.pl")
        assert reparada["ok"] and reparada["contradicciones"] == 0, reparada
        assert invocar("estado", "dataset_ec_practica")["hechos"] == reparada["hechos"]
    print("OK: detección, corrección, persistencia y rechazo de entrada inválida.")

if __name__ == "__main__":
    main()
