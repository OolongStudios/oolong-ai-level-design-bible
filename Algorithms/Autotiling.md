---
type: algorithm
place: [overworld, cave, dungeon, town]
context: [exploration]
aliases: [Bitmask Tiling, Blob Tileset, Marching Squares]
combos: ["[[Wave Function Collapse]]"]
---
Pick each tile's art from which of its neighbours are the same terrain.
**Use:** clean edges between terrain types, walls, water borders
**Settings:** 4-bit (16 tiles) for simple edges · 8-bit with corners (47 tiles) for smooth blobs
