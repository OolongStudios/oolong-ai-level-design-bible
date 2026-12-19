# Tags

The allowed values for each property. To add one, add a row here, then use it in notes. `tools/build.py` rejects any value that isn't listed.

## type

| Value | Meaning |
|---|---|
| `algorithm` | A named procedural method |
| `technique` | Something a level designer does or knows: a layout move, a progression trick, a design idea |
| `game-example` | A real game or level to point at ("make it like X") |
| `game-layout-data` | Level layouts as raw data (tile grids, room graphs) with a legend: real levels from shipped games, or examples from well-known generators |
| `reference` | A resource to consult: a generator, tool, site, book, big doc or PDF |
| `recipe` | A tested combo for a job |
| `utility` | A small ready-made tool (script plus examples) that checks or builds levels with the bible's terms |

## place

What you're building.

| Value | Meaning |
|---|---|
| `overworld` | The world map that connects everything |
| `route` | A path between two places |
| `town` | A settlement or safe hub |
| `cave` | A natural underground area |
| `dungeon` | A built, designed challenge area |
| `interior` | The inside of a building |
| `arena` | A contained fight space |
| `puzzle` | A space built around a puzzle |
| `stage` | A linear action level, like a platformer level |
| `track` | A racing course |

## context

What the player is doing there.

| Value | Meaning |
|---|---|
| `exploration` | Finding things, choosing where to go |
| `traversal` | Moving through or across space |
| `combat` | Fighting |
| `puzzle` | Solving |
| `stealth` | Avoiding being seen |
| `rest` | Recovering, safe time |
