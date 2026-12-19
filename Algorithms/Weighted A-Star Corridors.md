---
type: algorithm
place: [dungeon, interior]
context: [exploration]
aliases: [Corridor Pathfinding, Weighted A*, A* Corridors]
combos: ["[[Binary Space Partitioning]]", "[[Accretion Growth]]"]
---
Carve corridors with A* using costs that favour reusing existing corridors.
**Use:** connecting placed rooms with clean, shared hallways and natural T-junctions
**Settings:** existing corridor = cheap · rock = medium, plus a turn penalty · room interiors = very expensive, so corridors enter through walls
