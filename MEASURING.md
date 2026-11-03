# How a number here was measured

Every timing in this repository, in the READMEs, in the `results.json` files and
on the published page, was produced the same way. This file states it once, so no
measurement restates it and a reader can tell what a number is evidence of.

## The protocol

**One core. Fastest of three runs. An otherwise quiet machine.**

The reference machine is a single core of a **12th Gen Intel Core i5-12450H at
2.2 GHz**. That is why the two columns can be compared at all: the hardware is
the same and only the language differs, Julia there and C++ here.

## Why the fastest run and not the mean

Wall clock is noisy in one direction only. Nothing makes a run finish sooner than
the work it does, and a great many things make it finish later: another process
waking, a page fault, a migration between cores, a clock that has stepped down.
So a slow run does not measure the code, it measures what else the machine was
doing, and averaging it in carries that into the published figure. The minimum
over the runs is the closest available estimate of the work itself.

Three runs is a floor, not a ceiling. It is enough to notice that a value is
unstable, which is the thing worth noticing; where the spread between runs is
larger than the difference being argued about, the difference is not reported.

## The thermal caveat

This chassis varies by about **13% run to run from thermal throttling alone**,
before any other load is on the machine. Two timings inside that band are not
distinguishable, and **must not be reported as a ratio**. A speed-up of 1.1x
measured here is not a speed-up, it is the fan.

Ratios are quoted in this repository only where the two ends are far enough apart
that the band cannot account for them, which is why the ones that appear are
**about 30x**, **73x** and **126x** rather than 1.2x. Each of the three is a
published pair rather than a remembered figure: the orbit quotient refuting six
products on ⟨2,2,2⟩
([`methods/bilinear_rank/orbit_reduction/what-the-quotient-costs.md`](methods/bilinear_rank/orbit_reduction/what-the-quotient-costs.md)),
what ordering the terms is worth to a solver, and what one solver is worth
against another on GF(16) at nine
([`methods/satisfiability/results.json`](methods/satisfiability/results.json)).

**A ratio whose smaller end is under a millisecond is quoted as an order of
magnitude and not to two digits.** The band above is a percentage of the run, so
it shrinks with it, but the floor under a wall clock does not: process start,
the first page faults and reading the file are the same absolute cost whether
the search then takes a millisecond or a minute, and at the bottom of the range
they are most of what was timed. The searches got fast enough on 2026-08-23 for
that to start mattering (the descent's first two steps are now 0.9 ms to 23.8 ms
across the four polynomial fixtures), so where a denominator is that small the
claim is written as the order of magnitude it is evidence of. `36 to 189 times`
became `one to two orders of magnitude` for exactly this reason, after a hand run
moved one fixture's ratio from 189 to 85 without anything changing in the code.

## Defaults a published number depends on

Every number here was produced with these in force. A run that changes one is
measuring a different thing, so **the changed flag belongs beside the number**.

| Flag | Default | Set by |
|---|---|---|
| `--threads` | 1 | `infrastructure/run_limits/parallel.h` |
| `--max-memory` | an eighth of the machine, 2 GiB here | `infrastructure/run_limits/memory_budget.h`, `infrastructure/run_limits/machine.h` |
| `--node-limit` | 5 000 000 | `search_node_limit` in `tunables.conf` |
| `--timeout` | 300 s | `sat_timeout_seconds` in `tunables.conf` |

More threads change the wall clock, and on a **satisfiable** question also a
count, which this file used to deny: a refutation visits the same nodes at any
thread count, a witness stops early and the workers already running spend against
the same budget, so a tight `--node-limit` can turn exit 0 into exit 3. Measured,
with the consequence and what to do about it:
[`methods/bilinear_rank/exhaustive/what-threads-change.md`](methods/bilinear_rank/exhaustive/what-threads-change.md).

The heuristic is unaffected and adopts the same candidates in the same order.

**A published node count above 5 000 000 means a non-default `--node-limit` was
used, and the row records the flag.** The GF(16) row of
`methods/satisfiability/results.json` has 105 600 301 exhaustive nodes at `--node-limit
200000000`, which `evidence/reproduce/measure.py` reads back out of `exhaustive_command`
rather than rebuilding. That search costs 4.1 minutes of one core, so the default
run carries the count, `--slow` re-derives it, and a SKIPPED line prices it.

## What is reproducible, and what is not

**Counts are.** Ranks, node counts, nonzero counts, the verdicts of both
searches: these are facts about the problem, computed in exact arithmetic, and
they come out the same on any machine. They are asserted by the test suite, CI
reruns them on every push, and `Containerfile` builds an image for reproducing
them somewhere else.

**Timings are not.** No timing is asserted anywhere, no test fails on one, and CI
does not check one. A CI runner is a shared virtual machine with an unknown
neighbour, and a container adds nothing to that; either would turn a real
regression and a noisy afternoon into the same red tick. Timings are measured by
hand, on the reference machine, under this protocol, and are quoted as evidence
of an order of magnitude rather than of a digit.

**That line is structural and not a convention to remember.** The two binaries
whose whole output is timings (`measure-leaf`, which moves
`device_launch_floor`, and `price-canonical-route`, which moves `CanonicalPrices`
and with it whether `--route canonical` pays) are built outside their strand's
`commands/`. Neither is a tool, in [`OPTIONS.md`](OPTIONS.md), or offered by the
console; each ships beside the constant it decides, because a constant nobody can
re-measure is a constant nobody can move.

## A number taken on the card

None of the protocol above transfers to a CUDA kernel unexamined: the baseline
has to be the path the kernel would replace *as it ships today*, a host figure
has to be quoted at one core and at twelve, the first launch is discarded, the
`Containerfile` cannot reproduce any of it, and the survivor sets are compared
against the CPU's before a single second is reported. Five rules, one per way
this goes wrong, in
[`infrastructure/gpu_leaf/measuring-on-the-card.md`](infrastructure/gpu_leaf/measuring-on-the-card.md).

## One run at a time

Two measurements sharing a machine measure each other. Nothing else may be
running: not a second fixture, not a browser, not a build. `ctest -j2` is for
checking that the suite passes, never for timing anything inside it.

## Deviations

A departure from this protocol is written beside the number it touches, never
left silent. Two are on record, both above:

- A published node count over 5 000 000 means a non-default `--node-limit`, and its
  row carries the flag: the GF(16) row of `methods/satisfiability/results.json`.
- A ratio quoted as `36 to 189 times` became `one to two orders of magnitude`
  after a hand run moved one fixture's ratio from 189 to 85 with no change in the
  code.
