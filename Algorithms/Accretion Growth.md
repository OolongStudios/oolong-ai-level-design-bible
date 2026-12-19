---
type: algorithm
place: [dungeon, cave, interior]
context: [exploration]
aliases: [Accretion, Feature Growth, Room Accretion]
combos: ["[[Weighted A-Star Corridors]]"]
---
Start with one room and keep attaching new rooms or corridors to open walls where they fit.
**Use:** sprawling crypts and buildings that grow outward naturally
**Not for:** layouts that need loops; it only makes trees unless you add connections → [[Delaunay MST Loops]]
**Settings:** test the fit before carving · add a door at every join · stop at a room count or area budget
