---
type: algorithm
place: [cave]
context: [exploration]
aliases: [CA, Cave Smoothing, 4-5 Rule]
combos: ["[[Drunkard's Walk]]", "[[Flood Fill]]"]
---
Turn random noise into smooth natural cave shapes by repeatedly applying a neighbour rule.
**Use:** organic caves, cleaning up rough carved areas
**Not for:** built rooms and corridors → [[Binary Space Partitioning]]
**Settings:** start 45% wall · a cell becomes wall if ≥ 5 of its 8 neighbours are walls, else floor · 4–6 passes · then keep only the largest connected area ([[Flood Fill]])
