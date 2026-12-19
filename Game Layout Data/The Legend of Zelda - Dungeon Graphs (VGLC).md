---
type: game-layout-data
place: [dungeon]
context: [exploration, puzzle]
combos: ["[[Zelda-Style Dungeon]]", "[[Lock-and-Key]]", "[[Key-Aware Solvability Check]]"]
---
Every dungeon of The Legend of Zelda (NES, 1986), both quests, as room graphs: which rooms connect, and what locks each door. `LoZ_n` is quest 1, `LoZ2_n` is quest 2.
**Point at it for:** real lock-and-key structures: where keys, locks, the dungeon item and the boss sit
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

**Files (18):**

- [LoZ2_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_1.txt) (50 lines)
- [LoZ2_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_2.txt) (76 lines)
- [LoZ2_3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_3.txt) (36 lines)
- [LoZ2_4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_4.txt) (120 lines)
- [LoZ2_5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_5.txt) (57 lines)
- [LoZ2_6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_6.txt) (98 lines)
- [LoZ2_7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_7.txt) (94 lines)
- [LoZ2_8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_8.txt) (114 lines)
- [LoZ2_9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ2_9.txt) (229 lines)
- [LoZ_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_1.txt) (61 lines)
- [LoZ_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_2.txt) (69 lines)
- [LoZ_3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_3.txt) (66 lines)
- [LoZ_4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_4.txt) (89 lines)
- [LoZ_5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_5.txt) (82 lines)
- [LoZ_6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_6.txt) (88 lines)
- [LoZ_7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_7.txt) (119 lines)
- [LoZ_8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_8.txt) (92 lines)
- [LoZ_9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-graphs-vglc/LoZ_9.txt) (209 lines)

**Source:** [[Video Game Level Corpus]] (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
