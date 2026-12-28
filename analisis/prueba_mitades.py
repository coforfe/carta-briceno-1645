"""Prueba 2: tabla sacada solo de la primera mitad de la cifra de Briceño (renglones 002_01-002_09) y su descifrado; se prueba,
sin cambios, en la segunda mitad (002_10-002_17), que no se usa para sacarla.

Uso: python3 -I analisis/prueba_mitades.py . calibrar  -> resultados/tabla_mitad1_v1.tsv (congelada) y resultados/prueba2_calibrar.json
     python3 -I analisis/prueba_mitades.py . comprobar -> resultados/prueba2_comprobar.json
Alineado: el EM de Cárdenas (alinear_em.py, Viterbi duro, 12 iteraciones, trozos de 0 a 5 letras), con una sola diferencia: el final
del texto es libre (la primera mitad de la cifra se alinea con un principio del descifrado de cualquier largo). Donde acaba ese
principio empieza el texto con que se compara la segunda mitad.
Tabla: valor más frecuente de cada signo, si sale al menos 2 veces y gana en el 35 % o más (la regla de Cárdenas).
Medida: parecido (SequenceMatcher.ratio) de textos normalizados; control: 1.000 lecturas con los valores barajados entre tipos de signo."""
import collections, difflib, json, math, random, re, sys, unicodedata
from pathlib import Path
ROOT = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]; R = ROOT / "resultados"; SEED = 20290002; MAXL = 5; ITER = 12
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
M1 = [s for k, ss in CIF if k < CORTE for s in ss]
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
if FASE == "calibrar":
    tabla = {}
    for it in range(ITER):
        alin, kfin = viterbi_libre(M1, TXT, tabla); cuenta = collections.defaultdict(collections.Counter)
        for tk, s in zip(M1, alin): cuenta[tk][s] += 1
        tabla = {tk: {s: math.log((v + 0.1) / (sum(c.values()) + 1)) for s, v in c.items()} for tk, c in cuenta.items()}
    filas = [f"{tk}\t{c.most_common(1)[0][0] or '∅'}\t{c.most_common(1)[0][1]}\t{sum(c.values())}\t{c.most_common(1)[0][1] / sum(c.values()):.2f}"
             for tk, c in sorted(cuenta.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))]
    (R / "tabla_mitad1_v1.tsv").write_text("signo\tvalor\tveces\ttotal\tproporcion\n" + "\n".join(filas) + "\n", encoding="utf-8")
    (R / "alineado_mitad1_v1.txt").write_text(f"# fin del texto alineado: letra {kfin} de {len(TXT)}\n" + " ".join(f"{t}={s or '∅'}" for t, s in zip(M1, alin)) + "\n", encoding="utf-8")
    T = cargar_tabla(R / "tabla_mitad1_v1.tsv")
    res = dict(fase=FASE, signos_mitad1=len(M1), letras_alineadas=kfin, letras_total=len(TXT), signos_en_tabla=len(T),
               positivo_misma_mitad=medir(T, M1, TXT[:kfin], 200))
else:
    T = cargar_tabla(R / "tabla_mitad1_v1.tsv")
    kfin = int(re.search(r"letra (\d+)", (R / "alineado_mitad1_v1.txt").read_text(encoding="utf-8")).group(1))
    M2 = [s for k, ss in CIF if k >= CORTE for s in ss]
    res = dict(fase=FASE, texto_resto=len(TXT) - kfin, lectura=norm("".join(T.get(s, "") for s in M2)), medida=medir(T, M2, TXT[kfin:]))
(R / f"prueba2_{FASE}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "lectura"}, ensure_ascii=False))
