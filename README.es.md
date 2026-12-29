# La cifra de Felipe IV a Antonio Briceño, 1645

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1645).**

> **Estado: clave reconstruida desde el descifrado de la época y probada en media carta que no se usó para sacarla (por poco).** La
> carta ya tenía su descifrado; lo nuevo es la tabla y cómo funciona el sistema. Falta que la revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Lo que sabemos](#lo-que-sabemos) · [La clave](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo) · [Créditos](#créditos-y-licencias)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

El 31 de diciembre de 1645 Felipe IV escribió desde Madrid a Antonio Briceño Ronquillo, secretario de la embajada en Roma. Le mandaba un
papel quitado a un ministro francés hecho prisionero en Flandes, para que hiciera ver al papa Inocencio X que Francia no quería la paz.
La parte delicada va en cifra. En la misma unidad del Archivo Histórico de la Nobleza (OSUNA,CT.7,D.17) se guardan la cifra, su
descifrado de la época y el papel francés, todo publicado en abierto en PARES.

Hemos buscado lecturas anteriores de esta tabla y no hemos encontrado ninguna, sin agotar la búsqueda. El descifrado es de la época;
nosotros solo reconstruimos la tabla.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a este texto de hace casi cuatro siglos.

### Lo que sabemos

- **Qué dice** (descifrado de la época): que del papel del ministro francés «se han sacado los puntos que han parecido convenientes y que
  pueden ser de mayor recelo y desconfianza para las cosas de su Santidad y para los venecianos», que el rey lo remite para que Briceño dé
  a entender al papa «la intención de franceses y lo que rehúsan la paz, deseándola yo con tantas veras», y que avise del recibo.
- **La clave lee toda la cifra:** con la tabla v3 todos los signos tienen valor y salen enteras 119 de las 122 palabras del descifrado.
  Es edición, no prueba: la tabla está hecha con la carta entera.
- **Es de la misma familia que las tablas de Cárdenas (Londres, 1650), pero no es la misma:** las de Cárdenas no leen esta carta (prueba 1).

### Lo que no sabemos

- Por qué fallan tres palabras. Parecen descuidos al escribir (inferido): 47 («ni») donde *desconfianza* pide 37 («fi»), «y» donde
  *remitiros* pide «yi» («mi»), y *dice* donde el descifrado pone *dizen*.
- Si el último signo de la línea 12 es «ol», como pide *intención*: es lo más probable, pero no seguro.
- Si esta tabla se usó en otras cartas de Roma de esos años.

<!-- clave -->
<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En 1645 España y Francia llevaban diez años en guerra, y en Münster se negociaba una paz general con la mediación del papa. Inocencio X había sido elegido el año anterior. El rey escribe a su hombre en Roma con un arma de propaganda: los puntos del papel francés que más podían inquietar al papa y a Venecia.

**Qué preocupaba.** Ganarse al papa. Briceño debía dar a entender a Su Beatitud, «en ocasiones oportunas», la intención de los franceses y cómo rehusaban la paz, «deseándola yo con tantas veras», dice el rey. Y avisar de que había recibido el despacho.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Retrato de Felipe IV"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_IV_de_Espa%C3%B1a">Felipe IV</a></b><br>escribe</sub></td>
</tr>
</table>

- *Escribe:* **[Felipe IV](https://es.wikipedia.org/wiki/Felipe_IV_de_Espa%C3%B1a)**, desde Madrid («Yo el Rey»).
- *Recibe:* don **Antonio Briceño Ronquillo**, del Consejo de Castilla, que trataba en Roma los asuntos del rey (por la carta).
- *Se menciona a:* el papa **[Inocencio X](https://es.wikipedia.org/wiki/Inocencio_X)** («Su Santidad», «Su Beatitud»); un ministro de Francia hecho prisionero en Flandes (NO VERIFICADO quién); los venecianos.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe IV:** Diego Velázquez, 1644; Frick Collection. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)

</details>

<!-- /contexto -->

## La clave y el sistema de cifrado

Tabla v3, escrita a mano en `analisis/tabla_v3.py` con la carta entera y su descifrado (inferido de esta carta). Cada signo con su valor y
las veces que sale, en `resultados/tabla_v3.tsv`:

| Tipo | Cómo se lee | Ejemplos |
|:---:|:---|:---|
| Sílaba consonante + vocal | Cambia la consonante y se queda la vocal: v→c, x→l, y→m, l→d; la s se queda | vo = «co», xa = «la», ya = «ma»; la, le, li, lo = «da», «de», «di», «do» |
| Otro signo para «de» | El más usado de la carta para esa sílaba | me = «de» |
| Vocal + l | Se lee vocal + n | al = «an», el = «en», ol = «on» (probable), ul = «un» |
| Vocal + t | Se lee al revés, con r | at = «ra», et = «re», it = «ri», ot = «ro» |
| Números en filas de cinco | Cada fila es una consonante con a, e, i, o, u | 30-34 b, 35-39 f, 40-44 g, 45-49 n, 50-54 p, 55-59 t (53 = «po», 58 = «to») |
| Números bajos y letras sueltas | Una letra | 2 = a, 8 = s, 11 = e, 18 = n, 20 = p, 22 = r, 26 = i; a = f, g = d, h = l, m = o, n = i, x = u, y = z |
| Nomenclátor | Una palabra o un trozo | 60 = «que», mul = «ministro», f- (f cruzada) = «hecho» |
| Sin sonido | El óvalo cruzado (θ) separa frases; escrito encima de otro signo, parece anularlo (inferido, dos casos) | θ al empezar, tras *paz*, tras *Santidad* y al acabar; encima del gancho y del 29, en la línea 16 |

El secretario **no abrevia**, aunque lo dijimos en la primera versión: las sílabas que faltaban (*saca-do*, *pareci-do*) están en la carta, y
las había perdido nuestra copia. Lo vio [Cyphersolver](https://github.com/dbourdeau/cyphersolver/issues/4892).
<!-- /clave -->

<!-- cambios -->
## Cambios recientes y conclusiones

### La clave, corregida con la ayuda de Cyphersolver · 29 de diciembre de 2026

![Los cuatro sitios que pidió mirar Cyphersolver, ampliados](docs/img/cuatro_signos.png)

*Los cuatro sitios dudosos, en la foto. Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3) (PARES); recortada y
ampliada.*

- **Un error nuestro.** Decíamos que el secretario se saltaba sílabas. No es verdad: nuestra copia de consenso había perdido 27 tramos en los
  que los dos lectores escribían distinto la l de lazo. Lo vio [Cyphersolver](https://github.com/dbourdeau/cyphersolver/issues/4892), que ya tiene la carta en su
  colección ([`briceno1645`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/briceno1645)).
- **Tres valores nuevos, suyos:** le = «de», li = «di», lo = «do», en la misma fila que la = «da». También es suyo el 20 = «p» (*prisionero*), que
  nosotros copiábamos «ro».
- **El parecido con el descifrado sube de 0,941 a 0,972,** la misma cifra que da Cyphersolver con la copia del lector A.
- **Los cuatro signos que pidió mirar, en la foto:**
  - línea 5: es 47, no 37. *Desconfianza* sale «desconnianza», así que parece un descuido del secretario;
  - línea 9: hay una «y» sola, no «yi». Falta la i de *remitiros*;
  - línea 12: probablemente «ol», así que sale *intención*;
  - línea 17: no falta ningún signo. El error era de nuestra copia del descifrado: no dice «se os dijeren el», sino *se os dizen en el*
    (en este despacho). La letra larga es la z de esa mano, igual que en *hizo* y *Paz*.
- **mul = «ministro»,** sin el «un», que va escrito delante.
- **Ahora salen enteras 119 de las 122 palabras.** No es una prueba: la tabla se ha corregido con la carta entera. Las pruebas 1 y 2 no cambian.

### La clave de Briceño, reconstruida y probada · 29 de diciembre de 2026

![Renglones de números y sílabas con un tramo marcado en rojo](docs/img/cifra_principio.jpg)

*Principio de la cifra. El recuadro marca «pal / h 60 se x- 2 h xo el 53», que se lee* pa-pe-l que se h-a-l-lo en po*: «[de un] papel
que se halló en po[der de un ministro de Francia]». Foto: Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3)
(PARES); recortada, ampliada y con la marca añadida.*

- Dos lectores copiaron la cifra a ciegas (329 y 357 signos). Solo difieren en cómo escribir la l de lazo.
- Las dos tablas de Cárdenas, sin cambios, no leen esta carta: es otra tabla de la misma familia.
- Una tabla sacada solo de la primera mitad lee la segunda mejor que 1.000 tablas barajadas (0,545 frente a 0,365): pasa la prueba, por poco.
- Con la carta entera, la tabla v2 lee toda la cifra.

## Todas las pruebas en orden

| Prueba | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Las tablas de Cárdenas 1650, sin cambios, leen esta carta? | **No.** 0,19 y 0,14; las barajadas llegan a 0,32 |
| 2 | ¿La tabla de la primera mitad lee la segunda? | **Sí, por poco.** 0,545; hacía falta 0,465 |

Detalle, predicciones selladas (commits 1d32fd2 y 25bd4ef) y límites en [el informe](informe_briceno_1645.md).

## Límites

- La prueba 2 pasa con poco margen y con una tabla automática de 28 signos. La tabla v2 se hizo con la carta entera: no queda texto
  apartado para probarla.
- Los lectores a ciegas son subagentes de Claude, no paleógrafos. El descifrado lo copió un solo lector.
- La copia de consenso, la de las pruebas, deja fuera 27 tramos donde los lectores escribieron distinto la l de lazo. La copia de edición
  (`resultados/transcripcion_v2_cifra_edicion.txt`) los recupera, pero no es una copia ciega.

## Cómo reproducirlo

Hace falta Python 3. Las fotos no van en el repositorio: se bajan de PARES (ficha 3939447) a `datos/raw/pares_3939447/NNN.jpg`; las
huellas están en `resultados/huellas_imagenes_pares_v1.csv`. La prueba 1 necesita también el repositorio
[cartas-cardenas-1650](https://github.com/coforfe/cartas-cardenas-1650).

```bash
python3 -I analisis/consenso_cifra.py .
python3 -I analisis/prueba_tablas_cardenas.py . ../cartas-cardenas-1650 comprobar
python3 -I analisis/prueba_mitades.py . comprobar
python3 -I analisis/tabla_v2.py .
python3 -I analisis/tabla_v3.py .
```

Vuelven a escribir los mismos archivos de `resultados/` con el mismo contenido; `resultados/SHA256SUMS` da sus huellas.

## Créditos y licencias

- **Fotos:** Ministerio de Cultura, Archivos Estatales, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3) (PARES). Se reutilizan
  citando la fuente.
- El **descifrado** es del secretario de la época; aquí solo se copia.
- Código: [MIT](LICENSE). Textos, tablas y resultados: [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
