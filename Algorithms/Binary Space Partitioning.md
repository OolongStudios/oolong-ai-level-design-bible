---
type: algorithm
place: [dungeon, interior]
context: [exploration, combat]
aliases: [BSP]
combos: ["[[Wave Function Collapse]]"]
---
Recursively split a rectangle; one room per leaf; connect sibling rooms.
**Use:** rectangular rooms and corridors
**Not for:** organic caves → [[Drunkard's Walk]]
**Settings:** cut at 30–70% of the span · force the cut direction when aspect ≥ 1.25 · stop at min size or max depth
