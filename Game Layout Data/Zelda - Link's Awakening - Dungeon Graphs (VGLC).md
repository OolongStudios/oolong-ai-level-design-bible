---
type: game-layout-data
place: [dungeon]
context: [exploration, puzzle]
combos: ["[[Zelda-Style Dungeon]]", "[[Lock-and-Key]]"]
---
The dungeons of Zelda: Link's Awakening (Game Boy, 1993) as room graphs: which rooms connect, and what locks each door.
**Point at it for:** compact handheld dungeons built around keys and the dungeon item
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

**Files (8):**

- [LA_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_1.txt) (66 lines)
- [LA_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_2.txt) (86 lines)
- [LA_3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_3.txt) (147 lines)
- [LA_4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_4.txt) (125 lines)
- [LA_5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_5.txt) (147 lines)
- [LA_6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_6.txt) (145 lines)
- [LA_7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_7.txt) (170 lines)
- [LA_8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/zelda-link-s-awakening-dungeon-graphs-vglc/LA_8.txt) (197 lines)

**Source:** [[Video Game Level Corpus]] (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
