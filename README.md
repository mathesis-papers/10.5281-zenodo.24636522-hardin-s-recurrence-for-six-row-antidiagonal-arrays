# Hardin's recurrence for six-row antidiagonal arrays

**Authors:** Haobo Ma, Wenlin Zhang

We sharpen R. H. Hardin's ten-lag recurrence for widths n > 16 (OEIS A233261, revision 8, Formula). A direct column transfer recovers the recurrence and shows that it fails at width 16 and that no homogeneous constant-coefficient recurrence of smaller order holds even on a tail. The same calculation gives sharp onset and minimal eventual order for Hardin's related nine-lag recurrence for three colors.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24636523](https://doi.org/10.5281/zenodo.24636523)
- Concept DOI: [https://doi.org/10.5281/zenodo.24636522](https://doi.org/10.5281/zenodo.24636522)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin233261-antidiagonal-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin233261-antidiagonal-recurrence?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin's recurrence for six-row antidiagonal arrays. Mathesis, version 2. https://doi.org/10.5281/zenodo.24636523

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA233261Literal.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA233261Literal.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA233261Literal.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Combinatorics/TraceAvoidingArrays/Recurrence/HardinA233261Literal.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
