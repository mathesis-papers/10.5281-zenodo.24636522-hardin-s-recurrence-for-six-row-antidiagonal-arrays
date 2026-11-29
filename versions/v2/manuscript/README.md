# Hardin's recurrence for six-row antidiagonal arrays

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is in the TeX file. Run `python3 verify.py` to check the 729 coordinates of each transfer identity, the coefficient scaling and polynomial factorization, both boundary residuals, and the nonzero Hankel determinant modulo 101. The written proofs propagate the vector identities to all larger widths and propagate nonsingularity to every later Hankel block.

The pinned Lean declarations `HardinA233261Literal.result` and `HardinA233261Literal.counting_bridge` prove, respectively, the literal recurrence and the weighted count of its complementary-pair colorings. See the note for the linked source and the exact hypotheses.

Authors: Haobo Ma and Wenlin Zhang. License: CC BY 4.0.
