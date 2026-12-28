"""Tabla v2 de la cifra de Felipe IV a Briceño (31-XII-1645): EDICIÓN, hecha a mano el 2026-12-29 con la carta entera y su
descifrado, después de las pruebas 1 y 2. No es una prueba: no hay texto apartado que no se haya usado.
Uso: python3 -I analisis/tabla_v2.py .  -> resultados/lectura_tabla_v2.txt (renglón a renglón) y el parecido con el descifrado."""
import difflib, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]) / "resultados"
# Valor de cada signo («» = nulo). Dudosos con «?» en el comentario de la derecha.
T = {
    # sílabas escritas consonante+vocal: v→c, x→l, y→m, m→d, l→d, s→s
    "vo": "co", "ve": "ce", "va": "ca", "vi": "ci", "xo": "lo", "xa": "la", "xe": "le", "xu": "lu", "ya": "ma", "yo": "mo", "ye": "me",
    "me": "de", "la": "da", "sa": "sa", "se": "se", "si": "si", "so": "so", "su": "su",
    # vocal+l = vocal+n; vocal+t = r+vocal (al-reves); er = el
    "al": "an", "el": "en", "ul": "un", "at": "ra", "et": "re", "it": "ri", "ot": "ro", "er": "el",
    # números en filas de cinco: 30 b, 35 f, 40 g, 45 n, 50 p, 55 t (a e i o u)
    "31": "be", "32": "bi", "33": "bo", "37": "fi", "40": "ga", "45": "na", "46": "ne", "47": "ni", "48": "no",
    "50": "pa", "53": "po", "54": "pu", "55": "ta", "56": "te", "57": "ti", "58": "to", "59": "tu",
    # letras sueltas y números bajos
    "2": "a", "8": "s", "11": "e", "13": "c", "17": "n", "18": "n", "22": "r", "26": "i", "78": "j",
    "a": "f", "g": "d", "h": "l", "m": "o", "n": "i", "p": "r", "r": "t", "x": "u", "x-": "h", "y": "z",
    # nomenclátor y otros
    "60": "que", "mul": "un ministro", "pal": "pa", "/": "pe", "mat": "cho", "f-": "hecho", "ro": "p",  # ro dudoso (¿20?)
    "o-": "", "L": "",
}
def base(s): return re.sub(r"(=|\^\w|'|\.|,,|,|\?|//)+$", "", s)
def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "z").replace("ñ", "n")
    return re.sub(r"(.)\1+", r"\1", t.translate(str.maketrans("vuy", "bbi")))
out, todo, sin = [], [], []
for l in (R / "transcripcion_v1_cifra_consenso.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or ":" not in l: continue
    k, c = l.split(":", 1); v = []
    for s in c.split():
        b = base(s)
        if b in T: v.append(T[b] or "·")
        else: v.append(f"<{b}>"); sin.append(b)
    out.append(f"{k}: " + " ".join(v)); todo.append(" ".join(x for x in v if not x.startswith("<")))
desc = norm(" ".join(l.split(":", 1)[1] for l in (R / "transcripcion_v1_descifrado_lectorA.txt").read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
p = difflib.SequenceMatcher(None, norm(" ".join(todo)), desc, autojunk=False).ratio()
cab = [f"# Lectura de la cifra con la tabla v2 (edición, no prueba). Parecido con el descifrado de la época: {p:.3f}. Signos sin valor: {len(sin)} {sorted(set(sin))}"]
(R / "lectura_tabla_v2.txt").write_text("\n".join(cab + out) + "\n", encoding="utf-8"); print(cab[0])
