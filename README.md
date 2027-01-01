# A sharper asymptotic for Benaoum's h-Fibonacci numbers in Mathar's recurrence conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We reprove Mathar's conjectured recurrence for n >= 3 (OEIS A165433, revision 17, third Formula, 14 November 2011) using the elimination in the 6 November 2026 Trureturing proof (lines 71–132) and the 28 November 2026 Claude Code proof credited by Open Math Agents to the agchua account (lines 10–88). For Benaoum's h-Fibonacci numbers with h=2, the same elimination gives a recurrence that keeps any rational second parameter fixed. For the original sequence a Gaussian integral recovers the correction 121/(192 sqrt(n)) displayed by Kotesovec and gives the next term 16561/(73728 n) with relative error O(n^(-3/2)). Using Barry's transform and weighted paths, we derive the two continued fractions and the Hankel product recorded in A165433.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25854493](https://doi.org/10.5281/zenodo.25854493)
- Concept DOI: [https://doi.org/10.5281/zenodo.25854492](https://doi.org/10.5281/zenodo.25854492)
- License: CC-BY-4.0
- Version: 5
- Mathesis record: [mathar-2011-a165433-recurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mathar-2011-a165433-recurrence?version=5)

## How to cite

Haobo Ma, Wenlin Zhang (2027). A sharper asymptotic for Benaoum's h-Fibonacci numbers in Mathar's recurrence conjecture. Mathesis, version 5. https://doi.org/10.5281/zenodo.25854493

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/03150b25ffad5ced1bebdca2efc8c05b484c1eca/D5/S1/Recurrence/MatharA165433.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/03150b25ffad5ced1bebdca2efc8c05b484c1eca/D5/S1/Recurrence/MatharA165433.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
