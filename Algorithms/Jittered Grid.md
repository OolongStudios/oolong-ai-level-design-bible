---
type: algorithm
place: [town, overworld, arena]
context: [exploration, combat]
aliases: [Stratified Sampling, Jittered Sampling]
combos: ["[[Poisson Disk Sampling]]"]
---
One point per grid cell, nudged randomly inside its cell.
**Use:** orchards, market stalls, plots, cover that should look planned but not perfect
**Not for:** wild natural scatter → [[Poisson Disk Sampling]]
**Settings:** cell size s · jitter j from 0 (grid) to 1 (anywhere in the cell) · offset up to ±j·s/2
