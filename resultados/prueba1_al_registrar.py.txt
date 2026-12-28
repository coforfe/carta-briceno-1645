"""Prueba 1: ¿las tablas de Cárdenas 1650 (A y B, congeladas en su repositorio), sin ningún cambio, leen la cifra de Briceño de 1645?

Uso: python3 -I analisis/prueba_tablas_cardenas.py . <carpeta_cardenas> calibrar|comprobar
calibrar: solo cartas de Cárdenas (control positivo: tabla B en su carta apartada 13; tabla A en su carta 3).
comprobar: la cifra de Briceño (resultados/transcripcion_v1_cifra_consenso.txt) frente a su descifrado (..._descifrado_lectorA.txt).
Medida: la de Cárdenas (prueba_cotejo.py): SequenceMatcher.ratio entre lectura y descifrado normalizados.
Control: 1.000 lecturas con los valores de la tabla barajados entre los tipos de signo de la propia cifra (semilla fija).
Lee los archivos de Cárdenas; no escribe nada allí."""
import importlib.util, json, random, sys
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); C = Path(sys.argv[2]).resolve(); FASE = sys.argv[3]; SEED = 20290001
def cargar(nombre, ruta, argv):
    viejo = sys.argv; sys.argv = argv
    spec = importlib.util.spec_from_file_location(nombre, ruta); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    sys.argv = viejo; return m
pc = cargar("pc", C / "analisis/prueba_cotejo.py", ["x", str(C), "x"])
cem = cargar("cem", C / "analisis/clave_desde_em.py", ["x", str(C)])
A = cargar("clave_1650_v2", C / "analisis/clave_1650_v2.py", ["x", str(C)])
TB = cem.Clave(C / "resultados/em_B_todas.tsv")
TABLAS = {"A": A, "B": TB}
def signos(path): return [s for _, ss in cem.Clave.leer_archivo(path) for s in ss]
def desc(path): return pc.norm(" ".join(l.split(":", 1)[1] for l in Path(path).read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
def medir(tabla, cifra, texto, n=1000):
    S = signos(cifra); vals = [tabla.valor(s) or "" for s in S]
    real = pc.parecido(pc.norm(" ".join(vals)), texto)
    tipos = sorted(set(cem.base(s) for s in S)); v0 = {t: (tabla.valor(t) or "") for t in tipos}
    rng = random.Random(SEED); P = []
    for _ in range(n):
        vv = [v0[t] for t in tipos]; rng.shuffle(vv); m = dict(zip(tipos, vv))
        P.append(pc.parecido(pc.norm(" ".join(m[cem.base(s)] for s in S)), texto))
    P.sort(); cub = sum(1 for v in vals if v) / len(vals)
    return dict(signos=len(S), con_valor=round(cub, 3), parecido=round(real, 3), barajadas_p99=round(P[int(.99 * n) - 1], 3), barajadas_max=round(P[-1], 3))
R = C / "resultados"
if FASE == "calibrar":
    res = dict(fase=FASE, tablaB_carta13=medir(TB, R / "transcripcion_v1_carta13_cifra_lectorB.txt", desc(R / "transcripcion_v1_carta13_descifrado_lectorB.txt"), 200),
               tablaA_carta03=medir(A, R / "transcripcion_v1_carta03_cifra_lectorA.txt", desc(R / "transcripcion_v1_carta03_descifrado_lectorA.txt"), 200),
               tablaB_carta03_tabla_equivocada=medir(TB, R / "transcripcion_v1_carta03_cifra_lectorA.txt", desc(R / "transcripcion_v1_carta03_descifrado_lectorA.txt"), 200))
else:
    cif = ROOT / "resultados/transcripcion_v1_cifra_consenso.txt"; t = desc(ROOT / "resultados/transcripcion_v1_descifrado_lectorA.txt")
    res = dict(fase=FASE, letras_descifrado=len(t), **{f"tabla{k}": medir(v, cif, t) for k, v in TABLAS.items()})
(ROOT / f"resultados/prueba1_{FASE}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
