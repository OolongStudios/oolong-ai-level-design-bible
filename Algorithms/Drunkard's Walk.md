---
type: algorithm
place: [cave]
context: [exploration]
aliases: [Random Walk, Drunkard Walk]
combos: ["[[Cellular Automata]]"]
---
A digger wanders randomly through solid rock, carving floor as it goes.
**Use:** winding natural caves and mines
**Not for:** rooms and corridors → [[BSP]]
**Settings:** stop at 35–50% floor · turn chance 40% per step · restart from carved floor after 400 steps · keep 2 tiles from edges

```
pos = center
while floor_ratio() < target:
    carve(pos); pos += dir
    if random() < 0.4: dir = random_direction()
    if steps > 400 or near_edge(pos): pos = random_floor_tile()
```
