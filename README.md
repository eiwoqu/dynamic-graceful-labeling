# Dynamic graceful labeling of three extended paths

**Xuchen Zhang** · 22 December 2026 · [Read the full proof](PAPER.md)

If every leaf deletion must leave a gracefully labeled tree, how often must the surviving vertices change their relative order? This note gives an infinite family needing exactly two reorder steps, even when the deletion schedule and both endpoint labelings can be chosen freely. The permanent tree consists of three paths of length at least two joined at one endpoint. The three added tails have lengths

$$
C\ge40,\quad B\ge1860+18C,\quad A\ge3612+4(B+C+1).
$$

A reorder step may permute the entire surviving order. The note does not address arbitrary trees or settle the graceful tree conjecture.

## Replay

Use Python 3.12 with assertions enabled and the standard library. From this directory run

~~~sh
python3 -IB verify.py
python3 -IB verify_windows.py
~~~

The first script uses [three explicit path labelings](paths.json), in path order from the tip of the lower-index remaining arm to the tip of the other. It checks the full spectra at the batch boundaries. At each deletion it checks that the actual named leaf and its parent are opposite extremes, so only the maximum difference disappears. The initial tree has 16,722 edges. The replay deletes 16,716 leaves, changes order at two boundaries and returns to the same six-edge tripod.

The second script enumerates small labeled trees and tests the local arguments of Sections 4 and 5 by direct rank insertions. It reports 1,487 tripod bases after the center-rank filter, 3,893 tests of histories on the longer-arm bases and 347 high nonfolding continuations on the separate star tests. These are regression tests. The lower bound for all schedules is proved in the note.

## Authorship and scope

Xuchen Zhang directed the project and is responsible for the release. AI systems led derivation, code, checking and drafting. This work has not been peer reviewed or verified in a proof assistant. No claim of priority is made. Please report gaps with the relevant lemma and step in the repository issues.

[License](LICENSE.md) · Original text under CC BY 4.0 and original code under MIT.
