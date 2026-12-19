---
type: game-layout-data
place: [dungeon]
context: [exploration, puzzle]
combos: ["[[Zelda - A Link to the Past]]", "[[Zelda-Style Dungeon]]", "[[Lock-and-Key]]"]
---
The dungeons of Zelda: A Link to the Past (SNES, 1991) as room graphs: which rooms connect, and what locks each door.
**Point at it for:** larger, more layered lock-and-key dungeons than the NES game
**Format:** Graphviz DOT (plain text). Each `N [label="..."]` line is a room with its contents; each `A -> B [label="..."]` line is a door from room A to room B and what locks it. Doors are listed in both directions; a lock can differ by direction (one-way doors).
**Legend:**

Room labels (comma-separated, a room can have several):

| Label | Meaning |
|---|---|
| `e` | enemies |
| `S` | switch |
| `b` | boss |
| `k` | key |
| `K` | boss key |
| `I` | key item (dungeon item) |
| `p` | puzzle |
| `s` | start |
| `t` | triforce / goal |

Door (edge) labels:

| Label | Meaning |
|---|---|
| `(empty)` | open door |
| `k` | key-locked door |
| `K` | boss-key-locked door |
| `I` | needs the key item |
| `S` | switch-locked door |
| `b` | bombable wall |
| `l` | soft-locked (one-way, or opens after clearing the room) |
| `s` | visible but impassable |

Labels that appear in the files but VGLC doesn't define: `i`, `m`, `S1`–`S9` (`S1`–`S9` look like numbered switch groups; unconfirmed).

**Files (12):**

- [LttP_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_1.txt) (108 lines)
- [LttP_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_2.txt) (99 lines)
- [LttP_3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_3.txt) (47 lines)
- [LttP_4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_4.txt) (60 lines)
- [LttP_5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_5.txt) (119 lines)
- [LttP_6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_6.txt) (128 lines)
- [LttP_7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_7.txt) (85 lines)
- [LttP_8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_8.txt) (99 lines)
- [LttP_9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_9.txt) (118 lines)
- [LttP_10](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_10.txt) (171 lines)
- [LttP_11](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_11.txt) (152 lines)
- [LttP_12](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-a-link-to-the-past-dungeon-graphs-vglc/LttP_12.txt) (192 lines)

**Source:** [[Video Game Level Corpus]] (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
