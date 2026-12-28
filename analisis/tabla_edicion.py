"""Tabla de edición v1 (después de las pruebas 1 y 2): EM de alineado con la cifra entera y el descifrado entero, final fijo.
No es una prueba: usa todo el texto. Uso: python3 -I analisis/tabla_edicion.py . -> resultados/tabla_edicion_v1.tsv y resultados/alineado_edicion_v1.txt"""
import collections, difflib, json, math, random, re, sys, unicodedata
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"; SEED = 20290002; MAXL = 5; ITER = 12
CORTE = "002_10"
def base(s): return re.sub(r"(=|\^\w|'|\.|,,|,|\?|//|/)+$", "", s)
def renglones(p):
    out = []
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or ":" not in l: continue
        k, c = l.split(":", 1); c = re.sub(r"\[[^\]]*\]", " ", c)
        out.append((k.strip(), [base(s) for s in c.split() if base(s) and base(s) != "XX"]))
    return out
def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "z").replace("ñ", "n")
    t = t.translate(str.maketrans("vuy", "bbi"))
    return re.sub(r"(.)\1+", r"\1", t)
def previa(tok, s):
    L = len(s); lp = -1.0 * abs(L - 2)
    m = re.fullmatch(r"[b-df-hj-np-tv-z]([aeiou])", tok)
    if m: lp += 3.0 if (L == 2 and s[-1] == m[1]) else 0
    m = re.fullmatch(r"([aeiou])[b-df-hj-np-tv-z]", tok)
    if m: lp += 3.0 if (L == 2 and s[0] == m[1]) else 0
    if L == 0: lp -= 2.0
    return lp
def viterbi_libre(toks, txt, tabla):
    n, m = len(toks), len(txt); best = [dict() for _ in range(n + 1)]; best[0][0] = (0.0, None)
    for i, tk in enumerate(toks):
        tt = tabla.get(tk, {}); nxt = best[i + 1]
        for j, (sc, _) in best[i].items():
            for L in range(0, MAXL + 1):
                k = j + L
                if k > m: break
                s = txt[j:k]; v = tt.get(s)
                if v is None: v = previa(tk, s) - 6.0
                if sc + v > nxt.get(k, (-1e18,))[0]: nxt[k] = (sc + v, (j, s))
    kfin = max(best[n], key=lambda k: best[n][k][0] / 1.0)
    out, k = [], kfin
    for i in range(n, 0, -1):
        _, (j, s) = best[i][k]; out.append(s); k = j
    return out[::-1], kfin
def parecido(a, b): return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
CIF = renglones(R / "transcripcion_v1_cifra_consenso.txt")
TXT = norm(" ".join(l.split(":", 1)[1] for l in (R / "transcripcion_v1_descifrado_lectorA.txt").read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
TODO = [s for k, ss in CIF for s in ss]
def cargar_tabla(p):
    T = {}
    for l in p.read_text(encoding="utf-8").splitlines()[1:]:
        sg, val, veces, tot, prop = l.split("\t")
        if int(tot) >= 2 and float(prop) >= 0.35: T[sg] = "" if val == "∅" else val
    return T
def medir(T, toks, texto, n=1000):
    real = parecido(norm("".join(T.get(s, "") for s in toks)), texto)
    tipos = sorted(set(toks)); v0 = [T.get(t, "") for t in tipos]; rng = random.Random(SEED); P = []
    for _ in range(n):
        vv = v0[:]; rng.shuffle(vv); m = dict(zip(tipos, vv)); P.append(parecido(norm("".join(m[s] for s in toks)), texto))
    P.sort()
    return dict(signos=len(toks), con_valor=round(sum(1 for s in toks if T.get(s)) / len(toks), 3), parecido=round(real, 3),
                barajadas_p99=round(P[int(.99 * n) - 1], 3), barajadas_max=round(P[-1], 3))
tabla = {}
for it in range(ITER):
    alin, kfin = viterbi_libre(TODO, TXT, tabla); cuenta = collections.defaultdict(collections.Counter)
    for tk, s in zip(TODO, alin): cuenta[tk][s] += 1
    tabla = {tk: {s: math.log((v + 0.1) / (sum(c.values()) + 1)) for s, v in c.items()} for tk, c in cuenta.items()}
filas = [f"{tk}\t{c.most_common(1)[0][0] or '∅'}\t{c.most_common(1)[0][1]}\t{sum(c.values())}\t{c.most_common(1)[0][1] / sum(c.values()):.2f}"
         for tk, c in sorted(cuenta.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))]
(R / "tabla_edicion_v1.tsv").write_text("signo\tvalor\tveces\ttotal\tproporcion\n" + "\n".join(filas) + "\n", encoding="utf-8")
(R / "alineado_edicion_v1.txt").write_text(f"# fin del texto alineado: letra {kfin} de {len(TXT)}\n" + " ".join(f"{t}={s or '∅'}" for t, s in zip(TODO, alin)) + "\n", encoding="utf-8")
T = cargar_tabla(R / "tabla_edicion_v1.tsv")
print("letras alineadas", kfin, "de", len(TXT), "; signos en tabla", len(T), "; parecido sobre la carta entera", medir(T, TODO, TXT, 100))
