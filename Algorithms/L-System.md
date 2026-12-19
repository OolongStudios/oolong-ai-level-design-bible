---
type: algorithm
place: [overworld, route, town]
context: [traversal]
aliases: [Lindenmayer System]
combos: ["[[Noise Heightmap]]"]
---
Grow branching shapes by repeatedly rewriting a string with rules, then drawing it.
**Use:** roads, rivers, branching paths, plants
**Not for:** room layouts → [[Binary Space Partitioning]]
**Settings:** 3–6 iterations · drop branches that cross existing geometry or water
