# Four positive integers, eighteen squares

[One-page proof](positive.pdf) · [Interactive arithmetic](index.html) · [TeX source](positive.tex)

Krzysztof Wojewoda answered [Problem 5.14](https://dujella.github.io/pdf/open2.pdf#page=18) with a set containing a negative number. The [addendum to §5.4.2](https://dujella.github.io/diophell-errata.html) of Andrej Dujella's *Diophantine m-tuples and Elliptic Curves* asks whether all four entries can be positive. This example answers that question. Priority has not been established.

Choose any two different numbers from **119164, 1026256, 21437500, 132137500**. Multiply them. Adding **1323465775625**, **23894842160000** or **65800285040000** always gives a square. For example, 119164 × 1026256 + 1323465775625 = 1202397².

The table gives the positive roots, with the three additions in that order.

| Multiplication | First | Second | Third |
|---|---:|---:|---:|
| 119164 × 1026256 | 1202397 | 4900728 | 8119272 |
| 119164 × 21437500 | 1969275 | 5142900 | 8267700 |
| 119164 × 132137500 | 4131525 | 6296100 | 9030300 |
| 1026256 × 21437500 | 4829475 | 6774600 | 9370200 |
| 1026256 × 132137500 | 11701725 | 12629400 | 14191800 |
| 21437500 × 132137500 | 53235525 | 53447100 | 53837700 |

## Reproduction

No program is needed for the existence proof. To run both optional checks, use Python 3.8 or later with its standard library.

    python3 verify.py
    python3 find.py

[verify.py](verify.py) squares all 18 roots. It also proves by finite enumeration that these three shifts are the only integers that work for this particular quadruple. Write its members in increasing order as a, b, c and d. If x² = ab + n and y² = ac + n with x, y nonnegative, then

    (y − x)(y + x) = a(c − b) = 2432285480016
                    = 2^4 × 3^3 × 7^3 × 19 × 29 × 31^3.

The two factors have the same parity, so both are even. Dividing each by two leaves 384 unordered positive factor pairs. Each gives one candidate n. This includes negative n and allows x = 0. Testing all six products leaves exactly the three displayed values.

A related check also excludes a fifth distinct nonzero integer for this fixed set with any two of the displayed shifts. For two shifts u < v, a putative extra entry e would give y² − x² = v − u and e = (x² − u)/a. The same factor-pair method tries every candidate. This leaves the general quintuple problem open.

## Reconstructing the example

[find.py](find.py) takes only two gaps D = 85215 and F = 243423 and a denominator bound of 31. It rediscovers the four numbers and the shifts. These gaps came from a larger exploratory search.

1. Collect positive fractions x = X/k in lowest terms with k ≤ 31 such that x² + D and x² + F are rational squares. Factor (Y − X)(Y + X) = Dk² and test X² + Fk². There are seven such fractions.
2. For six distinct squared fractions in order, pair smallest with largest, second with second largest, and the two middle values. For each pair (v,w) form (v + w, vw). If these three points lie on a line of slope U, then (v − U)(w − U) has the same value for all three pairs. This is the relation ab·cd = ac·bd = ad·bc.
3. Call the three translated pairs (h,H), (r,R), (s,S). Try both orientations for the last pair. If h, r, s are the products ab, ac, ad, then a² = hr/S. When this gives a positive rational square, recover a and then b, c, d by division. The product identities give the remaining edges.
4. Here U = 44969/9. Multiplying the entries and roots by 16275, and the shifts U, U + D, U + F by 16275², clears the denominators.

This reconstruction only looks for examples with distinct products in this specific search range. The result makes no assertion about minimality, the largest possible number of shifts for other quadruples, or infinitely many inequivalent examples.

## Credit

Theodor Engøy initiated the project. GPT-6.3 Astra in Persistent mode via OpenAI Codex designed and ran the search, checked the arithmetic and drafted the materials. Independent review is welcome. 13 December 2026.
