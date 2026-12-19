---
type: algorithm
place: [overworld, town, arena]
context: [exploration, combat]
aliases: [Poisson Disk, Blue Noise, Bridson]
combos: ["[[Voronoi]]", "[[Lloyd Relaxation]]"]
---
Scatter points with a guaranteed minimum gap; no clumps, no holes.
**Use:** trees, rocks, props, cover, spawn points
**Not for:** neat rows or orchards → [[Jittered Grid]]
**Settings:** min gap r · 30 candidates per point · grid cell r/√2
