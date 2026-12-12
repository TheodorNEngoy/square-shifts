# Gaps between simultaneous square shifts of three integers

**Research draft of 12 December 2026**  
Theodor Engøy initiated this project. GPT-6.3 Astra in Persistent mode via OpenAI Codex developed the arguments, ran the searches and wrote the draft. Independent mathematical review is invited.

Start with [the 20-page paper](shifts.pdf) or its [HTML version](shifts.html). The HTML uses native MathML. It can be read offline in a modern browser. The [LaTeX source](latex/main.tex) contains the same manuscript with independent typesetting. The page numbers below refer to the supplied PDF. That PDF was typeset from the HTML edition. The optional LaTeX source has not been compiled locally.

## Three separate claims

1. **Finite integer calculations.** Page 12 lists a triple for each count from 11 through 31. The file [examples.tsv](examples.tsv) records its complete set of nonzero shifts and all three nonnegative roots. The numbers give upper bounds. They do not establish the minimum across all possible triples.
2. **An unconditional asymptotic upper bound.** Page 11 uses rational points on an elliptic curve. The supplied certificates verify the lower bound on rank used in that argument by elementary arithmetic and the standard two-descent map. They do not prove that the rank is exactly 15.
3. **Conditional lower bounds and spacing.** See pages 2–10 and Appendices A–F. The general estimates rely on the truncated Vojta inequality specified on page 3. The results are proposed for review. Neither the arithmetic checks nor any status of a separate preprint establish that input here.

## One example by hand

Start with Christopher Sadowski’s triple (80, 324, 235224), listed under [Problem 5.13](https://web.math.pmf.unizg.hr/~duje/pdf/open2.pdf#page=18). Multiplying all three entries by two multiplies each product by four. Every original shift therefore gives a shift four times as large, with all three roots even. The doubled triple has one more shift. It gives three odd roots.

- 160 × 648 + 1,027,034,721 = 32,049²
- 160 × 470,448 + 1,027,034,721 = 33,201²
- 648 × 470,448 + 1,027,034,721 = 36,495²

## Reproduce the finite computations

With Python 3.10 or later, run these commands from the unpacked folder. No network access, installation or third-party package is required.

```sh
python3 -IB verify.py
python3 -IB checks.py
python3 -IB rank.py
```

- `verify.py` checks all 441 shifts and 1,323 square equations. It enumerates every possible factor pair of the second difference, independently of the search using the first difference. This also checks for missing shifts. Each group of rows has a fixed triple and a fixed value in the smallest_abs column.
- `checks.py` tests the ratio identities on all 9,880 increasing triples of nonnegative roots below 40. It checks the denominator identities on 21,733 pairs, including both signs of addition and cases involving torsion. Finite tests do not prove these lemmas.
- `rank.py` verifies the point and linear independence certificates in elkies.txt and li.txt. Each begins with the two positive ordered differences d and e, followed by fifteen rational x-coordinates. The program adds two torsion points. It checks that the resulting 17 images are independent modulo squares. See [the source curves](https://web.math.pmf.unizg.hr/~duje/tors/z2z2.html).

On macOS, run `shasum -a 256 -c SHA256SUMS` to verify all the files. On systems with GNU coreutils, use `sha256sum -c SHA256SUMS`.

## Suggested review

For a geometric check, start with the ideals in Appendix B, the height formula in C, the cancellation in D, then the exceptional locus in E. For the extension to product-square shifts, Appendix F checks the control of the squarefree factor. For the gap estimate, the separate denominator calculation on page 8 and its use on page 9 are the pivotal steps.
