"""Consenso mecánico de las dos copias a ciegas de la cifra (regla escrita en resultados/prueba1_prediccion.json antes de verlas).
Uso: python3 -I analisis/consenso_cifra.py . -> resultados/transcripcion_v1_cifra_consenso.txt
Por renglón, emparejando signos con difflib: iguales -> ese signo; distintos en la misma posición -> el del lector A con «?»;
signo que solo trae un lector -> fuera (se anota en la cabecera)."""
import difflib, re, sys
from pathlib import Path
R = Path(sys.argv[1]) / "resultados"
def carga(f):
    d = {}
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        if ":" in l and not l.startswith("#"):
            k, c = l.split(":", 1); c = re.sub(r"\[claro:[^\]]*(\]|$)", " ", c); c = re.sub(r"\[[^\]]*\]", " ", c); d[k.strip()] = c.split()  # quita el claro (arreglo del 2026-12-29, antes de comprobar)
    return d
A, B = carga("transcripcion_v1_cifra_lectorA.txt"), carga("transcripcion_v1_cifra_lectorB.txt")
limpio = lambda s: s.rstrip("?")
out, fuera, n, igual = [], [], 0, 0
for k in sorted(set(A) | set(B)):
    a, b = A.get(k, []), B.get(k, []); res = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [limpio(s) for s in a], [limpio(s) for s in b], autojunk=False).get_opcodes():
        if op == "equal":
            res += [limpio(s) for s in a[i1:i2]]; igual += i2 - i1
        elif op == "replace" and i2 - i1 == j2 - j1:
            res += [limpio(s) + "?" for s in a[i1:i2]]
        else:
            fuera.append(f"{k}: A «{' '.join(a[i1:i2]) or '-'}» / B «{' '.join(b[j1:j2]) or '-'}»")
    n += len(res); out.append(f"{k}: " + " ".join(res))
cab = [f"# Consenso mecánico de los lectores A y B (analisis/consenso_cifra.py). {n} signos; {igual} iguales en las dos copias.",
       "# Fuera por no coincidir en número: " + (" | ".join(fuera) or "nada")]
(R / "transcripcion_v1_cifra_consenso.txt").write_text("\n".join(cab + out) + "\n", encoding="utf-8"); print(cab[0]); print(len(fuera), "tramos fuera")
