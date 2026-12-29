# Felipe IV a Antonio Briceño Ronquillo, Madrid, 31-XII-1645: informe de trabajo

AHNOB, OSUNA,CT.7,D.17(1-3) (PARES 3939447). Imagen 2: la carta en cifra; imagen 3: su descifrado de la época, completo; imágenes
4-21: el papel francés que se adjunta, en claro. No hay texto cifrado sin descifrar: lo que se busca es **la tabla** y su parentesco con
las de Cárdenas 1650 (misma época, correspondencia con Roma).

## Copias (2026-12-29)

- Descifrado: `resultados/transcripcion_v1_descifrado_lectorA.txt` (Claude, sesión principal), copiado antes de existir ninguna copia de
  la cifra. 523 letras normalizadas.
- Cifra: dos lectores a ciegas (subagentes), `..._cifra_lectorA.txt` (329 signos) y `..._lectorB.txt` (357). Difieren sobre todo en la
  **l de lazo**: A la une a su sílaba («el», «lo»); B la copia aparte como «L» («el L», «L o»). Consenso mecánico con la regla escrita en
  la predicción de la prueba 1 (`analisis/consenso_cifra.py`): 312 signos, 293 iguales; 27 tramos fuera, casi todos esas «L».
  - Arreglo antes de comprobar: el script no quitaba el «[claro: …]» del primer renglón del lector A; se corrigió solo eso.

## Prueba 1 · Las tablas de Cárdenas 1650 en esta carta (2026-12-29)

- **Scripts:** `analisis/prueba_tablas_cardenas.py` (lee las tablas congeladas de `CartasCardenas1650`, sin escribir allí)
- **Semilla:** 20290001
- **Orden:** `python3 -I analisis/prueba_tablas_cardenas.py . <carpeta_cardenas> calibrar`, después `... comprobar`
- **Resultados:** `resultados/prueba1_calibrar.json`, `resultados/prueba1_comprobar.json`
- **Predicción sellada:** `resultados/prueba1_prediccion.json`, commit 1d32fd2 (antes de existir las copias de la cifra)

**Antes de mirar.** Calibración solo con Cárdenas: su tabla B en su carta apartada 13, 0,81; su tabla A en la carta 3, 0,891; la tabla
equivocada, 0,084; barajadas, 0,25 como mucho. Pasa si, con la A o con la B, parecido ≥ barajadas + 0,10 y ≥ 0,50. Expectativa escrita:
que no pase, porque cada correspondencia solía llevar su cifra.

**Resultado.** Tabla A: 0,185 (barajadas hasta 0,324). Tabla B: 0,140 (hasta 0,302). **No pasa.** Las tablas de Cárdenas no son las de
esta carta.

## Prueba 2 · Tabla de la primera mitad, probada en la segunda (2026-12-29)

- **Scripts:** `analisis/prueba_mitades.py` (EM de Cárdenas con final libre)
- **Semilla:** 20290002
- **Orden:** `python3 -I analisis/prueba_mitades.py . calibrar`, después `... comprobar`
- **Resultados:** `resultados/tabla_mitad1_v1.tsv`, `resultados/alineado_mitad1_v1.txt`, `resultados/prueba2_calibrar.json`,
  `resultados/prueba2_comprobar.json`
- **Predicción sellada:** `resultados/prueba2_prediccion.json`, commit 25bd4ef

**Antes de mirar.** La primera mitad (002_01-002_09, 163 signos) se alinea con las primeras 304 letras del descifrado. Tabla: 28 signos
(al menos 2 casos y el 35 % o más). Sobre su propia mitad, 0,587; barajadas, 0,308. Pasa si en la segunda mitad parecido ≥ barajadas + 0,10
y ≥ 0,45.

**Resultado.** Segunda mitad, 147 signos frente a las 219 letras restantes: **0,545**; barajadas, p99 0,330 y máximo 0,365. Pide 0,465
y 0,45: **pasa.**

**Límite.** Pasa con poco: la tabla tiene 28 signos, cubre el 54 % de la segunda mitad y su lectura no se entiende de corrido. Prueba que
la tabla recoge algo real del sistema, no que la carta se lea con ella. Con una sola carta no hay más texto para probar.

## Tabla de edición v1 (después de las pruebas; no es prueba)

`analisis/tabla_edicion.py` → `resultados/tabla_edicion_v1.tsv`, con la carta entera. Lo que se ve (inferido, con los casos al lado):

- **Sílabas escritas cambiadas, la vocal se conserva:** v→c (vo = «co» 6/9, ve = «ce» 3/4, va = «ca» 2/2, vi = «ci» 5/7), x→l (xo = «lo»,
  xa = «la»), m→d (me = «de» 10/17); s se queda (sa, se, so). Inversas: al = «an» 3/3, el = «en», ot = «on».
- **Números en filas de cinco:** 30-34 b (31 = «be», 32 = «bi»), 35-39 f (37 = «fi»), 40 g (40 = «ga»), 45-49 n (46 = «ne», 48 = «no» 3/3),
  50-54 p (50 = «p…»), 55-59 t (58 = «to»). Es la misma **estructura** que las tablas de Cárdenas, con otras consonantes.
- **Nomenclátor:** 60 = «que» (en el contexto sale «qbe» = «que» normalizado), como en la tabla B de Cárdenas.
- **Números bajos, los más frecuentes** (8, 18, 2, 22, 26, 11): parecen letras sueltas (8 = «s», 18 = «n», 11 = «e»…), con mucho ruido.
- Falta: revisarla a mano signo a signo contra el descifrado y escribir la tabla v2 en archivo nuevo.

## Tabla v2, hecha a mano (2026-12-29; edición, no prueba)

`analisis/tabla_v2.py` → `resultados/lectura_tabla_v2.txt`. Hecha con la carta entera y su descifrado, después de las pruebas 1 y 2;
no queda texto apartado, así que **no es una prueba**: la prueba es la 2, que pasó por poco con la tabla automática de la mitad.

- **Lee la cifra entera** (comprobado): ningún signo sin valor; parecido con el descifrado de la época, 0,941 (la tabla automática
  de edición v1 daba 0,568).
- **El sistema** (inferido de esta carta):
  - sílabas escritas consonante+vocal con la consonante cambiada y la vocal igual: v→c, x→l, y→m, m→d, l→d; la s se queda;
  - vocal+l se lee vocal+n (al, el, ul = an, en, un); **vocal+t se lee r+vocal** (at, et, it, ot = ra, re, ri, ro); er = el;
  - números en filas de cinco: 30-34 b, 35-39 f, 40-44 g, 45-49 n, 50-54 p, 55-59 t (37 = fi, 48 = no, 53 = po, 58 = to…);
  - números bajos y letras sueltas para letras: 2 = a, 8 = s, 11 = e, 18 = n, 22 = r, 26 = i; a = f, g = d, h = l, m = o, n = i, x = u, y = z;
  - nomenclátor: 60 = «que», mul = «un ministro», f- = «hecho», mat = «cho»; el óvalo cruzado (o-) y el gancho (L) son nulos.
- **El secretario abrevia:** se salta sílabas que el lector repone (sa-ca = «sacado», pa-re-ci = «parecido», en-te-n-r = «entender»).
  **Falso, corregido en la tabla v3:** las sílabas están en la carta; las perdía la copia de consenso.
- **Dudas:** `ro` (¿20?) = «p» en *prisionero*; `y` = «z» casi siempre, pero en *remitiros* hace falta «mi»; el final «ce en el» por
  *dijeren* no cuadra.
- **Parentesco con Cárdenas 1650 (inferido):** la misma estructura (filas de cinco, sílabas cambiadas, 60 = «que»), con otras
  consonantes. La prueba 1 mostró que no es la misma tabla.

## Tabla v3 y copia de edición (2026-12-29; edición, no prueba)

**Origen.** Cyphersolver (https://github.com/dbourdeau/cyphersolver/issues/4892) vio que el consenso había perdido 27 tramos con la l de lazo y que en la copia del
lector A están las sílabas que dimos por abreviadas. Propuso lo = do, le = de, li = di, leyó 20 donde copiamos «ro» y pidió mirar cuatro signos.

**Qué se ha hecho.** `resultados/transcripcion_v2_cifra_edicion.txt` (copia del lector A con cada diferencia mirada en la foto),
`resultados/transcripcion_v2_descifrado_edicion.txt`, `analisis/tabla_v3.py` → `resultados/lectura_tabla_v3.txt` y `resultados/tabla_v3.tsv`.
Las copias a ciegas, el consenso y las pruebas selladas no se tocan.

**Comprobado en la foto:**
- 002_03: «20», no «ro».
- 002_05: «47», no «37»: *desconfianza* sale con «ni» donde hace falta «fi». Descuido del secretario (inferido: 47 = «ni» en *convenientes* y
  *conveniente*, y 37 = «fi» en *oficios*).
- 002_09: «y» sola, no «yi» (inferido: falta la i).
- 002_12: «ol», probable: óvalo cerrado, sin el trazo interior de la e.
- 002_17: «li ve. el er. θ», sin huecos. El descifrado dice «se os dizen en el», no «dijeren el»: la z de esa mano baja como una j (igual en «hizo» y
  «Paz») y la n final está corregida con un borrón. La cifra da «dice en el».

**Medido:** 0,972 con la misma medida que la v2 (0,941); 0,992 con la copia corregida del descifrado y las abreviaturas desarrolladas; 119 de 122
palabras enteras. Fallan *desconfianza*, *remitiros* y *dizen*.

**Inferido:**
- `me` y `le` valen las dos «de»; la fila l→d queda completa salvo `lu`, que no sale.
- `mul` = «ministro»: el «un» va escrito delante (`ul`).
- El óvalo cruzado suelto (θ) sale cuatro veces, siempre entre frases: al empezar, tras «paz», tras «Santidad» y al acabar. En la línea 16 está encima
  del gancho y del 29, y ninguno de los dos suena: parece anularlos.
