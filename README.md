# Erdős problem #815 — C8 in degree-3-critical graphs, small n exact

Finite partial result only. This does not solve Erdős problem #815 and is
not prize-eligible: the even-k restriction remains open.

## Problem
A degree-3-critical graph has n vertices, 2n-2 edges, and every proper
induced subgraph has minimum degree at most 2. Erdős–Faudree–Gyárfás–Schelp
asked whether, for fixed k>=3 and large n, such a graph must contain C_k.
They proved k=3,4,5; Narins–Pokrovskiy–Szabó (arXiv:1408.5289, Combinatorica
2017) proved C_6 is forced for n>=6 and disproved the general conjecture
with arbitrarily large examples containing no C_23. The even-k restriction
remains open; C_8 is the next even case. Di Braccio–Katsamaktsis–Ma–
Malekshahian–Zhao (Combinatorica 2026, arXiv:2504.11656) resolved related
distinct-cycle-length questions; declared here, it does not settle C_8.

## Claim (exact finite computation)
- There is no C_8-free degree-3-critical graph on 8 vertices, and none on
  9 vertices. (For n<8 this is trivial.) So any C_8-free example, if one
  exists at all, has at least 10 vertices.
- n=10 was attempted with the same encoding for 300 s and remained
  UNKNOWN; no claim is made for n>=10.
- A witness degree-3-critical graph on 10 vertices (the NPS G(T)
  construction) is in data/table.json: it contains 28 distinct 8-cycles
  and no 10-cycle (cycle counts verified independently).

## Method
CP-SAT (OR-Tools) feasibility model code/solve815.py: edge variables,
exactly 2n-2 edges, minimum degree >=3, degree-ordering symmetry breaking
(valid by relabelling), criticality encoded for every proper subset U
(some vertex of U has degree at most 2 inside U, via auxiliary binaries),
and for every 8-cycle the sum of its edge variables is at most 7.
INFEASIBLE for n=8 and n=9 is solver-trusted (declared trust boundary).

## Verification (adversarial second implementation)
- code/brute815.c enumerates all C(28,14) graphs on 8 vertices in C,
  counts degree-3-critical ones and C_8-free critical ones; it agrees
  that the latter count is 0 (see logs/verify.log).
- code/verify815.py (pure Python) checks the n=10 witness from scratch:
  edge count, minimum degree, every proper induced subgraph, and all
  cycle counts; negative controls (tampered edge, tampered C_8 count)
  are rejected.
- Clean-copy test: see logs/clean_copy.log.

## Novelty checks (2026-12-26)
OEIS description/value searches (no sequence located for this finite
function, hence no b-file/Links match to check), Zenodo/DataCite by
problem number (no record located), Erdős Problem a Day (no submission
for #815 located), December 2026 claims (none located for #815; the 2026
Di Braccio et al. paper above is declared). Negative searches are not a
priority proof.

## Reviewer note (2026-12-27)
The Erdős Problem a Day review (submission zn4357) VERIFIED the n=8,9
result above and reported an extension by nauty geng enumeration:
every degree-3-critical graph on up to 12 vertices contains an
8-cycle, so any C_8-free example needs at least 13 vertices. That
extension is cited to the reviewer here; it has not been
independently reproduced in this repository, whose own claim
remains n<=9 (n=10 undecided in our run).
