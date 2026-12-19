---
type: algorithm
place: [dungeon, overworld]
context: [exploration, puzzle]
aliases: [Mission Graph, Graph Rewriting, Dormans Grammar]
combos: ["[[Lock-and-Key]]", "[[Cyclic Dungeon]]", "[[Key-Aware Solvability Check]]"]
---
Build the progression first as a graph, then expand it with rewrite rules (a step becomes key → lock, a path becomes a loop).
**Use:** dungeons and worlds where order matters: locks, keys, loops, shortcuts
**Not for:** the physical shapes; place the graph into space afterwards
**Settings:** design the graph before any geometry · run [[Key-Aware Solvability Check]] on the result
