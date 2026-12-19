---
type: algorithm
place: [dungeon, cave]
context: [exploration]
aliases: [TinyKeep Method, MST with Loops]
combos: ["[[Voronoi]]", "[[Weighted A-Star Corridors]]"]
---
Connect room centres with a Delaunay triangulation, keep a minimum spanning tree, then add some edges back as loops.
**Use:** connecting scattered rooms with mostly-tree structure plus a few loops
**Settings:** add back 10–20% of the removed edges · corridors along the kept edges
