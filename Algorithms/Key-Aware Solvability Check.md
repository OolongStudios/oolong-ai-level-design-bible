---
type: algorithm
place: [dungeon, overworld]
context: [puzzle, exploration]
aliases: [Solvability Check, Key BFS, Softlock Check]
combos: ["[[Lock-and-Key]]", "[[Graph Grammar]]", "[[Softlock Checker]]", "[[The Legend of Zelda - Dungeon Graphs (VGLC)]]", "[[Zelda - A Link to the Past - Dungeon Graphs (VGLC)]]"]
---
Search every reachable state of (room, keys held) to prove the goal can always be reached.
**Use:** any layout with locks, keys, switches or consumable keys
**Not for:** levels with no gates
**Settings:** spend consumable keys on every optional door too, so the worst case is covered · fail if any reachable state can't reach the goal

```
queue = [(start, {})]; seen = {(start, {})}
while queue:
    room, keys = queue.pop()
    if room == goal: return SOLVABLE
    for door in room.doors:
        if not door.opens_with(keys): continue
        k = keys - door.consumes + door.target.pickups
        if (door.target, k) not in seen:
            seen.add((door.target, k)); queue.append((door.target, k))
return SOFTLOCK
```
