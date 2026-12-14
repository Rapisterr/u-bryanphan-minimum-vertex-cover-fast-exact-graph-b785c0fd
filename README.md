# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Rapisterr/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Rapisterr/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of graphs with up to 40
vertices, computed as N minus a maximum independent set. The independent
set is found as a maximum clique in the complement graph with a bitmask
branch-and-bound: candidate sets are Python integers, greedy colouring
of the candidates gives the pruning bound, sparse graphs are relabelled
by increasing degree first, and isolated or universal vertices are
dropped before branching. Pure Python 3.13 standard library, no
dependencies.

## Run

In grading the program reads the only file in `/input` (`<id>.in`) and
writes the answers to `/output/<id>.out`, one integer per graph:

```sh
python3 -P -s main.py
```

For a local sample check, when `/input` has no file it reads the batch
from stdin and prints the answers instead:

```sh
python3 main.py < sample.txt
```

Input format: line 1 is T, the number of graphs. Each graph is a line
`N M` followed by M edge lines `u v` (vertices 0 to N-1, duplicate
edges count once). Output is one line per graph: the size of a minimum
vertex cover.
