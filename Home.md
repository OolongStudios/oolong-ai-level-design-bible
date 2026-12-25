# Level Design Bible

A vocabulary of named level design terms (algorithms, techniques, game examples, game layout data, references) for AIs that build levels, world maps, dungeons and so on. The AI already knows most of these terms. Each note pins down what the term means and which settings to use, so the AI applies the real method and doesn't improvise.

Engine-agnostic. Siblings: the [Oolong AI Game Design Tech Stack Bible](https://github.com/OolongStudios/oolong-ai-game-design-tech-stack-bible) (what a game is built with) and the [Oolong AI Game Feel & Systems Bible](https://github.com/OolongStudios/oolong-ai-game-feel-systems-bible) (why it is fun).

## Online

- Website: https://oolongstudios.github.io/oolong-ai-level-design-bible/
- Source on GitHub: [OolongStudios/oolong-ai-level-design-bible](https://github.com/OolongStudios/oolong-ai-level-design-bible)
- For AIs: `…/ai/bible.md` (everything), `…/ai/recipes/<recipe>.md` (one recipe plus its notes), `…/llms.txt` (index of both)
- Raw from GitHub: https://raw.githubusercontent.com/OolongStudios/oolong-ai-level-design-bible/main/ai/bible.md

Every push to `main` rebuilds and republishes both automatically (`.github/workflows/publish.yml`, website settings in `site/`).

## How to use it with an AI

Give it a **recipe**. The build turns each recipe into one file that also contains every note the recipe uses, so the AI gets the definitions and settings, not just the names. For jobs no recipe covers yet, give it `bible.md` (every note in one file).

```text
Read this first: https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/recipes/<recipe>.md

Make <what> for my game:
- <engine, size, feel, must-haves>
```

## Folders

| Folder | Holds |
|---|---|
| `Algorithms/` | Named procedural methods, with Settings, and pseudocode for the tricky ones |
| `Techniques/` | Things a level designer does or knows: routes, hubs, loops, gates (named "… Gate"), reveals, pacing, design ideas |
| `Game Examples/` | Real games and levels to point at ("make it like X") |
| `Game Layout Data/` | Real level layouts from shipped games as raw text files (tile grids, room graphs). One note per game (legend, format, file list) plus a folder of its level files |
| `References/` | Resources to consult: generators, tools, sites, books, big docs and PDFs |
| `Recipes/` | Tested combos for a job |
| `Utilities/` | Small ready-made tools. One note per tool (how to run it) plus a folder of its files, served at `…/ai/utilities/<tool>/` |
| `_Templates/` | The blank note template |
| `tools/` | The build script (hidden in Obsidian) |

## Every note

```markdown
---
type: algorithm | technique | game-example | game-layout-data | reference | recipe | utility
place: [values from Tags]
context: [values from Tags]
aliases: [short names]           # optional
combos: ["[[Used Together]]"]    # optional
---
One-line definition.
**Use:** when to reach for it
**Not for:** when not to → [[Alternative]]
**Settings:** exact values (algorithms, recipes and utilities only)
```

- Keep each note to about five lines, plus pseudocode for algorithms that need it.
- Name it the way people actually say it.
- `place` and `context` values must be listed in [[Tags]].

## Building what the AI reads

```powershell
python tools/build.py
```

This checks every note (type, tags, required lines), then rebuilds `OolongAILevelDesignBible_build` next to the vault:

- `Recipes/<recipe>.md`: the recipe plus the full text of every note it uses
- `bible.md`: every note in one file

It also copies `bible.md` to `ai/bible.md` in the vault, so the repo has it too. Commit it with your note changes (the publish workflow commits it if you forget).

These files are generated. Never edit them: edit the notes and rebuild.
