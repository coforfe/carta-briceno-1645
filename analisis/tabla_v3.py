"""Tabla v3 de la cifra de Felipe IV a Briceño (31-XII-1645): EDICIÓN, 2026-12-29. Corrige la v2 con la copia de edición v2, en la que ya están las
sílabas con l de lazo: la = da, le = de, li = di, lo = do (señalado por Cyphersolver, aviso 4892). No es una prueba: usa toda la carta.
Uso: python3 -I analisis/tabla_v3.py .  -> resultados/lectura_tabla_v3.txt y resultados/tabla_v3.tsv"""
import collections, difflib, re, sys, unicodedata
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
T = {
    # sílabas escritas: cambia la consonante y se queda la vocal: v→c, x→l, y→m, l→d, s→s; «me» = de es otro signo para «de»
    "va": "ca", "ve": "ce", "vi": "ci", "vo": "co", "xa": "la", "xe": "le", "xo": "lo", "xu": "lu", "ya": "ma", "ye": "me", "yo": "mo",
    "la": "da", "le": "de", "li": "di", "lo": "do", "me": "de", "sa": "sa", "se": "se", "si": "si", "so": "so", "su": "su",
    # vocal+l = vocal+n; vocal+t = r+vocal; er = el
    "al": "an", "el": "en", "ol": "on", "ul": "un", "at": "ra", "et": "re", "it": "ri", "ot": "ro", "er": "el",
    # números en filas de cinco (a e i o u): 30 b, 35 f, 40 g, 45 n, 50 p, 55 t
    "31": "be", "32": "bi", "33": "bo", "37": "fi", "40": "ga", "45": "na", "46": "ne", "47": "ni", "48": "no",
    "50": "pa", "53": "po", "54": "pu", "55": "ta", "56": "te", "57": "ti", "58": "to", "59": "tu",
    # letras: números bajos y letras sueltas
    "2": "a", "8": "s", "11": "e", "13": "c", "17": "n", "18": "n", "20": "p", "22": "r", "26": "i", "77-": "j",
    "a": "f", "g": "d", "h": "l", "m": "o", "n": "i", "p": "r", "r": "t", "x": "u", "x-": "h", "y": "z",
    # palabras o trozos
    "60": "que", "mul": "ministro", "pal": "pa", "/": "pe", "mat": "cho", "f-": "hecho",
    # sin sonido: el óvalo cruzado suelto separa frases; encima de otro signo parece anularlo (inferido, dos casos)
    "θ": "", "L^θ": "", "29^θ": "",
}
def norm(t, dobles=False):  # la misma normalización que en tabla_v2.py; dobles=True no junta las letras repetidas
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "z").replace("ñ", "n")
    t = t.translate(str.maketrans("vuy", "bbi"))
    return t if dobles else re.sub(r"(.)\1+", r"\1", t)
def base(x): return re.sub(r"(\.|\?)+$", "", x)
out, todo, casos = [], [], collections.Counter()
for l in (R / "transcripcion_v2_cifra_edicion.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or ":" not in l: continue
    k, c = l.split(":", 1); c = re.sub(r"\[[^\]]*\]", " ", c); v = []
    for x in c.split():
        b = base(x); casos[b] += 1; assert b in T, (k, b); v.append(T[b] or "·")
    out.append(f"{k}: " + " ".join(v)); todo.append(" ".join(v))
lec = " ".join(todo)
def desc(f): return " ".join(l.split(":", 1)[1] for l in (R / f).read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#"))
d1 = desc("transcripcion_v1_descifrado_lectorA.txt")
d2 = re.sub(r"\[(?!claro)([^\]]*)\]", r"\1", desc("transcripcion_v2_descifrado_edicion.txt"))  # con las abreviaturas desarrolladas
P = lambda d: difflib.SequenceMatcher(None, norm(lec), norm(d), autojunk=False).ratio()
dif, a, b = [], norm(lec), norm(d2)
for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != "equal": dif.append(f"#   …{a[max(0, i-10):i]}[{a[i:j]}]{a[j:j+6]}…  frente a  …{b[max(0, m-10):m]}[{b[m:n]}]{b[n:n+6]}…")
W = [norm(w, True) for w in re.sub(r"\[[^\]]*\]", " ", d2).split() if norm(w)]  # palabras del descifrado que salen enteras en la lectura
real = "".join(W); assert len(W) > 100
bien, pos, sm = 0, 0, difflib.SequenceMatcher(None, real, norm(lec, True), autojunk=False)
ok = [False] * len(real)
for i, j, n in sm.get_matching_blocks():
    for q in range(i, i + n): ok[q] = True
mal = []
for w in W:
    if all(ok[pos:pos + len(w)]): bien += 1
    else: mal.append(w)
    pos += len(w)
cab = [f"# Lectura de la cifra con la tabla v3 (edición, no prueba). {sum(casos.values())} signos, {len(casos)} distintos, ninguno sin valor.",
       f"# Parecido con el descifrado de la época: {P(d1):.3f} medido como en la v2 (que daba 0.941) y {P(d2):.3f} con la copia corregida.",
       f"# Palabras del descifrado que salen enteras: {bien} de {len(W)}. No salen: {', '.join(mal)}.",
       "# Dónde se separan la lectura y el descifrado v2 (sin espacios ni h; v, u = b; y = i):"] + dif
(R / "lectura_tabla_v3.txt").write_text("\n".join(cab + out) + "\n", encoding="utf-8")
(R / "tabla_v3.tsv").write_text("signo\tvalor\tveces\n" + "\n".join(f"{x}\t{T[x] or '(sin sonido)'}\t{casos[x]}" for x in T) + "\n", encoding="utf-8")
print("\n".join(cab + out)); print([x for x in T if not casos[x]])
