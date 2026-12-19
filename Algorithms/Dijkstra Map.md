---
type: algorithm
place: [dungeon, cave, overworld, arena]
context: [combat, exploration]
aliases: [Distance Field, Flow Field]
combos: ["[[Key-Aware Solvability Check]]"]
---
A grid where each cell stores its distance from one or more sources.
**Use:** enemy chase and flee, placing harder things further from the start, finding chokepoints
**Settings:** sources at 0, flood outward · flee map = chase map × −1.2, then re-smooth
