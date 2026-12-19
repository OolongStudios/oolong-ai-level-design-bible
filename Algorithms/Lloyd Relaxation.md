---
type: algorithm
place: [overworld, town]
context: [exploration]
aliases: [Lloyd's Algorithm, Voronoi Relaxation]
combos: ["[[Voronoi]]"]
---
Make Voronoi regions more even by moving each seed to the centre of its region and rebuilding.
**Use:** evening out region sizes; tidy town blocks
**Not for:** keeping an organic, uneven look; use 0–1 passes there
**Settings:** 1–3 passes · more passes in town centres, fewer at the edges
