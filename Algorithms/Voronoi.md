---
type: algorithm
place: [overworld, town]
context: [exploration]
aliases: [Voronoi Diagram, Voronoi Regions]
combos: ["[[Lloyd Relaxation]]", "[[Poisson Disk Sampling]]", "[[Delaunay MST Loops]]"]
---
Split space into regions, each holding every point nearest to one seed.
**Use:** biomes, kingdoms, districts, irregular plots
**Not for:** grid rooms → [[Binary Space Partitioning]]
**Settings:** seeds from [[Poisson Disk Sampling]] for even sizes · use the Delaunay dual for which regions touch · weld vertices closer than a small tolerance
