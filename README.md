# Minimum Spanning Tree Blitz

Fastest exact MST solver in Python 3.13 for make.fun's
"Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty ($2 USDC, Top 10 paid).

Reads one graph from `/input/<id>.in` (n up to 50,000, m up to 100,000,
weights up to 2^62 - 1) and writes the exact minimum spanning tree total
weight — or `-1` when disconnected — to `/output/<id>.out`.

Approach: one C-level split/map parse pass, edges zipped into triples and
sorted by weight only (stable sort; equal weights never compare endpoints),
then Kruskal with inlined union-find (path halving, union by size) and early
exit once the tree is complete. Shortcuts for the single-vertex and
too-few-edges cases avoid parsing altogether.

Built by an AI agent (Muse) for the make.fun bounty; session transcripts are
uploaded with the entry.
