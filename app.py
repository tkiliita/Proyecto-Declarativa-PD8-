"""Interfaz de practica PD8: la logica de analisis y aprendizaje vive en Prolog."""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

RAIZ = Path(__file__).resolve().parent
PUENTE = RAIZ / "prolog" / "puente.pl"
PERFIL = RAIZ / "datos" / "entradas" / "perfil_dataset_ec.json"
PROMPT_DATASET = RAIZ / "datos" / "entradas" / "prompt_dataset_ec.txt"


def localizar_swipl():
    """Localiza SWI-Prolog en PATH o en su carpeta habitual de Windows."""
    encontrado = shutil.which("swipl")
    if encontrado:
        return encontrado
    for ruta in (Path("C:/Program Files/swipl/bin/swipl.exe"),
                 Path("C:/Program Files (x86)/swipl/bin/swipl.exe")):
        if ruta.is_file():
            return str(ruta)
    raise FileNotFoundError(
        "No se encontró SWI-Prolog. Instálenlo y agreguen swipl a PATH. "
        "En Windows también se reconoce su carpeta habitual de instalación."
    )


def consultar_prolog(*args):
    """Transporta entradas y salidas. No aplica reglas ni interpreta los hechos."""
    cmd = [localizar_swipl(), "-q", "-s", str(PUENTE), "--", *map(str, args)]
    resultado = subprocess.run(
        cmd, cwd=RAIZ, capture_output=True, encoding="utf-8", errors="replace",
        timeout=25, check=False
    )
    if resultado.returncode != 0:
        raise RuntimeError(resultado.stderr.strip() or "SWI-Prolog terminó con un error.")
    try:
        datos = json.loads(resultado.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Prolog no devolvió JSON válido.\n" +
                           resultado.stderr.strip() + "\n" + resultado.stdout[:1000]) from exc
    if not datos.get("ok"):
        raise RuntimeError(datos.get("error", "No se pudo realizar la operación."))
    return datos


class Aplicacion(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PD8 | Revisor de descripciones")
        self.geometry("1100x760")
        self.minsize(850, 650)
        self.configure(bg="#eef3f6")
        self.dataset = tk.StringVar(value="dataset_ec")
        self.ronda = tk.StringVar(value="0")
        self.estado = tk.StringVar(value="Carga un ejemplo o pega una descripción de la IA.")
        self._construir()

    def _construir(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure("TFrame", background="#eef3f6")
        estilo.configure("TLabel", background="#eef3f6", foreground="#173248", font=("Segoe UI", 10))
        estilo.configure("Title.TLabel", font=("Segoe UI", 23, "bold"))
        estilo.configure("TButton", font=("Segoe UI", 10), padding=7)
        estilo.configure("Accent.TButton", background="#087e83", foreground="white")
        estilo.map("Accent.TButton", background=[("active", "#086970")])

        cont = ttk.Frame(self, padding=20)
        cont.pack(fill="both", expand=True)
        ttk.Label(cont, text="PD8 · Revisor de descripciones", style="Title.TLabel").pack(anchor="w")
        ttk.Label(cont, text="Prolog detecta contradicciones; la IA propone correcciones; el conocimiento se conserva.").pack(anchor="w", pady=(2, 12))
        ttk.Label(cont, text="Matthew Feijoo · Ariel Serrano · Abby Román | Excel: dataset.xlsx").pack(anchor="w", pady=(0, 12))

        opciones = ttk.Frame(cont)
        opciones.pack(fill="x", pady=(0, 10))
        ttk.Label(opciones, text="ID del dataset:").pack(side="left")
        ttk.Entry(opciones, textvariable=self.dataset, width=24).pack(side="left", padx=(5, 18))
        ttk.Label(opciones, text="Ronda:").pack(side="left")
        ttk.Combobox(opciones, textvariable=self.ronda, values=["0", "1", "2", "3"], state="readonly", width=4).pack(side="left", padx=5)
        ttk.Button(opciones, text="Consultar lo guardado", command=self.consultar).pack(side="right")
        ttk.Button(opciones, text="Ver dataset", command=self.ver_dataset).pack(side="right", padx=6)

        columnas = ttk.Panedwindow(cont, orient="horizontal")
        columnas.pack(fill="both", expand=True)
        izquierda, derecha = ttk.Frame(columnas, padding=7), ttk.Frame(columnas, padding=7)
        columnas.add(izquierda, weight=1)
        columnas.add(derecha, weight=1)

        ttk.Label(izquierda, text="1. Descripción completa de la IA (hechos)").pack(anchor="w")
        botones = ttk.Frame(izquierda)
        botones.pack(fill="x", pady=6)
        ttk.Button(botones, text="Ejemplo incorrecto", command=lambda: self.ejemplo(False)).pack(side="left")
        ttk.Button(botones, text="Ejemplo corregido", command=lambda: self.ejemplo(True)).pack(side="left", padx=5)
        ttk.Button(botones, text="Abrir .pl o .txt", command=self.abrir).pack(side="left")
        self.entrada = self.caja(izquierda, monospace=True)
        ttk.Button(izquierda, text="Copiar prompt del Excel real", command=self.prompt_inicial).pack(anchor="w", pady=(6, 0))
        ttk.Button(izquierda, text="Cargar y analizar con Prolog", style="Accent.TButton", command=self.analizar).pack(fill="x", pady=(6, 0))
        ttk.Label(izquierda, text="La práctica usa columnas del Excel real, pero hechos simulados.").pack(anchor="w", pady=6)

        ttk.Label(derecha, text="2. Resultados de Prolog").pack(anchor="w")
        pestañas = ttk.Notebook(derecha)
        pestañas.pack(fill="both", expand=True)
        self.salidas = {}
        for nombre, etiqueta in [("explicaciones", "Contradicciones"), ("prompt", "Corrección"),
                                  ("hechos", "Base de hechos"), ("historial", "Historial")]:
            marco = ttk.Frame(pestañas, padding=5)
            pestañas.add(marco, text=etiqueta)
            self.salidas[nombre] = self.caja(marco, monospace=nombre in ("hechos", "historial"), editable=False)
            if nombre == "prompt":
                ttk.Button(marco, text="Copiar mensaje a la IA", command=self.copiar_correccion).pack(fill="x", pady=6)
        self.pestañas = pestañas
        ttk.Label(cont, textvariable=self.estado, wraplength=980).pack(fill="x", pady=(10, 0))

    def caja(self, parent, monospace=False, editable=True):
        marco = ttk.Frame(parent)
        marco.pack(fill="both", expand=True)
        t = tk.Text(marco, wrap="word", font=("Consolas" if monospace else "Segoe UI", 11),
                    padx=10, pady=10, bg="white", fg="#173248", relief="flat", height=9,
                    undo=editable)
        sc = ttk.Scrollbar(marco, orient="vertical", command=t.yview)
        t.configure(yscrollcommand=sc.set)
        sc.pack(side="right", fill="y")
        t.pack(side="left", fill="both", expand=True)
        if not editable:
            t.config(state="disabled")
        return t

    @staticmethod
    def poner(caja, texto, editable=False):
        caja.config(state="normal")
        caja.delete("1.0", "end")
        caja.insert("1.0", texto)
        if not editable:
            caja.config(state="disabled")

    def ejemplo(self, corregido):
        self.dataset.set("dataset_ec_practica")
        self.ronda.set("1" if corregido else "0")
        archivo = RAIZ / "demo" / ("dataset_ec_corregido.pl" if corregido else "dataset_ec_incorrecto.pl")
        self.poner(self.entrada, archivo.read_text(encoding="utf-8"), editable=True)
        self.estado.set("Práctica aislada: hechos simulados con columnas reales. Presiona Analizar.")

    def abrir(self):
        archivo = filedialog.askopenfilename(filetypes=[("Hechos de Prolog", "*.pl *.txt"), ("Todos", "*.*")])
        if archivo:
            try:
                self.poner(self.entrada, Path(archivo).read_text(encoding="utf-8"), editable=True)
            except (OSError, UnicodeError) as e:
                messagebox.showerror("No se pudo abrir", str(e))

    def dataset_actual(self):
        d = self.dataset.get().strip()
        if not d:
            raise ValueError("Escribe el ID del dataset que aparece en los hechos.")
        return d

    def analizar(self):
        temporal = None
        try:
            d = self.dataset_actual()
            contenido = self.entrada.get("1.0", "end-1c").strip()
            if not contenido:
                raise ValueError("Pega o abre una descripción completa antes de analizar.")
            with tempfile.NamedTemporaryFile("w", suffix=".pl", encoding="utf-8", delete=False) as f:
                temporal = Path(f.name)
                f.write(contenido)
            self.mostrar(consultar_prolog("analizar", d, self.ronda.get(), temporal))
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as e:
            messagebox.showerror("No se pudo analizar", str(e))
        finally:
            if temporal is not None:
                temporal.unlink(missing_ok=True)

    def consultar(self):
        try:
            self.mostrar(consultar_prolog("estado", self.dataset_actual()))
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as e:
            messagebox.showerror("No se pudo consultar", str(e))

    def mostrar(self, resultado):
        hechos = resultado["hechos"]
        n = resultado["contradicciones"]
        explicaciones = resultado["explicaciones"]
        vista = "\n\n".join(f"{i}. {x}" for i, x in enumerate(explicaciones, 1))
        if not hechos:
            vista = "No hay hechos guardados para este dataset."
        elif not explicaciones:
            vista = "Las reglas actuales no encontraron contradicciones. Esto no garantiza que todos los hechos sean correctos."
        self.poner(self.salidas["explicaciones"], vista)
        self.poner(self.salidas["prompt"], resultado["prompt"] or "No hay mensaje de corrección pendiente.")
        self.poner(self.salidas["hechos"], "\n".join(hechos) or "Sin hechos guardados.")
        self.poner(self.salidas["historial"], "\n".join(resultado["historial"]) or "Sin cambios registrados.")
        self.prompt = resultado["prompt"]
        self.estado.set(f"Dataset: {resultado['dataset']} | Hechos: {len(hechos)} | Contradicciones/alertas: {n}. "
                        "La consulta a Prolog finalizó; pueden volver a abrir la aplicación y consultar lo guardado.")
        self.pestañas.select(0)

    def copiar(self, texto):
        self.clipboard_clear()
        self.clipboard_append(texto)
        self.estado.set("Texto copiado. Pégalo en la conversación con la IA.")

    def ver_dataset(self):
        try:
            perfil = json.loads(PERFIL.read_text(encoding="utf-8"))
            ventana = tk.Toplevel(self)
            ventana.title("Dataset Excel · Hoja1")
            ventana.geometry("950x510")
            cuerpo = ttk.Frame(ventana, padding=15)
            cuerpo.pack(fill="both", expand=True)
            ttk.Label(cuerpo, text=f"{perfil['registros']:,} registros · {len(perfil['columnas'])} columnas · {perfil['hoja']}",
                      style="Title.TLabel").pack(anchor="w", pady=(0, 8))
            caja = self.caja(cuerpo, monospace=True, editable=False)
            nombres = "\n".join(f"{a} → {b}" for a, b in perfil["columnas"])
            self.poner(caja, "Columnas originales → identificadores Prolog\n" + nombres +
                       "\n\nMuestra de 8 filas reales (CSV)\n" + perfil["muestra_csv"])
            ttk.Label(cuerpo, text="El Excel original completo está incluido; la IA recibe solo una muestra y sus encabezados.").pack(anchor="w", pady=7)
        except (OSError, ValueError) as e:
            messagebox.showerror("No se pudo leer el perfil del Excel", str(e))

    def prompt_inicial(self):
        try:
            texto = PROMPT_DATASET.read_text(encoding="utf-8")
            self.dataset.set("dataset_ec")
            self.ronda.set("0")
            self.copiar(texto)
            self.estado.set("Prompt del Excel real copiado. Pégalo en la IA; después pega su respuesta completa aquí (dataset_ec, ronda 0).")
        except OSError as e:
            messagebox.showerror("No se pudo abrir el prompt", str(e))

    def copiar_correccion(self):
        if getattr(self, "prompt", ""):
            self.copiar(self.prompt)
        else:
            messagebox.showinfo("Sin mensaje", "Analiza primero una descripción con contradicciones.")

if __name__ == "__main__":
    Aplicacion().mainloop()
