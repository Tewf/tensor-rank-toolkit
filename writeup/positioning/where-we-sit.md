# Where the rank strand actually sits, and the question left open to it

Not in the flip graph, which is a reimplementation. In the other half:
**flip graphs only ever produce upper bounds.** No walk proves a lower bound, and
the exact search here with its automorphism quotient does; `F2 5x5 = 13` is a
proof, not a scheme. That asymmetry is the honest position.

There is also one open question the authors name themselves. `[chen2025]`
closes by asking for polynomial multiplication over **`Z₃`, `Z₅`, `Z₇`**, and
names the obstacle: over a field bigger than `Z₂` a constant moves freely between
the three factors of a rank-one tensor, so the walk wanders a space it should be
quotienting, and "it is unclear what is the best way of doing this". That freedom
is a group action. This repository already computes orbits under the
[RP-automorphism group](../../methods/bilinear_rank/orbit_reduction/),
and its fixtures are already `GF(3)` and `GF(5)`.

**That is the only place the rank strand has a contribution available, and it is
a question asked in print rather than one anybody has answered.**

### Three measurements against it

The walk now compares factor *directions* rather than spellings, which is the
scalar quotient `[chen2025]` asks for, and over GF(2) it changes nothing because
the only nonzero scalar is 1. On GF(3) every answer is negative:

| `f3_3x6`, naive 18, rank 10 | answer | record |
|---|---|---|
| flip graph with the quotient, 8 seeds x 20 000 flips | 12 | the `f3_3x6 from naive` walk row of [`flip_graph/results.json`](../../methods/bilinear_rank/flip_graph/results.json), re-derived by CI |
| `minimise-rank`, three steps | **10** in 2.69 s | [`greedy_heuristic/results.json`](../../methods/bilinear_rank/greedy_heuristic/results.json) |
| `decide-rank-by-sat --target 9 --break-symmetry --timeout 300` | no answer at the cap, and none without the flag either | measured 2026-09-05, kissat, one core; `decide-rank` refutes 9 in 3.93 s |

So the quotient makes the walk *work* over GF(p) and does not make it
competitive there, and the same scaling quotient inside the SAT encoding, which
is sound on the GF(3) fixtures
([`two-defaults-that-were-wrong.md`](../../methods/satisfiability/choices/two-defaults-that-were-wrong.md)),
does not turn a question the exhaustive route settles in seconds into one a
solver can. That is a real answer to the open question and not the hoped-for
one: the scalar freedom was not the only thing holding the walk back. Worth
having before building on it.
