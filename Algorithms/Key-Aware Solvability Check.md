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
**Settings:** a state is (room, keys held, doors opened, rooms looted) · a room's pickups are taken once, on first entry · a consumable key is spent once, then its door stays open · spend keys on every optional door too, so the worst case is covered · fail if any reachable state can't reach the goal, not just if the goal is never reached

```
# 1. Forward: find every reachable state, and remember which states lead to it.
first = enter(start, no_keys, opened={}, looted={})
seen = {first}; back = {}; queue = [first]
while queue:
    s = queue.pop()
    if s.room == goal: continue                  # finished; don't stop the search here
    for door in s.room.doors:
        if door not in s.opened and not s.keys.has(door.cost): continue
        keys = s.keys if door in s.opened else s.keys - door.cost
        opened = s.opened + door if door.cost else s.opened
        n = enter(door.target, keys, opened, s.looted)
        back[n].add(s)
        if n not in seen: seen.add(n); queue.append(n)

# 2. Backward: from every goal state, mark the states that can still finish.
good = every s in seen with s.room == goal
spread good through back until nothing new is added

if first not in good: return UNSOLVABLE          # the goal can't be reached at all
if any s in seen is not in good: return SOFTLOCK # some order of moves strands the player
return SOLVABLE

enter(room, keys, opened, looted):               # pickups count once, not on every visit
    if room not in looted: keys += room.pickups; looted += room
    return (room, keys, opened, looted)
```
