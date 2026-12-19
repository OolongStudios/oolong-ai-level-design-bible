# Tags

The allowed values for each property. To add one, add a row here, then use it in notes. `tools/build.py` rejects any value that isn't listed.

## type

| Value | Meaning |
|---|---|
| `algorithm` | A named procedural method |
| `technique` | Something a level designer does or knows: a layout move, a progression trick, a design idea |
| `game-example` | A real game or level to point at ("make it like X") |
| `game-layout-data` | A dataset of real or generated level layouts (tile grids, maps, room graphs) |
| `reference` | A resource to consult: a generator, tool, site, book, big doc or PDF |
| `recipe` | A tested combo for a job |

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
