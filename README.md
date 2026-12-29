# Philip IV's cipher to Antonio Briceño, 1645

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas#carta-1645).**

> **Status: key rebuilt from the period decipherment and tested on half of the letter that was not used to build it (narrowly).** The
> letter already had its decipherment; what is new is the table and how the system works. It still needs review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What we know](#what-we-know) · [The key](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it) · [Credits](#credits-and-licences)

## Executive summary

*Last updated: 29 December 2026.*

On 31 December 1645 Philip IV wrote from Madrid to Antonio Briceño Ronquillo, secretary of the Spanish embassy in Rome. He was sending a
paper taken from a French minister captured in Flanders, so that Briceño could show Pope Innocent X that France did not want peace. The
sensitive part is in cipher. The same unit of the Archivo Histórico de la Nobleza (OSUNA,CT.7,D.17) holds the cipher, its period
decipherment and the French paper, all published openly in PARES.

We have looked for earlier readings of this table and found none, without exhausting the search. The decipherment is from the period; we
only rebuilt the table.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to this text, almost four centuries old.

### What we know

- **What it says** (period decipherment): from the French minister's paper "the points that seemed convenient have been extracted, which
  may give most suspicion and distrust in the affairs of His Holiness and of the Venetians"; the king sends it so that Briceño may make the
  Pope understand "the intention of the French and how they refuse peace, while I desire it so earnestly", and asks him to confirm receipt.
- **The key reads the whole cipher:** with table v3 every sign has a value, and 119 of the 122 words of the decipherment come out whole. This
  is editing, not a test: the table was made with the whole letter.
- **It belongs to the same family as the tables of Cárdenas (London, 1650), but it is not the same one:** Cárdenas's tables do not read
  this letter (test 1).

### What we do not know

- Why three words fail. They look like slips of the pen (inferred): 47 ("ni") where *desconfianza* needs 37 ("fi"), "y" where *remitiros*
  needs "yi" ("mi"), and *dice* where the decipherment has *dizen*.
- Whether the last sign of line 12 is "ol", as *intención* needs: it is the most likely reading, but not certain.
- Whether this table was used in other letters to Rome in those years.

<!-- clave -->
<!-- contexto -->
## Historical context and people

**Why it was written.** In 1645 Spain and France had been at war for ten years, and a general peace was being negotiated at Münster with the pope as mediator. Innocent X had been elected the year before. The king writes to his man in Rome with a weapon of propaganda: the points of the French paper most likely to worry the pope and Venice.

**What was worrying them.** Winning over the pope. Briceño was to let His Holiness understand, “on suitable occasions”, the intention of the French and how they refused peace, “while I desire it so earnestly”, says the king. And to confirm that the dispatch had arrived.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_(Vel%C3%A1zquez).jpg"><img src="docs/img/retratos/1629_felipe_iv.jpg" width="110" alt="Portrait of Philip IV"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_IV_of_Spain">Philip IV</a></b><br>writer</sub></td>
</tr>
</table>

- *Writer:* **[Philip IV](https://en.wikipedia.org/wiki/Philip_IV_of_Spain)**, from Madrid (“Yo el Rey”).
- *Recipient:* don **Antonio Briceño Ronquillo**, of the Council of Castile, who handled the king's business in Rome (from the letter).
- *Mentioned:* Pope **[Innocent X](https://en.wikipedia.org/wiki/Pope_Innocent_X)** (“His Holiness”, “His Beatitude”); a French minister taken prisoner in Flanders (NOT VERIFIED who); the Venetians.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip IV:** Diego Velázquez, 1644; Frick Collection. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Retrato_de_Felipe_IV_en_Fraga_durante_la_Guerra_de_Catalu%C3%B1a_%28Vel%C3%A1zquez%29.jpg)

</details>

<!-- /contexto -->

## The key and the cipher system

Table v3, written by hand in `analisis/tabla_v3.py` from the whole letter and its decipherment (inferred from this letter). Each sign with
its value and count is in `resultados/tabla_v3.tsv`:

| Type | How it is read | Examples |
|:---:|:---|:---|
| Consonant + vowel syllable | The consonant changes and the vowel stays: v→c, x→l, y→m, l→d; s stays | vo = "co", xa = "la", ya = "ma"; la, le, li, lo = "da", "de", "di", "do" |
| Another sign for "de" | The one used most in the letter for that syllable | me = "de" |
| Vowel + l | Read as vowel + n | al = "an", el = "en", ol = "on" (probable), ul = "un" |
| Vowel + t | Read backwards, with r | at = "ra", et = "re", it = "ri", ot = "ro" |
| Numbers in rows of five | Each row is a consonant with a, e, i, o, u | 30-34 b, 35-39 f, 40-44 g, 45-49 n, 50-54 p, 55-59 t (53 = "po", 58 = "to") |
| Low numbers and single letters | One letter | 2 = a, 8 = s, 11 = e, 18 = n, 20 = p, 22 = r, 26 = i; a = f, g = d, h = l, m = o, n = i, x = u, y = z |
| Nomenclator | A word or a piece of one | 60 = "que", mul = "ministro", f- (crossed f) = "hecho" |
| No sound | The crossed oval (θ) separates sentences; written above another sign, it seems to cancel it (inferred, two cases) | θ at the start, after *paz*, after *Santidad* and at the end; above the hook and the 29 in line 16 |

The secretary **does not abbreviate**, although our first version said so: the missing syllables (*saca-do*, *pareci-do*) are in the letter, and
our copy had lost them. [Cyphersolver](https://github.com/dbourdeau/cyphersolver/issues/4892) saw it.
<!-- /clave -->

<!-- cambios -->
## Recent changes and conclusions

### The key, corrected with Cyphersolver's help · 29 December 2026

![The four places Cyphersolver asked us to look at, enlarged](docs/img/cuatro_signos.png)

*The four doubtful places in the photograph. Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3) (PARES); cropped and
enlarged.*

- **A mistake of ours.** We said that the secretary skipped syllables. He does not: our consensus copy had lost 27 stretches where the two
  readers wrote the looped l differently. [Cyphersolver](https://github.com/dbourdeau/cyphersolver/issues/4892) saw it, and now holds the letter in its
  collection ([`briceno1645`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/briceno1645)).
- **Three new values, theirs:** le = "de", li = "di", lo = "do", in the same row as la = "da". So is 20 = "p" (*prisionero*), which we had copied
  as "ro".
- **The match with the decipherment rises from 0.941 to 0.972,** the same figure Cyphersolver gets with reader A's copy.
- **The four signs they asked about, in the photograph:**
  - line 5: it is 47, not 37. *Desconfianza* comes out as "desconnianza", so it looks like a slip by the secretary;
  - line 9: there is a "y" alone, not "yi". The i of *remitiros* is missing;
  - line 12: probably "ol", which gives *intención*;
  - line 17: no sign is missing. The mistake was in our copy of the decipherment: it does not say "se os dijeren el" but *se os dizen en el*
    ("that you are told in it", in this dispatch). The long letter is this hand's z, the same as in *hizo* and *Paz*.
- **mul = "ministro",** without the "un", which is written before it.
- **Now 119 of the 122 words come out whole.** This is not a test: the table was corrected with the whole letter. Tests 1 and 2 do not change.

### Briceño's key, rebuilt and tested · 29 December 2026

![Lines of numbers and syllables with one stretch boxed in red](docs/img/cifra_principio.jpg)

*Beginning of the cipher. The box marks "pal / h 60 se x- 2 h xo el 53", read* pa-pe-l que se h-a-l-lo en po*: "[of a] paper found in
the po[wer of a French minister]". Photo: Ministerio de Cultura, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3) (PARES); cropped,
enlarged, with the box added.*

- Two readers copied the cipher blind (329 and 357 signs). They differ only in how they write the looped l.
- Cárdenas's two tables, unchanged, do not read this letter: it is another table of the same family.
- A table drawn only from the first half reads the second half better than 1,000 shuffled tables (0.545 against 0.365): it passes the
  test, narrowly.
- With the whole letter, table v2 reads all of the cipher.

## All tests in order

| Test | Question | Result |
|:---:|:---|:---|
| 1 | Do the 1650 Cárdenas tables, unchanged, read this letter? | **No.** 0.19 and 0.14; shuffled tables reach 0.32 |
| 2 | Does the table from the first half read the second? | **Yes, narrowly.** 0.545; 0.465 was needed |

Details, sealed predictions (commits 1d32fd2 and 25bd4ef) and limits are in [the report](informe_briceno_1645.md) (in Spanish).

## Limits

- Test 2 passes by a small margin and with an automatic table of 28 signs. Table v2 was made with the whole letter: there is no
  held-out text left to test it.
- The blind readers are Claude subagents, not palaeographers. The decipherment was copied by a single reader.
- The consensus copy, the one used in the tests, leaves out 27 stretches where the readers wrote the looped l differently. The edition copy
  (`resultados/transcripcion_v2_cifra_edicion.txt`) recovers them, but it is not a blind copy.

## How to reproduce it

You need Python 3. The photographs are not in the repository: download them from PARES (record 3939447) to
`datos/raw/pares_3939447/NNN.jpg`; their hashes are in `resultados/huellas_imagenes_pares_v1.csv`. Test 1 also needs the
[cartas-cardenas-1650](https://github.com/coforfe/cartas-cardenas-1650) repository.

```bash
python3 -I analisis/consenso_cifra.py .
python3 -I analisis/prueba_tablas_cardenas.py . ../cartas-cardenas-1650 comprobar
python3 -I analisis/prueba_mitades.py . comprobar
python3 -I analisis/tabla_v2.py .
python3 -I analisis/tabla_v3.py .
```

They rewrite the same files in `resultados/` with the same content; `resultados/SHA256SUMS` gives their hashes.

## Credits and licences

- **Photographs:** Ministerio de Cultura, Archivos Estatales, Archivo Histórico de la Nobleza, OSUNA,CT.7,D.17(1-3) (PARES). Reused with
  attribution.
- The **decipherment** is by the period secretary; here it is only copied.
- Code: [MIT](LICENSE). Texts, tables and results: [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
