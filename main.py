"""Minimum spanning tree total weight (or -1), fastest exact solver.

Kruskal over edges sorted by weight only (stable sort, ties never compare
endpoints), union-find with path halving and union by size inlined in the
scan, early exit once the tree is complete. Input is parsed in one C-level
split/map pass and zipped into edge triples without index arithmetic.
"""
import os
from operator import itemgetter

name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as fh:
    data = fh.read()

head = data.split(None, 2)
n, m = int(head[0]), int(head[1])
if n == 1:
    answer = 0
elif m < n - 1:
    answer = -1
else:
    it = iter(map(int, data.split()))
    next(it)
    next(it)
    edges = list(zip(it, it, it))
    edges.sort(key=itemgetter(2))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for u, v, w in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    answer = total if taken == need else -1

with open('/output/' + name.replace('.in', '.out'), 'w') as fh:
    fh.write(str(answer))
