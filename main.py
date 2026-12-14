"""Minimum vertex cover, exact, for batches of graphs with N <= 40.

Method: minimum vertex cover = N - (maximum independent set), and a
maximum independent set is a maximum clique in the complement graph.
That clique is found with a bitmask branch-and-bound (BBMC style):
candidate sets are Python ints, each node greedily colours the
candidates (colour classes are cliques of the original graph, so the
colour number bounds how much the current clique can still grow),
branches on the highest-coloured vertices first, and prunes whenever
the colour bound cannot beat the best clique found so far.  Sparse
graphs are relabelled by increasing degree first, which makes the
lowest-set-bit colouring order much tighter; dense graphs skip the
relabelling because the complement is already easy there.

Input: the only file in /input (<id>.in); answers go to
/output/<id>.out, one integer per graph.  When /input has no file
(local sample check), the batch is read from stdin and printed.
"""

import os
import sys

BIT = [1 << i for i in range(40)]


def solve(adj, n):
    """Exact minimum vertex cover size of the graph given by bitmasks."""
    if n == 0:
        return 0
    degs = [a.bit_count() for a in adj]
    edges = sum(degs) // 2
    if edges == 0:
        return 0
    removed = 0
    if edges <= 6 * n and (min(degs) == 0 or max(degs) == n - 1):
        # Isolated vertices are in every maximum independent set and
        # universal vertices (joined to all others) are in none of
        # them unless the graph is complete, so both can be dropped
        # before branching; each dropped vertex adds one to the cover
        # count computed on the remainder (isolated ones via the
        # smaller n, universal ones directly).
        keep = [v for v in range(n) if 0 < degs[v] < n - 1]
        if not keep:
            return n - 1
        universal = sum(1 for d in degs if d == n - 1)
        pos = {v: i for i, v in enumerate(keep)}
        sub = []
        for v in keep:
            m = adj[v]
            nm = 0
            while m:
                lsb = m & -m
                u = pos.get(lsb.bit_length() - 1)
                if u is not None:
                    nm |= 1 << u
                m ^= lsb
            sub.append(nm)
        adj = sub
        degs = [degs[v] - universal for v in keep]
        n = len(keep)
        edges = sum(degs) // 2
        removed = universal
        if edges == 0:
            return removed
    if edges <= 6 * n:
        # Relabel by increasing degree: low ids are the vertices that
        # belong to large independent sets, which tightens colouring.
        order = sorted(range(n), key=degs.__getitem__)
        pos = [0] * n
        for new, old in enumerate(order):
            pos[old] = new
        relabelled = [0] * n
        for old in range(n):
            m = adj[old]
            nm = 0
            while m:
                lsb = m & -m
                nm |= 1 << pos[lsb.bit_length() - 1]
                m ^= lsb
            relabelled[pos[old]] = nm
        adj = relabelled
    full = (1 << n) - 1
    # Complement adjacency (no self loops): cliques here are the
    # independent sets of the original graph.
    cadj = [full & ~a & ~BIT[v] for v, a in enumerate(adj)]

    # Lower bound: two greedy cliques, lowest-id first and highest first.
    cand = full
    best = 0
    while cand:
        v = (cand & -cand).bit_length() - 1
        best += 1
        cand &= cadj[v]
    cand = full
    c = 0
    while cand:
        v = cand.bit_length() - 1
        c += 1
        cand &= cadj[v]
    if c > best:
        best = c

    def expand(r, p, cadj=cadj):
        nonlocal best
        # Greedy colouring of the candidate set p.  A colour class is
        # an independent set in the complement (a clique originally),
        # so a clique inside the first i+1 ordered vertices has size
        # at most colours[i].
        size = p.bit_count()
        order = [0] * size
        colors = [0] * size
        idx = 0
        rest = p
        color = 0
        while rest:
            color += 1
            avail = rest
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                order[idx] = v
                colors[idx] = color
                idx += 1
                rest ^= lsb
                avail ^= lsb
                avail &= ~cadj[v]
        i = size - 1
        while i >= 0:
            if r + colors[i] <= best:
                return
            v = order[i]
            i -= 1
            new_p = p & cadj[v]
            p &= ~BIT[v]
            if new_p:
                if r + 1 + new_p.bit_count() > best:
                    expand(r + 1, new_p)
            elif r + 1 > best:
                best = r + 1

    if best < n:
        expand(0, full)
    return n - best + removed


def run(data):
    """Solve one batch (bytes) and return the answer lines as text."""
    it = map(int, data.split())
    t = next(it, 0)
    bit = BIT
    out = []
    append = out.append
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= bit[v]
            adj[v] |= bit[u]
        append(str(solve(adj, n)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    names = []
    try:
        names = [name for name in os.listdir("/input") if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        result = run(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(run(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
