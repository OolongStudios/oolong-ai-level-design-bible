---
type: algorithm
place: [dungeon]
context: [exploration, combat]
aliases: [Room and Maze, Nystrom Dungeon]
combos: ["[[Flood Fill]]"]
---
Place rooms, fill all the space between them with maze corridors, connect, then remove dead ends.
**Use:** classic roguelike dungeons with winding corridors
**Not for:** readable, designed layouts → [[Lock-and-Key]]
**Settings:** odd-sized rooms on odd coordinates · 10–15% chance of an extra door between regions · remove most dead ends afterwards
