# Erdős 839 — 2026-12-27

Selected after screening the finite board (including 364 with announced proof and 488 marked closed in attempts), teorth/erdosproblems and the daily problem. For strictly increasing positive integers with no term a sum of at least two consecutive terms, must limsup a_n/n be infinite? Must sum_{a<x} 1/a be o(log x)? The second implies the first by partial summation. See https://erdosproblemaday.com/day/839-consecutive-sums-reciprocal-growth-both-directions-refereed and https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/839.lean

Yu doi:10.5281/zenodo.25100983, Lores via the linked review (0.6323481279), DotCSV near-logarithmic example. A polynomial saving in log x is ruled out. Pair counting alone gives only 2/3. Next test monotone functions on windows of forbidden sums, then investigate the obstruction to density zero.

## Outcome

The two original questions remain open. See README.md for the finite-to-infinite transfer, with arbitrary prescribed cutoffs and limsup factor 1/10. The argument uses the prefix correction idea from https://erdosproblemaday.com/submission/7beev2. A separate Codex reviewer rejected an intermediate argument that a band optimum controlled interior cutoffs. The final proof selects a different finite maximizer for each selected endpoint and averages shifted bands. No matching general transfer found in searches of recent work. Priority is uncertain.

## Experiments and obstacles

Run python check.py for the exact splice tests (3,069 subset/prefix pairs, four successive stages, multi-cell example). These exercise the construction only.

Earlier exploratory LP scripts are preserved under work/ in the local project. From the project root, install scipy into work/lib and put it on PYTHONPATH. Commands and approximate objectives below are numerical evidence only. No rounded dual was used as a certificate.

- python work/search.py 9 4 gave 0.640704 for monotone window functions.
- python work/metric.py 12 8 4 gave 0.641026 for subadditive charges.
- python work/joint.py 8 12 4 gave 0.634583 using joint words of holes and forbidden sums. The gap model (python work/gap.py 12 9 4 5) gave 0.635599.
- python work/bound.py 5 2 4 15 gave 0.6875 for ordinary density.

None improved the comparative bounds. Fixed local statistics do not exploit the simultaneous overlap of arbitrarily many block lengths. The transfer removes nesting, but gives no decay for F. Next test finite maximizers on square-root bands, tracking simultaneous intersections of the sum sets rather than separate marginal distributions.
