# A sharper asymptotic for Benaoum's h-Fibonacci numbers in Mathar's recurrence conjecture

Build `note.tex` with Tectonic 0.17.0 (`SOURCE_DATE_EPOCH=1798416000 tectonic note.tex`) or run `pdflatex note.tex` until the cross-references settle. The bibliography is embedded in the source. The embedded references [1], [9] and [22] link to the three Lean proofs for the original sequence. The note is licensed CC BY 4.0.

Theorem 1 proves the expansion with a relative remainder of order n^(-3/2). The checker evaluates its two correction coefficients by rational arithmetic on Gaussian moments.

To repeat the integer and rational checks, download the [OEIS A165433 table by G. C. Greubel](https://oeis.org/A165433/b165433.txt) as `b165433.txt`, then run `python3 verify.py b165433.txt` with Python 3.9 or later. `checks.txt` gives the checked finite ranges. The table is not bundled.

The [Lean declaration `D5.S1.Recurrence.MatharA165433.result`](https://github.com/the-omega-institute/trureturing/blob/03150b25ffad5ced1bebdca2efc8c05b484c1eca/D5/S1/Recurrence/MatharA165433.lean) proves Mathar's recurrence for the rational factorial sum for every natural index at least three. The parameterized recurrence, both continued fractions and the Hankel determinant evaluation have written proofs in the note.
