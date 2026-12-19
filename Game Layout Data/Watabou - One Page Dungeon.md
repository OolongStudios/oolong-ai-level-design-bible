---
type: game-layout-data
place: [dungeon]
context: [exploration, combat]
combos: ["[[Watabou Generators]]", "[[Critical Path]]"]
---
Small dungeons from Watabou's One Page Dungeon generator, each as the generator's own JSON, a text grid with a room graph, and the picture.
**Point at it for:** compact hand-drawn-style dungeons: room sizes, door types, a clear entrance and goal room, a side loop
**Format:** for each dungeon, three files with the same name:
- `.txt`: a header (title, story, seed, size), the rooms (`R1`, `R2`... with position and size), every connection between rooms and its door type, the notes, then the grid. One character per cell; one cell is a 5-foot square; `(x,y)` from the top-left, starting at 0.
- `.json`: Watabou's own export. `rects` are rooms and door cells (`x`, `y`, `w`, `h`; `ending: true` marks the goal room), `doors` have a position, a facing `dir` and a `type`, `columns` and `water` are cells, `notes` have a text and a position.
- `.svg`: the generated picture.

Regenerate any of them exactly from the URL in its header (same seed, same tags).
**Legend:**

| Symbol | Meaning |
|---|---|
| `#` | solid rock |
| `.` | floor |
| `o` | column |
| `~` | water |
| `+` | door (JSON door type 1) |
| `=` | double door (type 5) |
| `'` | open doorway (type 0) or archway (type 2) |
| `:` | barrier drawn as a dotted line, probably bars or a portcullis (type 4; Watabou doesn't document it) |
| `<` | entrance stairs (type 3) |
| `>` | exit stairs (type 8) |

Watabou doesn't document the door type numbers; these were matched against the drawn maps.

**Dungeons (1):**

- **Frozen Hall of the Scarlet Witch** (seed 7, tag `small`; 19×13 cells, 7 rooms): entrance stairs into a hall, a door and corridor to a small chamber, then either a double door and open doorway into a columned hall, or straight past barriers to the round goal room with the exit stairs. Files: [txt](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/watabou-one-page-dungeon/frozen-hall-of-the-scarlet-witch.txt) · [json](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/watabou-one-page-dungeon/frozen-hall-of-the-scarlet-witch.json) · [svg](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/watabou-one-page-dungeon/frozen-hall-of-the-scarlet-witch.svg)

![[Game Layout Data/Watabou - One Page Dungeon/frozen-hall-of-the-scarlet-witch.svg]]

**Source:** generated with [One Page Dungeon](https://watabou.github.io/one-page-dungeon/) by Watabou. Maps from his generators are free to use, copy and modify, commercially too; credit appreciated; he asks people not to sell the generated maps ([FAQ](https://watabou.github.io/faq.html)).
