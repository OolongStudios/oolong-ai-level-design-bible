---
type: algorithm
place: [dungeon, interior, town]
context: [exploration]
aliases: [WFC]
combos: ["[[Binary Space Partitioning]]", "[[Autotiling]]"]
---
Fill a grid with tiles that obey adjacency rules: collapse the most constrained cell, propagate, repeat.
**Use:** tile-level detail that must fit together: walls, trim, buildings, decoration
**Not for:** big-picture structure or guaranteed progression → [[Graph Grammar]]
**Settings:** pick the lowest-entropy cell · weight tiles by frequency · on a contradiction, restart or backtrack · run it on a finished layout, never to decide the layout
