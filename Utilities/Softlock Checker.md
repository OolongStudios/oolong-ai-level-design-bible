---
type: utility
place: [dungeon, cave, overworld]
context: [puzzle, exploration]
aliases: [softlock_check.py, Key-Aware Solvability Checker]
combos: ["[[Key-Aware Solvability Check]]", "[[Lock-and-Key]]", "[[Key Gate]]", "[[Switch Gate]]", "[[Ability Gate]]", "[[Item Gate]]", "[[One-Way Ledge]]", "[[Commitment Drop]]", "[[Shortcut Loop]]"]
---
A small Python script (stdlib only, any engine) that runs [[Key-Aware Solvability Check]] on a level written as JSON and says SOLVABLE, SOFTLOCK (with the moves into a stuck state), UNSOLVABLE or TOO BIG.
**Use:** after laying out any [[Lock-and-Key]] graph: several key types counted apart, doors needing several things, tiered abilities, one-way drops and on/off switches like crystal blocks
**Not for:** timing, combat or physics checks (can the jump be made); rooms only partly reachable without an ability: split them into two rooms first
**Settings:** `python softlock_check.py level.json` · list every room in `rooms` (typos then fail loudly) · `gives` is picked up on first entry, and getting an item twice makes it tier 2 · `needs` is all of `item`, `item:2` (tier 2+) or `!switch` (switch off) · `uses` spends keys once, then the door stays open · `toggles` is a switch the player can hit any number of times, starting off · `start_items` is what the player already has · doors are two-way unless `one_way` · `warp_to` only if the game lets the player warp out from anywhere · exit code 0 only for SOLVABLE, so it can run in a build
**Get it:** https://raw.githubusercontent.com/OolongStudios/oolong-ai-level-design-bible/main/Utilities/Softlock%20Checker/softlock_check.py (plain text; the site copy at …/ai/utilities/softlock-checker/ downloads as a file) · examples (SOLVABLE / SOFTLOCK pairs): `drowned_belfry.json`, `drowned_belfry_softlock.json`, `crystal_tower.json`, `crystal_tower_softlock.json` in its `examples/` folder

```json
{"start": "Foyer", "goal": "Top",
 "start_items": {},
 "rooms": {"Foyer": {"gives": ["red_key"]}, "Armory": {"gives": ["boots", "blue_key"]},
           "Garden": {"gives": ["boots"]}, "Vault": {"toggles": ["crystal"]}, "Top": {}},
 "doors": [{"from": "Foyer", "to": "Armory", "uses": "red_key"},
           {"from": "Armory", "to": "Garden", "needs": ["boots"]},
           {"from": "Garden", "to": "Vault", "uses": "blue_key", "needs": ["boots:2"]},
           {"from": "Vault", "to": "Top", "needs": ["crystal"], "one_way": true}]}
```
