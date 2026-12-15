# Directed s–t reachability · 2026-12-15

**Long-term goal.** Find a single algorithm deciding directed reachability in polynomial time and \(O(n^{1-\varepsilon})\) work bits for some constant \(0<\varepsilon<1\), simultaneously on every input.

**Latest assignment: collect and study the named literature and important references.** See [Where directed reachability spends its space](report/2026-12-15-01-reachability.pdf) ([source](report/2026-12-15-01-reachability.tex)) and [source notes](LITERATURE.md). The archive contains 24 PDFs including versions and secondary sources, nine TeX archives and the withdrawal notice for Asadi–Cleve. Savitch's original full text remains unavailable; BBRS was read in the authors' 1992 report. No solution to the long-term problem is claimed.

**Supervisor's working hypothesis:** catalytic sharing of occupied cells may be essential to escape pebbling-style limitations. NNJAG already captures surprisingly powerful algorithms, even uniform undirected logspace reachability (Doron et al., footnote 1; Lu et al., §4.2). Track both the algebra that lets live values share storage and the graph access that escapes a legal pebble simulation. The necessity of catalytic techniques is unproved.

## Working model

Given a directed graph on \(n\ge1\) labeled vertices and two vertices \(s,t\), output whether a directed path leads from \(s\) to \(t\). Allow length zero. No sparsity, acyclicity or degree promise. A reachable pair admits a simple witness of length at most \(n-1\).

Provisionally use uniform deterministic, exact computation, a read-only adjacency matrix, one output bit and ordinary binary work tapes. These choices give a concrete baseline for comparison; the supervisor did not specify representation or randomness. Standard explicit edge lists and adjacency matrices can simulate individual adjacency queries by polynomial-time scans with logarithmic counters. Measure space in vertices' parameter \(n\), not input length. Include stacks, addresses, counters, stored intermediate data and any simulated auxiliary tapes. No external writable storage or advice assumed.

## What distinguishes the target

The polynomial-time benchmark \(n/2^{\Theta(\sqrt{\log_2 n})}\) equals \(n^{1-\Theta(1/\sqrt{\log_2 n})}\). Its exponent saving tends to zero. A fixed saving requires a denominator at least \(2^{\varepsilon\log_2 n}\).

For catalytic algorithms record clean bits \(S\) and catalyst bits \(C\). If the algorithm works for every initial catalyst and restores it, an ordinary simulation can supply a zero-filled tape, paying for all \(C\) bits. Thus a direct simulation with \(S=O(\log n)\) and the benchmark-sized catalyst still lacks the fixed saving. This says nothing about a more efficient simulation.

## Review results · 2026-12-15

- Reconstructed the BBRS and deterministic Chmel et al. bounds. At distance \(D=2^r\) with \(C\) blocks, full schedules cost \((2C)^r\) and \((4C)^r\) base calls respectively. Reusing the buffers removes a depth factor from vector storage, not the midpoint loop. See report §§1, 3–4 including the width and weighted-count corrections.
- Proved sufficient using a standard expander gap: a polynomial-time threshold test at **one** distance \(2^{\lfloor a\log n\rfloor}\), for fixed \(0<a<1\), in \(O(n^{1-b})\) bits for fixed \(0<b<1\). Enumeration of landmark seeds and ordinary search on the implicit graph add only \(O(n^{1-a}\log n)\) bits.
- Imported EPA Theorem 3.1 excludes our target on NNJAGs. Its hard distribution is easy with arbitrary adjacency queries (report §2). It does not give the tight square-root-log saving in the entire near-linear regime.
- Tree evaluation: read-once and thrifty restrictions do not survive Cook–Mertz interpolation. Henzinger–Pyne–Ragavan v3 gives a polynomial-time catalytic result. Asadi–Cleve v1 was **withdrawn**; see the degree counterexample in §5.

## Outstanding obligations

A solution needs correctness in both directions, a uniform implementation and worst-case bounds on total work bits and time for the same parameter choice. No construction here removes the repeated enumeration cost. See the [literature record](LITERATURE.md) for remaining source checks.

## Possible next investigation (unassigned)

Can an encoding avoid repeating all midpoint classes by returning just a threshold bit? A matching-vector decoder for a unique pair of labels does not automatically decode the sum over many middle vertices. Specify which responses must compose and how to compute them without materializing the full frontier.
