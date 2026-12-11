"""Minimum spanning tree total weight - fastest exact solver (stdlib only).

Reads one graph from /input/<id>.in (the only file in /input) and writes the
exact MST total weight, or -1 when the graph is disconnected, to
/output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur. The answer can exceed
2**63, so all arithmetic is exact Python integers.

Method: Kruskal with an iterative union-find (path halving + union by size).
Edges are sorted by weight; the lightest edge that joins two different
components always belongs to some MST, so scanning in weight order and
keeping exactly the edges that connect components yields the MST total.
"""

import os

_INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(_INPUT_DIR)
    name = names[0]
    with open(os.path.join(_INPUT_DIR, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        total = 0
    else:
        # Triples start at index 2: u, v, w, u, v, w, ...
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find(u) with path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # find(v) with path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken != need:
            total = -1

    os.makedirs(_OUTPUT_DIR, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(_OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(total))
        f.write("\n")


if __name__ == "__main__":
    main()
