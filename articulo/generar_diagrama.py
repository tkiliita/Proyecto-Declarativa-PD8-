"""Genera el esquema de arquitectura (no son métricas experimentales)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(7.2,2.35))
ax.set_xlim(0,10); ax.set_ylim(0,3.15); ax.axis("off")
def box(x,y,w,h,title,body):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05,rounding_size=0.09",facecolor="#f2f5f6",edgecolor="#32434a",linewidth=1))
    ax.text(x+w/2,y+h*.66,title,ha="center",va="center",fontsize=10,fontweight="bold",color="#182b32")
    ax.text(x+w/2,y+h*.28,body,ha="center",va="center",fontsize=8,color="#182b32")
def arr(x1,y1,x2,y2,txt="",dy=.12):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#39555d"))
    if txt: ax.text((x1+x2)/2,(y1+y2)/2+dy,txt,ha="center",va="bottom",fontsize=7.5)
box(.15,1.05,2.38,1.0,"IA externa (manual)","Hechos y correcciones")
box(3.05,1.05,2.43,1.0,"Interfaz Python","Captura / visualización")
box(6.03,1.05,2.1,1.0,"SWI-Prolog","Reglas + inferencia")
box(6.02,.03,2.12,.65,"Datos auditados","Catálogo + DF")
box(6.02,2.51,2.12,.6,"Base persistente","desc / historial")
arr(2.53,1.75,3.05,1.75); arr(3.05,1.33,2.53,1.33)
arr(5.48,1.75,6.03,1.75); arr(6.03,1.33,5.48,1.33)
ax.text(5.75,2.11,"JSON",ha="center",fontsize=7.5)
arr(7.08,.68,7.08,1.04); arr(7.08,2.06,7.08,2.5)
ax.text(7.25,2.31,"actualiza",va="center",fontsize=7.5)
ax.text(8.37,1.55,"Resultados\ny explicaciones",va="center",fontsize=8)
arr(8.13,1.55,8.34,1.55)
out=Path(__file__).parent/"figuras"/"arquitectura.pdf"
fig.savefig(out,bbox_inches="tight",pad_inches=.03)
print(out)
