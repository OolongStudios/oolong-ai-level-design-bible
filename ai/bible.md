# Level Design Bible

Use these terms exactly as defined here, including their Settings.
If you use a technique that isn't defined here, say so.

## Recipes

### Arena Encounter (aka Combat Arena)
A contained space built for one strong fight.
**Use:** Height Tiers · Cover Layout · Flanking Route · Chokepoint · Arena Lock-In · Prospect-Refuge
**Settings:** at least 2 ways around every strong position · readable entrances for enemies · a breather after
**Combos:** Cover Layout

### Metroidvania Dungeon (aka Metroidvania)
An interconnected map where new abilities reopen old areas.
**Use:** Lock-and-Key · Ability Gate · Ability Re-Opening · Shortcut Loop · Hub-and-Spoke · Seen-But-Locked Item · Save Room · Sawtooth Pacing
**Settings:** each ability opens ≥ 2 old areas · hub with 3+ exits · safe room before every boss · check with Key-Aware Solvability Check
**Combos:** Super Metroid, Hollow Knight

### Monster-Collector Region (aka Pokémon-Style Region)
Towns linked by routes and caves; progress gated by abilities, items and story events.
**Use:** Town Hub · Route Connector · Connector Cave · Ability Gate · Item Gate · Story Gate · Boss Gate · Ability Re-Opening · Seen-But-Locked Item
**Settings:** every town has heal + shop · a connector cave every 2–3 towns · each ability opens ≥ 2 old areas · gates visible before they're passable
**Combos:** Pokémon Red-Blue - Kanto, Pokémon-Style Route, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Open World Region (aka Open World Zone)
A large open area that pulls the player between points of interest without forcing an order.
**Use:** Noise Heightmap · Voronoi · Poisson Disk Sampling · Weenie · Landmark · Vista Reveal · Sightline Break · Soft Gate
**Settings:** a new point of interest visible from every point of interest · one weenie per region · ridges and hills hide the next thing until crested
**Combos:** Breath of the Wild

### Organic Cave (aka Natural Cave)
A natural cave system that is fully connected and readable.
**Use:** Drunkard's Walk · Cellular Automata · Flood Fill · Autotiling · Lighting Hierarchy · Side Pocket
**Settings:** walk to 40% floor · 4 CA passes · keep the largest area only · light the main way through
**Combos:** Drunkard's Walk, Cellular Automata

### Pokémon-Style Route (aka Route and Town)
A themed path between two places, paced with fights, choices, and promises to come back.
**Use:** Route Connector · Route Landmark · Encounter Zone · Trainer Line-of-Sight · One-Way Ledge · Side Pocket · Seen-But-Locked Item · Gatehouse
**Settings:** 1 landmark per route · 2–4 trainers · ≥ 1 side pocket · ≥ 1 seen-but-locked item after the first ability · ledges point toward the destination
**Combos:** Pokémon Red-Blue - Kanto, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Roguelike Floor (aka Procedural Dungeon Floor)
A procedurally generated floor that is always completable, with optional risk and reward.
**Use:** Binary Space Partitioning or Solution-Path Room Grid · Delaunay MST Loops · Weighted A-Star Corridors · Dijkstra Map · Dead-End Reward · Key-Aware Solvability Check
**Settings:** guaranteed path from entrance to exit · loot further from the start is better (by Dijkstra Map distance) · 10–20% extra loops
**Combos:** Spelunky, Dead Cells

### Souls-Style Interconnected Zone (aka Souls-Like Zone)
A dangerous zone that winds outward and keeps opening shortcuts back to a rest point.
**Use:** Shortcut Loop · Commitment Drop · Rest Stop · Hub-and-Spoke · Height Tiers · Vista Reveal · Boss Gate
**Settings:** 2–3 shortcuts per zone, each opening from the far side · rest point near the boss after the last shortcut
**Combos:** Dark Souls - Lordran

### Starter Town (aka Home Town)
The first town: safe, small, and pointing clearly toward the first route.
**Use:** Town Hub · District · Landmark · Story Gate · Gatehouse · Environmental Storytelling
**Settings:** one exit open at first · the open exit is obvious · every building has a reason to enter
**Combos:** Town Hub, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Zelda-Style Dungeon (aka Zelda Dungeon)
A themed dungeon of small keys, one big key, one new item that solves its puzzles, and a boss.
**Use:** Lock-and-Key · Key Gate · Switch Gate · Hub-and-Spoke · Shortcut Loop · Boss Gate · Safe Room · Key-Aware Solvability Check
**Settings:** the new item is found mid-dungeon and needed after that · the big key opens the boss door · small keys can't be spent into a softlock
**Combos:** Zelda - A Link to the Past, Boss Keys, The Legend of Zelda - Dungeon Graphs (VGLC), Zelda - A Link to the Past - Dungeon Graphs (VGLC), Zelda - Link's Awakening - Dungeon Graphs (VGLC), The Legend of Zelda - Dungeon Maps (VGLC)

## Techniques

### Ability Gate (aka HM Gate, Ability Lock)
An obstacle only a movement ability gets past: a tree to cut, water to surf, a wall to climb.
**Use:** order progress; give new abilities somewhere to matter
**Not for:** one-off locks → Key Gate
**Settings:** show the obstacle before the player has the ability · each ability opens ≥ 2 places
**Combos:** Ability Re-Opening, Seen-But-Locked Item, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Ability Re-Opening (aka Backtracking Unlock, Metroidvania Gating)
Each new ability opens new paths in places the player has already been.
**Use:** making a world feel denser instead of just longer
**Settings:** each ability opens ≥ 2 old places · old areas show the obstacles from the first visit
**Combos:** Ability Gate, Seen-But-Locked Item, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Arena Lock-In (aka Locked Arena, Room Lock)
Doors close when a fight starts and open when it's won.
**Use:** set-piece fights; making sure a fight happens
**Settings:** use sparingly · show the exit unlocking clearly
**Combos:** Boss Gate, Cover Layout

### Boss Gate (aka Boss Door, Gym Gate)
Progress past this point requires beating a boss.
**Use:** marking the end of a chapter, dungeon or region
**Settings:** a Safe Room right before it · a shortcut back to it from the last checkpoint
**Combos:** Safe Room, Arena Lock-In, The Legend of Zelda - Dungeon Graphs (VGLC)

### Breadcrumbing (aka Breadcrumbs, Item Trail)
A trail of small pickups or details that leads the player the way you want.
**Use:** gently guiding without signs or arrows
**Settings:** spacing tight enough that the next crumb is visible from the last
**Combos:** Leading Lines, Critical Path

### Breather Room (aka Negative Space, Quiet Room, Downtime Room)
A calm space with no threat between intense sections.
**Use:** letting tension drop so the next peak hits harder
**Settings:** after every big fight or puzzle
**Combos:** Sawtooth Pacing, Safe Room

### Chokepoint (aka Pinch Point, Bottleneck)
A narrow passage every path must go through.
**Use:** defensive fights, ambushes, controlling flow
**Settings:** pair with a Flanking Route so it isn't a pure slog
**Combos:** Flanking Route, Dijkstra Map

### Commitment Drop (aka One-Way Drop, Drop-Down)
A drop the player survives but can't climb back up.
**Use:** one-way doors made of space; committing to a new area; shortcuts back to hubs
**Settings:** make it clear in advance that it's one-way
**Combos:** One-Way Ledge, Shortcut Loop

### Connector Cave (aka Tunnel Between Towns)
A short cave that is the only way between two areas, working as a mini dungeon.
**Use:** breaking up surface routes; a step up in challenge
**Settings:** a clear way through, with optional branches · a Rest Stop or town nearby on at least one side
**Combos:** Route Connector, Rest Stop, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Cover Layout (aka Cover Placement)
Placing objects that block shots so fights have positions to move between.
**Use:** shooter and tactics spaces
**Settings:** cover in clusters with gaps to cross · no position safe from every angle
**Combos:** Height Tiers, Flanking Route

### Critical Path (aka Golden Path, Main Path)
The shortest route through a level that completes it; everything else is optional.
**Use:** planning length and pacing; checking the main way is readable
**Settings:** design and test this first · optional content branches off it
**Combos:** Side Pocket, Breadcrumbing, Watabou - One Page Dungeon

### Cyclic Dungeon (aka Cycles, Cyclic Generation, Unexplored Style)
Build dungeons from loops instead of trees: a goal and its obstacle sit on a loop, so the way back is new ground.
**Use:** dungeons that feel designed and avoid dead-end backtracking
**Settings:** start from one big loop between entrance and goal · nest smaller loops for keys and shortcuts
**Combos:** Graph Grammar, Lock-and-Key, Shortcut Loop

### Dead-End Reward (aka Reward Dead End, Treasure Spur)
Every dead end holds something: loot, lore, a view or a shortcut.
**Use:** making exploration feel worth it
**Settings:** no empty dead ends
**Combos:** Side Pocket, Pokémon Red-Blue - Maps

### District (aka Quarter, Ward, Zone Identity)
An area with a unified look and feel: materials, colours, sound, light.
**Use:** making towns and regions readable at a glance
**Settings:** each district has one dominant material and one colour accent
**Combos:** Landmark, Voronoi

### Encounter Zone (aka Tall Grass, Random Encounter Area)
A visible area where fights can start, like tall grass, dark water or deep cave floor.
**Use:** letting players choose risk by walking in or around it
**Not for:** safe areas → Town Hub
**Settings:** make the edges obvious · usually offer a way around, except where the route wants to force a fight
**Combos:** Route Connector, Trainer Line-of-Sight, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Environmental Storytelling (aka Environmental Narrative)
The space itself tells what happened: arranged objects, damage, notes, bodies, light.
**Use:** story and lore without cutscenes
**Combos:** Landmark

### Flanking Route (aka Flank, Side Lane)
A secondary path that lets the player get around the side of a fight.
**Use:** giving combat spaces options; rewarding awareness
**Combos:** Chokepoint, Height Tiers

### Foreshadowing (aka Preview, Teaser)
Show a place, enemy or obstacle before the player meets it properly.
**Use:** building anticipation; teaching what's coming
**Combos:** Vista Reveal, Seen-But-Locked Item

### Gatehouse (aka Route Gate, Checkpoint Building)
A small building where a route meets a town, marking the change of area.
**Use:** clean area transitions; a natural spot for a story gate or guard
**Combos:** Story Gate, Town Hub, Pokémon Red-Blue - Maps

### Height Tiers (aka Verticality, High Ground, Three Tiers)
Spaces built on low, mid and high levels, with the high ground giving an advantage.
**Use:** combat spaces with depth; overlooks
**Settings:** going up is slow and exposed · going down is fast
**Combos:** Commitment Drop, Prospect-Refuge

### Hub-and-Spoke (aka Hub, Central Hub)
A central space with several branches leading off it, each coming back to the hub.
**Use:** letting players choose an order; keeping them oriented
**Settings:** the hub has 3+ exits · each exit looks different · shortcuts return to the hub from far ends
**Combos:** Shortcut Loop, Town Hub, Lock-and-Key

### Item Gate (aka Quest Item Gate)
An obstacle cleared by using one specific item on it, like waking a sleeping blocker with a flute.
**Use:** one-off obstacles tied to a quest or side task
**Not for:** reusable movement → Ability Gate
**Combos:** Lock-and-Key, Story Gate, Pokémon Red-Blue - Maps

### Key Gate (aka Locked Door, Small Key Door, Big Key Door)
A door opened by a key item. Small keys are used up and open any small-key door; a big key opens one special door.
**Use:** room-by-room order inside a dungeon
**Not for:** world-wide progress → Ability Gate
**Settings:** with consumable keys, check that spending them on optional doors can't strand the player
**Combos:** Lock-and-Key, The Legend of Zelda - Dungeon Graphs (VGLC), Doom (VGLC)

### Kishōtenketsu (aka Teach-Test-Twist, Four-Act Level)
A four-step structure for a mechanic: introduce it, develop it, twist it, conclude.
**Use:** levels built around one mechanic
**Settings:** introduce safely · develop with harder uses · twist it in an unexpected way · finish with a harder combined test
**Combos:** Themed Route, Super Mario Bros (VGLC)

### Landmark (aka Navigation Landmark)
A unique, recognisable object players use to orient themselves (one of Kevin Lynch's five city elements).
**Use:** helping players know where they are and give directions
**Settings:** unique in shape or colour · visible from several places
**Combos:** Weenie, Route Landmark, District

### Leading Lines (aka Visual Lines)
Edges, paths, cables, roads and light that point the eye toward the goal.
**Use:** guiding attention without UI
**Settings:** lines converge on the goal or the next door
**Combos:** Breadcrumbing, Lighting Hierarchy

### Lighting Hierarchy (aka Light Guidance, Luminance Hierarchy)
The brightest or most contrasting light marks where to go; background stays darker.
**Use:** guiding players through dark or complex spaces
**Settings:** brightest on the goal and the critical path · warm light for safety, cool light for danger
**Combos:** Leading Lines

### Lock-and-Key (aka Key and Lock, Gating)
Progress is blocked by locks, and the matching keys are found elsewhere; this sets the order a space is explored in.
**Use:** any dungeon or world with designed progression
**Settings:** every key must be reachable without opening its own lock · key 2–5 rooms from its lock · check with Key-Aware Solvability Check
**Combos:** Key Gate, Ability Gate, Key-Aware Solvability Check, Graph Grammar, The Legend of Zelda - Dungeon Graphs (VGLC), Zelda - A Link to the Past - Dungeon Graphs (VGLC), Zelda - Link's Awakening - Dungeon Graphs (VGLC)

### One-Way Ledge (aka Ledge, Hop-Down)
A short drop the player can hop down but never climb back up.
**Use:** push players toward the destination; make fast return paths
**Not for:** areas the player must revisit on foot → Route Fork
**Settings:** ledges point toward the next town · never trap the player away from a heal point
**Combos:** Route Connector, Shortcut Loop, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Prospect-Refuge (aka Prospect and Refuge, Appleton)
People feel safe where they can see out without being seen (refuge) and are drawn to open views (prospect).
**Use:** rest spots, sniper perches, framing what comes next
**Combos:** Vista Reveal, Height Tiers

### Rest Stop (aka Mid-Route Heal, Rest Point, Bonfire)
Healing or safety partway along a long route or before a hard area.
**Use:** long routes and the approach to caves or bosses
**Settings:** placed before difficulty spikes, not after
**Combos:** Safe Room, Breather Room, Pokémon Red-Blue - Maps

### Route Connector (aka Route)
A path between two places that has its own identity: a theme, its own encounters, one landmark.
**Use:** linking towns, caves and dungeons on a world map
**Not for:** empty corridors with nothing to do → shorten it or add a Side Pocket
**Settings:** one theme per route · one Route Landmark · the next destination hinted from the start
**Combos:** Route Landmark, Town Hub, Encounter Zone, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Route Fork (aka Split Path, Branch and Rejoin)
The path splits into two ways that rejoin later.
**Use:** choice without a second destination: easy vs. hard, fights vs. items
**Not for:** real choices of where to go next → Hub-and-Spoke
**Settings:** both ways visibly different · they rejoin before the next major place
**Combos:** Route Connector, Side Pocket, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Route Landmark (aka Route Feature)
The one memorable feature of a route: a bridge, a tower, a lake, a wreck.
**Use:** making each route easy to remember and talk about ("the bridge route")
**Settings:** one per route · visible from the route's entrance where possible
**Combos:** Route Connector, Landmark, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Safe Room (aka Save Room, Pre-Boss Room)
A guaranteed safe space, often with saving or healing, especially right before a boss.
**Use:** before bosses and after long dangerous stretches
**Settings:** before every boss · enemies can't follow in
**Combos:** Boss Gate, Rest Stop

### Sawtooth Pacing (aka Intensity Curve, Tension and Release)
Intensity rises in steps, drops for a breather, then rises higher than before.
**Use:** pacing fights and challenges through a level
**Settings:** a breather after every peak · each peak higher than the last · biggest peak near the end
**Combos:** Breather Room, Boss Gate, Super Mario Bros (VGLC)

### Seen-But-Locked Item (aka Visible Unreachable Item, Promise of Return)
Loot the player can see but not reach yet: across water, behind a tree, on a high ledge.
**Use:** planting a reason to come back after getting a new ability
**Settings:** the obstacle hints at the ability that solves it
**Combos:** Ability Gate, Ability Re-Opening, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Shortcut Loop (aka Shortcut, Loop-Back, Unlockable Shortcut)
A long path out ends at a one-way door, lift or drop that opens straight back to an earlier hub.
**Use:** rewarding deep exploration; removing backtracking
**Not for:** linear levels with no return trip
**Settings:** opens from the far side only · visible from the near side first, so it's recognised when it opens
**Combos:** Hub-and-Spoke, One-Way Ledge, Commitment Drop

### Side Pocket (aka Optional Branch, Secret Nook)
A short optional branch off the main path that holds an item, secret or view.
**Use:** rewarding curiosity without slowing the main path
**Settings:** always worth the detour · no longer than a short walk
**Combos:** Dead-End Reward, Seen-But-Locked Item, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Sightline Break (aka Occluder, S-Bend, Airlock)
A bend, wall or ridge that blocks the view ahead.
**Use:** controlling reveals; letting the engine hide what's behind it
**Settings:** S-bend corridors, ridge crests and switchbacks · then reveal on the far side
**Combos:** Vista Reveal

### Soft Gate (aka Difficulty Gate, Level Gate)
An area the player can enter but probably shouldn't yet, because the enemies are much stronger.
**Use:** open worlds that still suggest an order; rewarding brave or skilled players
**Settings:** make the danger readable before it's deadly
**Combos:** Lock-and-Key

### Story Gate (aka Roadblock NPC, Event Gate)
A person or event blocks the way until a story beat has happened.
**Use:** holding the player in an area until they've done the important thing there
**Settings:** say clearly what's needed to pass · don't use it where a physical obstacle would make more sense
**Combos:** Gatehouse, Town Hub

### Switch Gate (aka Lever Door, Remote Switch)
A barrier opened by a switch somewhere else.
**Use:** puzzles about the space itself; connecting distant parts of a level
**Settings:** show the gate and the switch together if possible, or show the gate opening when the switch is hit
**Combos:** Lock-and-Key

### Themed Route (aka Gimmick Route, Mechanic Route)
A route built around one mechanic: a cycling road, a water route, a fog route, a hedge maze.
**Use:** variety across a world map; teaching or testing a mechanic
**Settings:** one mechanic per route · introduce it safely before testing it
**Combos:** Route Connector, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Town Hub (aka Town, Safe Hub)
A safe place where routes meet: heal, shop, story, and the next goal.
**Use:** reset tension between routes and caves; point the way onward
**Not for:** danger zones → Encounter Zone
**Settings:** heal + shop in every town · 2–4 exits · next goal visible or told on arrival
**Combos:** Route Connector, Story Gate, Gatehouse, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Trainer Line-of-Sight (aka Sightline Trigger, Vision Cone Enemy)
Fixed enemies who engage when the player steps into their straight line of view.
**Use:** turning paths into readable puzzles of which fights to take
**Settings:** the line is visible or easy to guess · at least some fights avoidable by routing around
**Combos:** Encounter Zone, Shadowcasting, Pokémon Red-Blue - Maps, Pokémon Ruby-Sapphire-Emerald - Maps

### Vista Reveal (aka Vista, Reveal)
Show the player a distant goal before they can reach it, framed so it reads instantly.
**Use:** entering a new region; foreshadowing the next destination
**Combos:** Route Landmark

### Weenie (aka Visual Magnet, Disney Weenie)
A tall, distinctive structure that draws players toward it from far away (a Disney theme park term).
**Use:** pulling players across open areas; giving a region a goal
**Settings:** visible from most of the area it serves
**Combos:** Landmark, Vista Reveal

## Algorithms

### Accretion Growth (aka Accretion, Feature Growth, Room Accretion)
Start with one room and keep attaching new rooms or corridors to open walls where they fit.
**Use:** sprawling crypts and buildings that grow outward naturally
**Not for:** layouts that need loops; it only makes trees unless you add connections → Delaunay MST Loops
**Settings:** test the fit before carving · add a door at every join · stop at a room count or area budget
**Combos:** Weighted A-Star Corridors

### Autotiling (aka Bitmask Tiling, Blob Tileset, Marching Squares)
Pick each tile's art from which of its neighbours are the same terrain.
**Use:** clean edges between terrain types, walls, water borders
**Settings:** 4-bit (16 tiles) for simple edges · 8-bit with corners (47 tiles) for smooth blobs
**Combos:** Wave Function Collapse

### Binary Space Partitioning (aka BSP)
Recursively split a rectangle; one room per leaf; connect sibling rooms.
**Use:** rectangular rooms and corridors
**Not for:** organic caves → Drunkard's Walk
**Settings:** cut at 30–70% of the span · force the cut direction when aspect ≥ 1.25 · stop at min size or max depth
**Combos:** Wave Function Collapse

### Cellular Automata (aka CA, Cave Smoothing, 4-5 Rule)
Turn random noise into smooth natural cave shapes by repeatedly applying a neighbour rule.
**Use:** organic caves, cleaning up rough carved areas
**Not for:** built rooms and corridors → Binary Space Partitioning
**Settings:** start 45% wall · a cell becomes wall if ≥ 5 of its 8 neighbours are walls, else floor · 4–6 passes · then keep only the largest connected area (Flood Fill)
**Combos:** Drunkard's Walk, Flood Fill

### Delaunay MST Loops (aka TinyKeep Method, MST with Loops)
Connect room centres with a Delaunay triangulation, keep a minimum spanning tree, then add some edges back as loops.
**Use:** connecting scattered rooms with mostly-tree structure plus a few loops
**Settings:** add back 10–20% of the removed edges · corridors along the kept edges
**Combos:** Voronoi, Weighted A-Star Corridors

### Dijkstra Map (aka Distance Field, Flow Field)
A grid where each cell stores its distance from one or more sources.
**Use:** enemy chase and flee, placing harder things further from the start, finding chokepoints
**Settings:** sources at 0, flood outward · flee map = chase map × −1.2, then re-smooth
**Combos:** Key-Aware Solvability Check

### Drunkard's Walk (aka Random Walk, Drunkard Walk)
A digger wanders randomly through solid rock, carving floor as it goes.
**Use:** winding natural caves and mines
**Not for:** rooms and corridors → BSP
**Settings:** stop at 35–50% floor · turn chance 40% per step · restart from carved floor after 400 steps · keep 2 tiles from edges

```
pos = center
while floor_ratio() < target:
    carve(pos); pos += dir
    if random() < 0.4: dir = random_direction()
    if steps > 400 or near_edge(pos): pos = random_floor_tile()
```
**Combos:** Cellular Automata

### Flood Fill (aka Connected Components)
Spread from a cell to every connected cell of the same kind.
**Use:** finding separate areas, removing unreachable pockets, checking connectivity
**Settings:** 4-way connectivity for walkable checks unless diagonal moves are allowed
**Combos:** Cellular Automata

### Graph Grammar (aka Mission Graph, Graph Rewriting, Dormans Grammar)
Build the progression first as a graph, then expand it with rewrite rules (a step becomes key → lock, a path becomes a loop).
**Use:** dungeons and worlds where order matters: locks, keys, loops, shortcuts
**Not for:** the physical shapes; place the graph into space afterwards
**Settings:** design the graph before any geometry · run Key-Aware Solvability Check on the result
**Combos:** Lock-and-Key, Cyclic Dungeon, Key-Aware Solvability Check

### Jittered Grid (aka Stratified Sampling, Jittered Sampling)
One point per grid cell, nudged randomly inside its cell.
**Use:** orchards, market stalls, plots, cover that should look planned but not perfect
**Not for:** wild natural scatter → Poisson Disk Sampling
**Settings:** cell size s · jitter j from 0 (grid) to 1 (anywhere in the cell) · offset up to ±j·s/2
**Combos:** Poisson Disk Sampling

### Key-Aware Solvability Check (aka Solvability Check, Key BFS, Softlock Check)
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
**Combos:** Lock-and-Key, Graph Grammar, Softlock Checker, The Legend of Zelda - Dungeon Graphs (VGLC), Zelda - A Link to the Past - Dungeon Graphs (VGLC)

### L-System (aka Lindenmayer System)
Grow branching shapes by repeatedly rewriting a string with rules, then drawing it.
**Use:** roads, rivers, branching paths, plants
**Not for:** room layouts → Binary Space Partitioning
**Settings:** 3–6 iterations · drop branches that cross existing geometry or water
**Combos:** Noise Heightmap

### Lloyd Relaxation (aka Lloyd's Algorithm, Voronoi Relaxation)
Make Voronoi regions more even by moving each seed to the centre of its region and rebuilding.
**Use:** evening out region sizes; tidy town blocks
**Not for:** keeping an organic, uneven look; use 0–1 passes there
**Settings:** 1–3 passes · more passes in town centres, fewer at the edges
**Combos:** Voronoi

### Noise Heightmap (aka Perlin Noise, Simplex Noise, fBm, Fractal Noise)
Layered smooth noise turned into terrain height; thresholds become water, land, hills and mountains.
**Use:** natural terrain, coastlines, biome masks
**Not for:** designed progression or roads → Graph Grammar
**Settings:** 4–6 octaves · each octave double the frequency, half the strength · multiply by a radial falloff for islands · pick thresholds by percentile, not raw value
**Combos:** Voronoi, Flood Fill

### Poisson Disk Sampling (aka Poisson Disk, Blue Noise, Bridson)
Scatter points with a guaranteed minimum gap; no clumps, no holes.
**Use:** trees, rocks, props, cover, spawn points
**Not for:** neat rows or orchards → Jittered Grid
**Settings:** min gap r · 30 candidates per point · grid cell r/√2
**Combos:** Voronoi, Lloyd Relaxation

### Rooms and Mazes (aka Room and Maze, Nystrom Dungeon)
Place rooms, fill all the space between them with maze corridors, connect, then remove dead ends.
**Use:** classic roguelike dungeons with winding corridors
**Not for:** readable, designed layouts → Lock-and-Key
**Settings:** odd-sized rooms on odd coordinates · 10–15% chance of an extra door between regions · remove most dead ends afterwards
**Combos:** Flood Fill

### Shadowcasting (aka Recursive Shadowcasting, Field of View, FOV)
Work out which tiles are visible from a point by sweeping shadows through eight octants.
**Use:** fog of war, enemy sight, checking sightlines and blind corners
**Settings:** symmetric version, so if A sees B then B sees A
**Combos:** Trainer Line-of-Sight

### Solution-Path Room Grid (aka Spelunky Generation, Room Template Grid)
A small grid of rooms with a random guaranteed path from entrance to exit; each room is a hand-made template matching its exits.
**Use:** procedural levels that always work but still feel hand-made
**Settings:** 4×4 grid · path from the top row to the bottom row · templates per exit combination · off-path rooms filled with optional templates
**Combos:** Spelunky

### Voronoi (aka Voronoi Diagram, Voronoi Regions)
Split space into regions, each holding every point nearest to one seed.
**Use:** biomes, kingdoms, districts, irregular plots
**Not for:** grid rooms → Binary Space Partitioning
**Settings:** seeds from Poisson Disk Sampling for even sizes · use the Delaunay dual for which regions touch · weld vertices closer than a small tolerance
**Combos:** Lloyd Relaxation, Poisson Disk Sampling, Delaunay MST Loops

### Wave Function Collapse (aka WFC)
Fill a grid with tiles that obey adjacency rules: collapse the most constrained cell, propagate, repeat.
**Use:** tile-level detail that must fit together: walls, trim, buildings, decoration
**Not for:** big-picture structure or guaranteed progression → Graph Grammar
**Settings:** pick the lowest-entropy cell · weight tiles by frequency · on a contradiction, restart or backtrack · run it on a finished layout, never to decide the layout
**Combos:** Binary Space Partitioning, Autotiling

### Weighted A-Star Corridors (aka Corridor Pathfinding, Weighted A*, A* Corridors)
Carve corridors with A* using costs that favour reusing existing corridors.
**Use:** connecting placed rooms with clean, shared hallways and natural T-junctions
**Settings:** existing corridor = cheap · rock = medium, plus a turn penalty · room interiors = very expensive, so corridors enter through walls
**Combos:** Binary Space Partitioning, Accretion Growth

## Game Examples

### Breath of the Wild (aka BotW, Zelda BotW)
Open world guided by towers, landmarks, and terrain shaped like triangles that hide what's behind them until you crest them.
**Point at it for:** "an open world that pulls you toward things you can see"
**Combos:** Open World Region, Weenie, Sightline Break

### Dark Souls - Lordran (aka Dark Souls, Lordran)
Interconnected zones that keep unlocking shortcuts back to the Firelink Shrine hub.
**Point at it for:** "levels that fold back on themselves"
**Combos:** Souls-Style Interconnected Zone, Shortcut Loop

### Dead Cells
Hand-designed room pieces stitched together by a procedural framework that follows a designed layout per biome.
**Point at it for:** "procedural layouts with hand-made combat rooms"
**Combos:** Roguelike Floor

### Half-Life 2 (aka HL2)
A linear journey that teaches each mechanic through the environment, then tests it, with no tutorials.
**Point at it for:** "teaching through the level instead of text"
**Combos:** Kishōtenketsu, Environmental Storytelling

### Hitman - Sapienza (aka Hitman 2016, Sapienza)
A dense sandbox town with many routes, disguises and ways into every key area.
**Point at it for:** "one big space with many ways to reach each goal"
**Combos:** Flanking Route

### Hollow Knight (aka Hallownest)
A huge interconnected underground world; the map for each area must be bought, so players explore partly blind.
**Point at it for:** "exploration where getting a little lost is part of it"
**Combos:** Metroidvania Dungeon, Shortcut Loop

### Pokémon Red-Blue - Kanto (aka Kanto, Pokémon Red, Pokémon Blue)
Towns linked by routes and caves; progress gated by badges, HM abilities, items, and story events.
**Point at it for:** "a world map where abilities open the way forward"
**Combos:** Monster-Collector Region, Pokémon-Style Route, Pokémon Red-Blue - Maps

### Spelunky
Each level is a small grid of hand-made room templates along a random guaranteed path.
**Point at it for:** "procedural levels that still feel hand-made"
**Combos:** Solution-Path Room Grid, Roguelike Floor

### Super Metroid (aka Metroid)
One interconnected world where each new ability opens paths in areas already visited.
**Point at it for:** "a world that opens up as you get new abilities"
**Combos:** Metroidvania Dungeon, Ability Re-Opening

### Zelda - A Link to the Past (aka A Link to the Past, ALttP)
Dungeons built around small keys, one big key, one new item, and a boss; a Light World and Dark World on the same map.
**Point at it for:** "dungeons where the new item opens the way to the boss"
**Combos:** Zelda-Style Dungeon, Lock-and-Key, Key Gate, Zelda - A Link to the Past - Dungeon Graphs (VGLC)

## Game Layout Data

### Doom (VGLC)
Every map of Doom (1993) as a top-down tile grid.
**Point at it for:** non-linear combat maps: keycard doors, loops, secrets, teleporters
**Format:** Text grid, one row per line, seen from above.
**Legend:**

| Symbol | Meaning |
|---|---|
| `-` | empty, out of bounds |
| `X` | solid, wall |
| `.` | floor, walkable |
| `,` | floor, walkable, stairs |
| `E` | enemy, walkable |
| `W` | weapon, walkable |
| `A` | ammo, walkable |
| `H` | health, armor, walkable |
| `B` | explosive barrel, walkable |
| `K` | key, walkable |
| `<` | start, walkable |
| `T` | teleport, walkable, destination |
| `:` | decorative, walkable |
| `L` | door, locked |
| `t` | teleport, source, activatable |
| `+` | door, walkable, activatable |
| `>` | exit, activatable |

**Files (36):**

- [E1M1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M1.txt) (89×144)
- [E1M2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M2.txt) (123×167)
- [E1M3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M3.txt) (96×133)
- [E1M4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M4.txt) (88×117)
- [E1M5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M5.txt) (102×125)
- [E1M6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M6.txt) (150×181)
- [E1M7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M7.txt) (108×127)
- [E1M8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M8.txt) (224×208)
- [E1M9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E1M9.txt) (101×107)
- [E2M1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M1.txt) (63×81)
- [E2M2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M2.txt) (163×101)
- [E2M3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M3.txt) (80×112)
- [E2M4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M4.txt) (119×123)
- [E2M5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M5.txt) (117×135)
- [E2M6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M6.txt) (157×104)
- [E2M7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M7.txt) (91×125)
- [E2M8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M8.txt) (159×99)
- [E2M9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E2M9.txt) (61×113)
- [E3M1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M1.txt) (137×73)
- [E3M2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M2.txt) (137×91)
- [E3M3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M3.txt) (95×111)
- [E3M4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M4.txt) (120×131)
- [E3M5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M5.txt) (145×151)
- [E3M6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M6.txt) (213×213)
- [E3M7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M7.txt) (121×117)
- [E3M8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M8.txt) (126×117)
- [E3M9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E3M9.txt) (183×177)
- [E4M1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M1.txt) (35×69)
- [E4M2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M2.txt) (84×70)
- [E4M3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M3.txt) (139×151)
- [E4M4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M4.txt) (79×89)
- [E4M5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M5.txt) (108×126)
- [E4M6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M6.txt) (91×138)
- [E4M7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M7.txt) (122×97)
- [E4M8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M8.txt) (143×116)
- [E4M9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/doom-vglc/E4M9.txt) (144×73)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Cyclic Dungeon, Key Gate

### Pokémon Red-Blue - Maps
Every map of Pokémon Red and Blue (Game Boy, 1996), Kanto, as step grids: towns, routes, caves, gyms and buildings, with grass, water, ledges, Cut trees, boulders, trainers, items and warps marked.
**Point at it for:** routes and towns; how the region is gated by Cut, Surf and Strength; trainer and item placement along a route
**Format:** one text file per map. The first lines are a header: name, size, the maps it connects to (with the offset along the shared edge, in steps), and where each warp leads. Then the grid: one character per step (one 16×16 px square, the distance the player moves per button press), `(x,y)` counted from the top-left, starting at 0.
**Legend:**

| Symbol | Meaning |
|---|---|
| `#` | blocked (wall, tree, building, rock face, furniture) |
| `.` | walkable ground |
| `"` | tall grass: wild encounters |
| `~` | water: needs Surf |
| `W` | waterfall: needs Waterfall (Emerald only) |
| `v` | ledge: jump down (south) only |
| `<` | ledge: jump west only |
| `>` | ledge: jump east only |
| `^` | ledge: jump north only (Emerald only) |
| `*` | ice (Emerald only) |
| `C` | small tree: needs Cut |
| `R` | cracked rock: needs Rock Smash (Emerald only) |
| `B` | boulder: needs Strength |
| `D` | warp: door, stairs, ladder, cave mouth or exit mat (see the warp list in the file's header) |
| `S` | sign |
| `T` | trainer |
| `N` | other person or creature |
| `i` | item ball |

Caves and similar maps have wild encounters on every floor step, so they show `.` there, not `"`.

**Whole region:** [kanto-overworld](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/pokemon-red-blue-maps/_kanto-overworld.txt) (340×360): all outdoor maps stitched together in their real positions.

**Maps (223):** each is at `https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/pokemon-red-blue-maps/<Name>.txt`

- **Towns and cities** (11): CeladonCity, CeruleanCity, CinnabarIsland, FuchsiaCity, IndigoPlateau, LavenderTown, PalletTown, PewterCity, SaffronCity, VermilionCity, ViridianCity
- **Routes** (25): Route1, Route2, Route3, Route4, Route5, Route6, Route7, Route8, Route9, Route10, Route11, Route12, Route13, Route14, Route15, Route16, Route17, Route18, Route19, Route20, Route21, Route22, Route23, Route24, Route25
- **Caves, forests and dungeons** (64): CeruleanCave1F, CeruleanCave2F, CeruleanCaveB1F, DiglettsCave, MtMoon1F, MtMoonB1F, MtMoonB2F, MtMoonPokecenter, PokemonMansion1F, PokemonMansion2F, PokemonMansion3F, PokemonMansionB1F, PokemonTower1F, PokemonTower2F, PokemonTower3F, PokemonTower4F, PokemonTower5F, PokemonTower6F, PokemonTower7F, PowerPlant, RockTunnel1F, RockTunnelB1F, RockTunnelPokecenter, RocketHideoutB1F, RocketHideoutB2F, RocketHideoutB3F, RocketHideoutB4F, RocketHideoutElevator, SSAnne1F, SSAnne1FRooms, SSAnne2F, SSAnne2FRooms, SSAnne3F, SSAnneB1F, SSAnneB1FRooms, SSAnneBow, SSAnneCaptainsRoom, SSAnneKitchen, SafariZoneCenter, SafariZoneEast, SafariZoneNorth, SafariZoneWest, SeafoamIslands1F, SeafoamIslandsB1F, SeafoamIslandsB2F, SeafoamIslandsB3F, SeafoamIslandsB4F, SilphCo1F, SilphCo2F, SilphCo3F, SilphCo4F, SilphCo5F, SilphCo6F, SilphCo7F, SilphCo8F, SilphCo9F, SilphCo10F, SilphCo11F, UndergroundPathNorthSouth, UndergroundPathWestEast, VictoryRoad1F, VictoryRoad2F, VictoryRoad3F, ViridianForest
- **Gyms** (9): CeladonGym, CeruleanGym, CinnabarGym, FightingDojo, FuchsiaGym, PewterGym, SaffronGym, VermilionGym, ViridianGym
- **Elite Four** (6): AgathasRoom, BrunosRoom, ChampionsRoom, HallOfFame, LancesRoom, LoreleisRoom
- **Buildings and other interiors** (108): BikeShop, BillsHouse, BluesHouse, CeladonChiefHouse, CeladonDiner, CeladonHotel, CeladonMansion1F, CeladonMansion2F, CeladonMansion3F, CeladonMansionRoof, CeladonMansionRoofHouse, CeladonMart1F, CeladonMart2F, CeladonMart3F, CeladonMart4F, CeladonMart5F, CeladonMartElevator, CeladonMartRoof, CeladonPokecenter, CeruleanBadgeHouse, CeruleanMart, CeruleanPokecenter, CeruleanTradeHouse, CeruleanTrashedHouse, CinnabarLab, CinnabarLabFossilRoom, CinnabarLabMetronomeRoom, CinnabarLabTradeRoom, CinnabarMart, CinnabarPokecenter, Colosseum, CopycatsHouse1F, CopycatsHouse2F, Daycare, DiglettsCaveRoute2, DiglettsCaveRoute11, FuchsiaBillsGrandpasHouse, FuchsiaGoodRodHouse, FuchsiaMart, FuchsiaMeetingRoom, FuchsiaPokecenter, GameCorner, GameCornerPrizeRoom, IndigoPlateauLobby, LavenderCuboneHouse, LavenderMart, LavenderPokecenter, MrFujisHouse, MrPsychicsHouse, Museum1F, Museum2F, NameRatersHouse, OaksLab, PewterMart, PewterNidoranHouse, PewterPokecenter, PewterSpeechHouse, PokemonFanClub, RedsHouse1F, RedsHouse2F, Route2Gate, Route2TradeHouse, Route5Gate, Route6Gate, Route7Gate, Route8Gate, Route11Gate1F, Route11Gate2F, Route12Gate1F, Route12Gate2F, Route12SuperRodHouse, Route15Gate1F, Route15Gate2F, Route16FlyHouse, Route16Gate1F, Route16Gate2F, Route18Gate1F, Route18Gate2F, Route22Gate, SafariZoneCenterRestHouse, SafariZoneEastRestHouse, SafariZoneGate, SafariZoneNorthRestHouse, SafariZoneSecretHouse, SafariZoneWestRestHouse, SaffronMart, SaffronPidgeyHouse, SaffronPokecenter, SilphCoElevator, TradeCenter, UndergroundPathRoute5, UndergroundPathRoute6, UndergroundPathRoute7, UndergroundPathRoute7Copy, UndergroundPathRoute8, VermilionDock, VermilionMart, VermilionOldRodHouse, VermilionPidgeyHouse, VermilionPokecenter, VermilionTradeHouse, ViridianForestNorthGate, ViridianForestSouthGate, ViridianMart, ViridianNicknameHouse, ViridianPokecenter, ViridianSchoolHouse, WardensHouse

**Source:** converted from the community disassembly [pret/pokered](https://github.com/pret/pokered) (no license). The maps belong to Game Freak / Nintendo.
**Combos:** Pokémon Red-Blue - Kanto, Pokémon-Style Route, Monster-Collector Region, Ability Gate

### Pokémon Ruby-Sapphire-Emerald - Maps
Every map of Pokémon Emerald (Game Boy Advance, 2004), Hoenn, as step grids. Ruby and Sapphire (2002) use almost the same maps; Emerald adds the Battle Frontier and changes a few areas.
**Point at it for:** routes and towns; sea routes and Dive; how the region is gated by Cut, Rock Smash, Strength, Surf and Waterfall
**Format:** one text file per map. The first lines are a header: name, size, the maps it connects to (with the offset along the shared edge, in steps), and where each warp leads. Then the grid: one character per step (one 16×16 px square, the distance the player moves per button press), `(x,y)` counted from the top-left, starting at 0.
**Legend:**

| Symbol | Meaning |
|---|---|
| `#` | blocked (wall, tree, building, rock face, furniture) |
| `.` | walkable ground |
| `"` | tall grass: wild encounters |
| `~` | water: needs Surf |
| `W` | waterfall: needs Waterfall (Emerald only) |
| `v` | ledge: jump down (south) only |
| `<` | ledge: jump west only |
| `>` | ledge: jump east only |
| `^` | ledge: jump north only (Emerald only) |
| `*` | ice (Emerald only) |
| `C` | small tree: needs Cut |
| `R` | cracked rock: needs Rock Smash (Emerald only) |
| `B` | boulder: needs Strength |
| `D` | warp: door, stairs, ladder, cave mouth or exit mat (see the warp list in the file's header) |
| `S` | sign |
| `T` | trainer |
| `N` | other person or creature |
| `i` | item ball |

Caves and similar maps have wild encounters on every floor step, so they show `.` there, not `"`.

**Whole region:** [hoenn-overworld](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/pokemon-ruby-sapphire-emerald-maps/_hoenn-overworld.txt) (800×383): all outdoor maps stitched together in their real positions (40 overlapping steps, where two maps claim the same square; the first map placed wins).

**Maps (518):** each is at `https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/pokemon-ruby-sapphire-emerald-maps/<Name>.txt`

- **Towns and cities** (16): DewfordTown, EverGrandeCity, FallarborTown, FortreeCity, LavaridgeTown, LilycoveCity, LittlerootTown, MauvilleCity, MossdeepCity, OldaleTown, PacifidlogTown, PetalburgCity, RustboroCity, SlateportCity, SootopolisCity, VerdanturfTown
- **Routes** (41): BattleFrontier_OutsideEast, BattleFrontier_OutsideWest, JaggedPass, MtChimney, MtPyre_Exterior, MtPyre_Summit, PetalburgWoods, Route101, Route102, Route103, Route104, Route104_Prototype, Route105, Route106, Route107, Route108, Route109, Route110, Route111, Route112, Route113, Route114, Route115, Route116, Route117, Route118, Route119, Route120, Route121, Route122, Route123, SafariZone_North, SafariZone_Northeast, SafariZone_Northwest, SafariZone_South, SafariZone_Southeast, SafariZone_Southwest, SkyPillar_Outside, SkyPillar_Top, SouthernIsland_Exterior, SouthernIsland_Interior
- **Sea routes** (11): Route124, Route125, Route126, Route127, Route128, Route129, Route130, Route131, Route132, Route133, Route134
- **Caves and dungeons** (105): AbandonedShip_CaptainsOffice, AbandonedShip_Corridors_1F, AbandonedShip_Corridors_B1F, AbandonedShip_Deck, AbandonedShip_HiddenFloorCorridors, AbandonedShip_HiddenFloorRooms, AbandonedShip_Room_B1F, AbandonedShip_Rooms2_1F, AbandonedShip_Rooms2_B1F, AbandonedShip_Rooms_1F, AbandonedShip_Rooms_B1F, AlteringCave, AncientTomb, AquaHideout_UnusedRubyMap1, AquaHideout_UnusedRubyMap2, AquaHideout_UnusedRubyMap3, ArtisanCave_1F, ArtisanCave_B1F, CaveOfOrigin_1F, CaveOfOrigin_B1F, CaveOfOrigin_Entrance, CaveOfOrigin_UnusedRubySapphireMap1, CaveOfOrigin_UnusedRubySapphireMap2, CaveOfOrigin_UnusedRubySapphireMap3, DesertRuins, DesertUnderpass, FieryPath, GraniteCave_1F, GraniteCave_B1F, GraniteCave_B2F, GraniteCave_StevensRoom, IslandCave, MagmaHideout_1F, MagmaHideout_2F_1R, MagmaHideout_2F_2R, MagmaHideout_2F_3R, MagmaHideout_3F_1R, MagmaHideout_3F_2R, MagmaHideout_3F_3R, MagmaHideout_4F, MarineCave_End, MarineCave_Entrance, MeteorFalls_1F_1R, MeteorFalls_1F_2R, MeteorFalls_B1F_1R, MeteorFalls_B1F_2R, MeteorFalls_StevensCave, MirageTower_1F, MirageTower_2F, MirageTower_3F, MirageTower_4F, NavelRock_B1F, NavelRock_Bottom, NavelRock_Down01, NavelRock_Down02, NavelRock_Down03, NavelRock_Down04, NavelRock_Down05, NavelRock_Down06, NavelRock_Down07, NavelRock_Down08, NavelRock_Down09, NavelRock_Down10, NavelRock_Down11, NavelRock_Entrance, NavelRock_Fork, NavelRock_Top, NavelRock_Up1, NavelRock_Up2, NavelRock_Up3, NavelRock_Up4, NewMauville_Entrance, NewMauville_Inside, RusturfTunnel, ScorchedSlab, SeafloorCavern_Entrance, SeafloorCavern_Room1, SeafloorCavern_Room2, SeafloorCavern_Room3, SeafloorCavern_Room4, SeafloorCavern_Room5, SeafloorCavern_Room6, SeafloorCavern_Room7, SeafloorCavern_Room8, SeafloorCavern_Room9, SealedChamber_InnerRoom, SealedChamber_OuterRoom, ShoalCave_HighTideEntranceRoom, ShoalCave_HighTideInnerRoom, ShoalCave_LowTideEntranceRoom, ShoalCave_LowTideIceRoom, ShoalCave_LowTideInnerRoom, ShoalCave_LowTideLowerRoom, ShoalCave_LowTideStairsRoom, SkyPillar_1F, SkyPillar_2F, SkyPillar_3F, SkyPillar_4F, SkyPillar_5F, SkyPillar_Entrance, TerraCave_End, TerraCave_Entrance, VictoryRoad_1F, VictoryRoad_B1F, VictoryRoad_B2F
- **Underwater (Dive)** (14): AbandonedShip_Underwater1, AbandonedShip_Underwater2, Underwater_MarineCave, Underwater_Route105, Underwater_Route124, Underwater_Route125, Underwater_Route126, Underwater_Route127, Underwater_Route128, Underwater_Route129, Underwater_Route134, Underwater_SeafloorCavern, Underwater_SealedChamber, Underwater_SootopolisCity
- **Buildings and other interiors** (307): AquaHideout_1F, AquaHideout_B1F, AquaHideout_B2F, BattleColosseum_2P, BattleColosseum_4P, BattleFrontier_BattleArenaBattleRoom, BattleFrontier_BattleArenaCorridor, BattleFrontier_BattleArenaLobby, BattleFrontier_BattleDomeBattleRoom, BattleFrontier_BattleDomeCorridor, BattleFrontier_BattleDomeLobby, BattleFrontier_BattleDomePreBattleRoom, BattleFrontier_BattleFactoryBattleRoom, BattleFrontier_BattleFactoryLobby, BattleFrontier_BattleFactoryPreBattleRoom, BattleFrontier_BattlePalaceBattleRoom, BattleFrontier_BattlePalaceCorridor, BattleFrontier_BattlePalaceLobby, BattleFrontier_BattlePikeCorridor, BattleFrontier_BattlePikeLobby, BattleFrontier_BattlePikeRoomFinal, BattleFrontier_BattlePikeRoomNormal, BattleFrontier_BattlePikeRoomWildMons, BattleFrontier_BattlePikeThreePathRoom, BattleFrontier_BattlePyramidFloor, BattleFrontier_BattlePyramidLobby, BattleFrontier_BattlePyramidTop, BattleFrontier_BattleTowerBattleRoom, BattleFrontier_BattleTowerCorridor, BattleFrontier_BattleTowerElevator, BattleFrontier_BattleTowerLobby, BattleFrontier_BattleTowerMultiBattleRoom, BattleFrontier_BattleTowerMultiCorridor, BattleFrontier_BattleTowerMultiPartnerRoom, BattleFrontier_ExchangeServiceCorner, BattleFrontier_Lounge1, BattleFrontier_Lounge2, BattleFrontier_Lounge3, BattleFrontier_Lounge4, BattleFrontier_Lounge5, BattleFrontier_Lounge6, BattleFrontier_Lounge7, BattleFrontier_Lounge8, BattleFrontier_Lounge9, BattleFrontier_Mart, BattleFrontier_PokemonCenter_1F, BattleFrontier_PokemonCenter_2F, BattleFrontier_RankingHall, BattleFrontier_ReceptionGate, BattleFrontier_ScottsHouse, BattlePyramidSquare01, BattlePyramidSquare02, BattlePyramidSquare03, BattlePyramidSquare04, BattlePyramidSquare05, BattlePyramidSquare06, BattlePyramidSquare07, BattlePyramidSquare08, BattlePyramidSquare09, BattlePyramidSquare10, BattlePyramidSquare11, BattlePyramidSquare12, BattlePyramidSquare13, BattlePyramidSquare14, BattlePyramidSquare15, BattlePyramidSquare16, BirthIsland_Exterior, BirthIsland_Harbor, ContestHall, ContestHallBeauty, ContestHallCool, ContestHallCute, ContestHallSmart, ContestHallTough, DewfordTown_Gym, DewfordTown_Hall, DewfordTown_House1, DewfordTown_House2, DewfordTown_PokemonCenter_1F, DewfordTown_PokemonCenter_2F, EverGrandeCity_ChampionsRoom, EverGrandeCity_DrakesRoom, EverGrandeCity_GlaciasRoom, EverGrandeCity_Hall1, EverGrandeCity_Hall2, EverGrandeCity_Hall3, EverGrandeCity_Hall4, EverGrandeCity_Hall5, EverGrandeCity_HallOfFame, EverGrandeCity_PhoebesRoom, EverGrandeCity_PokemonCenter_1F, EverGrandeCity_PokemonCenter_2F, EverGrandeCity_PokemonLeague_1F, EverGrandeCity_PokemonLeague_2F, EverGrandeCity_SidneysRoom, FallarborTown_BattleTentBattleRoom, FallarborTown_BattleTentCorridor, FallarborTown_BattleTentLobby, FallarborTown_CozmosHouse, FallarborTown_Mart, FallarborTown_MoveRelearnersHouse, FallarborTown_PokemonCenter_1F, FallarborTown_PokemonCenter_2F, FarawayIsland_Entrance, FarawayIsland_Interior, FortreeCity_DecorationShop, FortreeCity_Gym, FortreeCity_House1, FortreeCity_House2, FortreeCity_House3, FortreeCity_House4, FortreeCity_House5, FortreeCity_Mart, FortreeCity_PokemonCenter_1F, FortreeCity_PokemonCenter_2F, InsideOfTruck, LavaridgeTown_Gym_1F, LavaridgeTown_Gym_B1F, LavaridgeTown_HerbShop, LavaridgeTown_House, LavaridgeTown_Mart, LavaridgeTown_PokemonCenter_1F, LavaridgeTown_PokemonCenter_2F, LilycoveCity_ContestHall, LilycoveCity_ContestLobby, LilycoveCity_CoveLilyMotel_1F, LilycoveCity_CoveLilyMotel_2F, LilycoveCity_DepartmentStoreElevator, LilycoveCity_DepartmentStoreRooftop, LilycoveCity_DepartmentStore_1F, LilycoveCity_DepartmentStore_2F, LilycoveCity_DepartmentStore_3F, LilycoveCity_DepartmentStore_4F, LilycoveCity_DepartmentStore_5F, LilycoveCity_Harbor, LilycoveCity_House1, LilycoveCity_House2, LilycoveCity_House3, LilycoveCity_House4, LilycoveCity_LilycoveMuseum_1F, LilycoveCity_LilycoveMuseum_2F, LilycoveCity_MoveDeletersHouse, LilycoveCity_PokemonCenter_1F, LilycoveCity_PokemonCenter_2F, LilycoveCity_PokemonTrainerFanClub, LilycoveCity_UnusedMart, LittlerootTown_BrendansHouse_1F, LittlerootTown_BrendansHouse_2F, LittlerootTown_MaysHouse_1F, LittlerootTown_MaysHouse_2F, LittlerootTown_ProfessorBirchsLab, MauvilleCity_BikeShop, MauvilleCity_GameCorner, MauvilleCity_Gym, MauvilleCity_House1, MauvilleCity_House2, MauvilleCity_Mart, MauvilleCity_PokemonCenter_1F, MauvilleCity_PokemonCenter_2F, MossdeepCity_GameCorner_1F, MossdeepCity_GameCorner_B1F, MossdeepCity_Gym, MossdeepCity_House1, MossdeepCity_House2, MossdeepCity_House3, MossdeepCity_House4, MossdeepCity_Mart, MossdeepCity_PokemonCenter_1F, MossdeepCity_PokemonCenter_2F, MossdeepCity_SpaceCenter_1F, MossdeepCity_SpaceCenter_2F, MossdeepCity_StevensHouse, MtChimney_CableCarStation, MtPyre_1F, MtPyre_2F, MtPyre_3F, MtPyre_4F, MtPyre_5F, MtPyre_6F, NavelRock_Exterior, NavelRock_Harbor, OldaleTown_House1, OldaleTown_House2, OldaleTown_Mart, OldaleTown_PokemonCenter_1F, OldaleTown_PokemonCenter_2F, PacifidlogTown_House1, PacifidlogTown_House2, PacifidlogTown_House3, PacifidlogTown_House4, PacifidlogTown_House5, PacifidlogTown_PokemonCenter_1F, PacifidlogTown_PokemonCenter_2F, PetalburgCity_Gym, PetalburgCity_House1, PetalburgCity_House2, PetalburgCity_Mart, PetalburgCity_PokemonCenter_1F, PetalburgCity_PokemonCenter_2F, PetalburgCity_WallysHouse, RecordCorner, Route104_MrBrineysHouse, Route104_PrettyPetalFlowerShop, Route104_PrototypePrettyPetalFlowerShop, Route109_SeashoreHouse, Route110_SeasideCyclingRoadNorthEntrance, Route110_SeasideCyclingRoadSouthEntrance, Route110_TrickHouseCorridor, Route110_TrickHouseEnd, Route110_TrickHouseEntrance, Route110_TrickHousePuzzle1, Route110_TrickHousePuzzle2, Route110_TrickHousePuzzle3, Route110_TrickHousePuzzle4, Route110_TrickHousePuzzle5, Route110_TrickHousePuzzle6, Route110_TrickHousePuzzle7, Route110_TrickHousePuzzle8, Route111_OldLadysRestStop, Route111_WinstrateFamilysHouse, Route112_CableCarStation, Route113_GlassWorkshop, Route114_FossilManiacsHouse, Route114_FossilManiacsTunnel, Route114_LanettesHouse, Route116_TunnelersRestHouse, Route117_PokemonDayCare, Route119_House, Route119_WeatherInstitute_1F, Route119_WeatherInstitute_2F, Route121_SafariZoneEntrance, Route123_BerryMastersHouse, Route124_DivingTreasureHuntersHouse, RustboroCity_CuttersHouse, RustboroCity_DevonCorp_1F, RustboroCity_DevonCorp_2F, RustboroCity_DevonCorp_3F, RustboroCity_Flat1_1F, RustboroCity_Flat1_2F, RustboroCity_Flat2_1F, RustboroCity_Flat2_2F, RustboroCity_Flat2_3F, RustboroCity_Gym, RustboroCity_House1, RustboroCity_House2, RustboroCity_House3, RustboroCity_Mart, RustboroCity_PokemonCenter_1F, RustboroCity_PokemonCenter_2F, RustboroCity_PokemonSchool, SSTidalCorridor, SSTidalLowerDeck, SSTidalRooms, SafariZone_RestHouse, SlateportCity_BattleTentBattleRoom, SlateportCity_BattleTentCorridor, SlateportCity_BattleTentLobby, SlateportCity_Harbor, SlateportCity_House, SlateportCity_Mart, SlateportCity_NameRatersHouse, SlateportCity_OceanicMuseum_1F, SlateportCity_OceanicMuseum_2F, SlateportCity_PokemonCenter_1F, SlateportCity_PokemonCenter_2F, SlateportCity_PokemonFanClub, SlateportCity_SternsShipyard_1F, SlateportCity_SternsShipyard_2F, SootopolisCity_Gym_1F, SootopolisCity_Gym_B1F, SootopolisCity_House1, SootopolisCity_House2, SootopolisCity_House3, SootopolisCity_House4, SootopolisCity_House5, SootopolisCity_House6, SootopolisCity_House7, SootopolisCity_LotadAndSeedotHouse, SootopolisCity_Mart, SootopolisCity_MysteryEventsHouse_1F, SootopolisCity_MysteryEventsHouse_B1F, SootopolisCity_PokemonCenter_1F, SootopolisCity_PokemonCenter_2F, TradeCenter, TrainerHill_1F, TrainerHill_2F, TrainerHill_3F, TrainerHill_4F, TrainerHill_Elevator, TrainerHill_Entrance, TrainerHill_Roof, UnionRoom, UnusedContestHall1, UnusedContestHall2, UnusedContestHall3, UnusedContestHall4, UnusedContestHall5, UnusedContestHall6, VerdanturfTown_BattleTentBattleRoom, VerdanturfTown_BattleTentCorridor, VerdanturfTown_BattleTentLobby, VerdanturfTown_FriendshipRatersHouse, VerdanturfTown_House, VerdanturfTown_Mart, VerdanturfTown_PokemonCenter_1F, VerdanturfTown_PokemonCenter_2F, VerdanturfTown_WandasHouse
- **Secret bases** (24): SecretBase_BlueCave1, SecretBase_BlueCave2, SecretBase_BlueCave3, SecretBase_BlueCave4, SecretBase_BrownCave1, SecretBase_BrownCave2, SecretBase_BrownCave3, SecretBase_BrownCave4, SecretBase_RedCave1, SecretBase_RedCave2, SecretBase_RedCave3, SecretBase_RedCave4, SecretBase_Shrub1, SecretBase_Shrub2, SecretBase_Shrub3, SecretBase_Shrub4, SecretBase_Tree1, SecretBase_Tree2, SecretBase_Tree3, SecretBase_Tree4, SecretBase_YellowCave1, SecretBase_YellowCave2, SecretBase_YellowCave3, SecretBase_YellowCave4

**Source:** converted from the community disassembly [pret/pokeemerald](https://github.com/pret/pokeemerald) (no license). The maps belong to Game Freak / Nintendo.
**Combos:** Pokémon-Style Route, Monster-Collector Region, Ability Gate

### Super Mario Bros (VGLC)
Levels of Super Mario Bros. (NES, 1985) as side-on tile grids, one character per tile, read left to right.
**Point at it for:** side-scrolling platformer pacing: gaps, pipes, enemies, blocks, coins
**Format:** Text grid, one row per line; the top row is the sky, the bottom row is the ground.
**Legend:**

| Symbol | Meaning |
|---|---|
| `X` | solid, ground |
| `S` | solid, breakable |
| `-` | passable, empty |
| `?` | solid, question block, full question block |
| `Q` | solid, question block, empty question block |
| `E` | enemy, damaging, hazard, moving |
| `<` | solid, top-left pipe, pipe |
| `>` | solid, top-right pipe, pipe |
| `[` | solid, left pipe, pipe |
| `]` | solid, right pipe, pipe |
| `o` | coin, collectable, passable |
| `B` | Cannon top, cannon, solid, hazard |
| `b` | Cannon bottom, cannon, solid |

**Files (15):**

- [mario-1-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-1-1.txt) (202×14)
- [mario-1-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-1-2.txt) (158×14)
- [mario-1-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-1-3.txt) (150×14)
- [mario-2-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-2-1.txt) (197×14)
- [mario-3-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-3-1.txt) (197×14)
- [mario-3-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-3-3.txt) (149×14)
- [mario-4-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-4-1.txt) (222×14)
- [mario-4-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-4-2.txt) (187×14)
- [mario-5-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-5-1.txt) (198×14)
- [mario-5-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-5-3.txt) (150×14)
- [mario-6-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-6-1.txt) (184×14)
- [mario-6-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-6-2.txt) (215×14)
- [mario-6-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-6-3.txt) (165×14)
- [mario-7-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-7-1.txt) (176×14)
- [mario-8-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-vglc/mario-8-1.txt) (373×14)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Sawtooth Pacing, Kishōtenketsu

### Super Mario Bros 2 (Japan) (VGLC)
Levels of the Japanese Super Mario Bros. 2 (Famicom Disk System, 1986, later sold as The Lost Levels) as side-on tile grids.
**Point at it for:** harder platforming built from the same pieces as Super Mario Bros
**Format:** Text grid, one row per line; same symbols as Super Mario Bros.
**Legend:**

| Symbol | Meaning |
|---|---|
| `X` | solid, ground |
| `S` | solid, breakable |
| `-` | passable, empty |
| `?` | solid, question block, full question block |
| `Q` | solid, question block, empty question block |
| `E` | enemy, damaging, hazard, moving |
| `<` | solid, top-left pipe, pipe |
| `>` | solid, top-right pipe, pipe |
| `[` | solid, left pipe, pipe |
| `]` | solid, right pipe, pipe |
| `o` | coin, collectable, passable |

**Files (22):**

- [SuperMarioBros2(J)-World1-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World1-1.txt) (183×12)
- [SuperMarioBros2(J)-World1-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World1-2.txt) (223×14)
- [SuperMarioBros2(J)-World1-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World1-3.txt) (165×15)
- [SuperMarioBros2(J)-World2-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World2-1.txt) (226×15)
- [SuperMarioBros2(J)-World2-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World2-2.txt) (257×14)
- [SuperMarioBros2(J)-World2-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World2-3.txt) (172×14)
- [SuperMarioBros2(J)-World3-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World3-1.txt) (180×16)
- [SuperMarioBros2(J)-World3-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World3-3.txt) (182×15)
- [SuperMarioBros2(J)-World4-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World4-1.txt) (193×15)
- [SuperMarioBros2(J)-World4-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World4-2.txt) (201×14)
- [SuperMarioBros2(J)-World4-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World4-3.txt) (180×14)
- [SuperMarioBros2(J)-World5-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World5-1.txt) (363×14)
- [SuperMarioBros2(J)-World5-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World5-2.txt) (172×15)
- [SuperMarioBros2(J)-World6-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World6-1.txt) (244×15)
- [SuperMarioBros2(J)-World6-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World6-3.txt) (213×13)
- [SuperMarioBros2(J)-World8-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-World8-1.txt) (209×15)
- [SuperMarioBros2(J)-WorldA-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldA-1.txt) (219×14)
- [SuperMarioBros2(J)-WorldA-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldA-3.txt) (160×15)
- [SuperMarioBros2(J)-WorldB-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldB-1.txt) (191×14)
- [SuperMarioBros2(J)-WorldB-3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldB-3.txt) (204×15)
- [SuperMarioBros2(J)-WorldC-2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldC-2.txt) (189×15)
- [SuperMarioBros2(J)-WorldD-1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-japan-vglc/SuperMarioBros2(J)-WorldD-1.txt) (193×15)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Sawtooth Pacing, Super Mario Bros (VGLC)

### Super Mario Bros 2 (VGLC)
Levels of Super Mario Bros. 2 (NES, 1988, the US release) as side-on tile grids, each with and without enemies.
**Point at it for:** platforming that also climbs vertically, with digging and carried items
**Format:** Text grid, one row per line. `mario_n.txt` has enemies, `mario_n_no_enemies.txt` doesn't.
**Legend:**

VGLC gives no legend for this game. Symbols used: `#` `-` `?` `B` `P` `p` (both versions) and `c` `e` `g` (only with enemies, so probably enemy types). `-` is empty space.

**Files (32):**

- [mario_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_1.txt) (188×13)
- [mario_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_2.txt) (180×13)
- [mario_3](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_3.txt) (192×13)
- [mario_4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_4.txt) (200×13)
- [mario_5](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_5.txt) (216×13)
- [mario_6](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_6.txt) (192×13)
- [mario_7](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_7.txt) (192×13)
- [mario_8](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_8.txt) (176×13)
- [mario_9](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_9.txt) (208×13)
- [mario_10](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_10.txt) (172×13)
- [mario_11](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_11.txt) (368×13)
- [mario_12](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_12.txt) (208×13)
- [mario_13](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_13.txt) (182×12)
- [mario_14](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_14.txt) (256×12)
- [mario_15](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_15.txt) (175×12)
- [mario_16](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_16.txt) (200×12)
- [mario_1_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_1_no_enemies.txt) (191×12)
- [mario_2_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_2_no_enemies.txt) (183×12)
- [mario_3_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_3_no_enemies.txt) (194×12)
- [mario_4_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_4_no_enemies.txt) (202×12)
- [mario_5_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_5_no_enemies.txt) (218×12)
- [mario_6_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_6_no_enemies.txt) (192×12)
- [mario_7_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_7_no_enemies.txt) (193×12)
- [mario_8_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_8_no_enemies.txt) (179×12)
- [mario_9_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_9_no_enemies.txt) (209×12)
- [mario_10_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_10_no_enemies.txt) (172×12)
- [mario_11_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_11_no_enemies.txt) (369×12)
- [mario_12_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_12_no_enemies.txt) (209×12)
- [mario_13_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_13_no_enemies.txt) (182×12)
- [mario_14_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_14_no_enemies.txt) (256×12)
- [mario_15_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_15_no_enemies.txt) (175×12)
- [mario_16_no_enemies](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-bros-2-vglc/mario_16_no_enemies.txt) (200×12)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Sawtooth Pacing

### Super Mario Kart (VGLC)
Race tracks of Super Mario Kart (SNES, 1992) as top-down tile grids. VGLC left out `smk3` (its jump was too hard to convert).
**Point at it for:** kart track shapes: road width, corners, shortcuts across grass, item and boost placement
**Format:** Text grid, one row per line, seen from above.
**Legend:**

| Symbol | Meaning |
|---|---|
| `W` | wall, nondrivable |
| `S` | startingline, drivable, endsLap |
| `-` | grass, drivable, slowing |
| `Q` | question block, drivable, providesItem |
| `O` | oil, hazard, spinOut |
| `C` | coin, drivable, collectable |
| `R` | road, drivable |
| `<` | boost, drivable |

**Files (3):**

- [smk1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-kart-vglc/smk1.txt) (128×128)
- [smk2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-kart-vglc/smk2.txt) (128×128)
- [smk4](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/super-mario-kart-vglc/smk4.txt) (128×128)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.

### The Legend of Zelda - Dungeon Graphs (VGLC)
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

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Zelda-Style Dungeon, Lock-and-Key, Key-Aware Solvability Check

### The Legend of Zelda - Dungeon Maps (VGLC)
The dungeons of The Legend of Zelda (NES, 1986) as top-down tile grids, one character per tile.
**Point at it for:** room-by-room dungeon layouts: walls, doors, stairs, blocks, water and lava
**Format:** Text grid, one row per line, seen from above. Rooms sit side by side as on the dungeon map; `-` is void outside the dungeon.
**Legend:**

| Symbol | Meaning |
|---|---|
| `F` | floor |
| `B` | block |
| `M` | monster |
| `P` | lava or water |
| `O` | lava/water with a block or floor |
| `I` | lava/water with a block |
| `D` | door |
| `S` | stairs |
| `W` | wall |
| `-` | void (outside the dungeon) |

**Files (18):**

- [tloz1_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz1_1.txt) (66×96)
- [tloz1_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz1_2.txt) (88×32)
- [tloz2_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz2_1.txt) (88×64)
- [tloz2_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz2_2.txt) (88×48)
- [tloz3_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz3_1.txt) (66×80)
- [tloz3_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz3_2.txt) (77×64)
- [tloz4_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz4_1.txt) (88×64)
- [tloz4_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz4_2.txt) (88×64)
- [tloz5_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz5_1.txt) (88×64)
- [tloz5_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz5_2.txt) (88×48)
- [tloz6_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz6_1.txt) (88×96)
- [tloz6_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz6_2.txt) (88×96)
- [tloz7_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz7_1.txt) (88×96)
- [tloz7_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz7_2.txt) (77×112)
- [tloz8_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz8_1.txt) (88×80)
- [tloz8_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz8_2.txt) (88×128)
- [tloz9_1](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz9_1.txt) (88×128)
- [tloz9_2](https://oolongstudios.github.io/oolong-ai-level-design-bible/ai/layouts/the-legend-of-zelda-dungeon-maps-vglc/tloz9_2.txt) (88×128)

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Zelda-Style Dungeon, Lock-and-Key

### Watabou - One Page Dungeon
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

!Game Layout Data/Watabou - One Page Dungeon/frozen-hall-of-the-scarlet-witch.svg

**Source:** generated with [One Page Dungeon](https://watabou.github.io/one-page-dungeon/) by Watabou. Maps from his generators are free to use, copy and modify, commercially too; credit appreciated; he asks people not to sell the generated maps ([FAQ](https://watabou.github.io/faq.html)).
**Combos:** Watabou Generators, Critical Path

### Zelda - A Link to the Past - Dungeon Graphs (VGLC)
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

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Zelda - A Link to the Past, Zelda-Style Dungeon, Lock-and-Key

### Zelda - Link's Awakening - Dungeon Graphs (VGLC)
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

**Source:** Video Game Level Corpus (VGLC, MIT License, © 2016 Adam Summerville, Santiago Ontañón, Sam Snodgrass; license copy: `VGLC-LICENSE.txt`). The level designs belong to their games' makers; this is VGLC's text conversion.
**Combos:** Zelda-Style Dungeon, Lock-and-Key

## References

### An Architectural Approach to Level Design (aka Totten)
Book by Christopher W. Totten applying architecture ideas to level design: https://www.routledge.com/An-Architectural-Approach-to-Level-Design/Totten/p/book/9781003863205
**Use:** spatial theory, reward spaces, guiding players
**Combos:** Prospect-Refuge

### Boss Keys (aka Mark Brown Boss Keys)
Game Maker's Toolkit video series analysing Zelda dungeons and Metroidvania maps as lock-and-key graphs (on the channel's Playlists tab): https://www.youtube.com/channel/UCqJ-Xo29CKyLTjn6z2XwYAw/playlists
**Use:** dungeon structure, key and lock diagrams
**Combos:** Zelda-Style Dungeon, Lock-and-Key

### Boxoban Levels (aka Boxoban, Sokoban Levels)
DeepMind's large set of generated Sokoban puzzle levels, as text grids, Apache-2.0 licensed: https://github.com/deepmind/boxoban-levels
**Use:** grid puzzle layouts with known solutions; testing puzzle generators

### Cyclic Dungeon Generation (aka Sersa Victory Cycles)
Sersa Victory's toolkit on building dungeons from cycles: https://sersavictory.itch.io/cyclic-dungeon-generation
**Use:** loop-based dungeon structures
**Combos:** Cyclic Dungeon

### Engineering Emergence (aka Joris Dormans)
Joris Dormans' 2012 PhD thesis on the Mission/Space framework (generating levels from mission graphs and grammars, later used in Unexplored) and Machinations; free PDF: https://eprints.illc.uva.nl/id/eprint/2118/
**Use:** mission graphs, graph grammars
**Combos:** Graph Grammar, Cyclic Dungeon

### Game Ontology Project (aka Game Ontology)
Academic project (Zagal, Mateas and others) classifying the elements that make up games, as a public wiki: http://www.gameontology.org
**Use:** precise vocabulary for describing game structures

### Nystrom - Rooms and Mazes (aka Rooms and Mazes article)
Bob Nystrom's article on the rooms-and-mazes dungeon generator: https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/
**Use:** the exact method behind Rooms and Mazes
**Combos:** Rooms and Mazes

### Patterns in Game Design (aka Game Design Patterns, Björk and Holopainen)
Book by Staffan Björk and Jussi Holopainen cataloguing hundreds of gameplay design patterns, with a wiki version: https://www.gameplaydesignpatterns.org
**Use:** names and definitions for gameplay patterns beyond level layout

### Procedural Content Generation in Games (aka PCG Book)
Textbook by Shaker, Togelius and Nelson on procedural generation methods: https://www.pcgbook.com
**Use:** grounding for algorithm terms

### Red Blob Games (aka Amit Patel)
Interactive guides to grids, hexes, pathfinding, noise maps and map generation: https://www.redblobgames.com
**Use:** grid maths, pathfinding, terrain generation
**Combos:** Voronoi, Noise Heightmap

### RogueBasin
Wiki of roguelike development articles, including classic dungeon generation: https://www.roguebasin.com
**Use:** dungeon and cave algorithms, Dijkstra maps
**Combos:** Cellular Automata, Dijkstra Map

### The 400 Project (aka 400 Rules)
Hal Barwood and Noah Falstein's collection of game design rules of thumb (about 110 rules; no longer actively updated): https://www.theinspiracy.com/the-400-project.html
**Use:** short, quotable design rules to back up a technique

### The Image of the City (aka Kevin Lynch)
Book by Kevin Lynch (MIT Press, 1960): people navigate cities by paths, edges, districts, nodes and landmarks: https://en.wikipedia.org/wiki/The_Image_of_the_City
**Use:** wayfinding terms
**Combos:** Landmark, District

### The Level Design Book (aka LDB)
Free online book on blockout, metrics, sightlines and lighting: https://book.leveldesignbook.com
**Use:** grounding for spatial and readability terms

### Video Game Level Corpus (aka VGLC)
Real levels from classic games (Super Mario Bros., The Legend of Zelda, Doom, Lode Runner, Kid Icarus and more) as text tile grids and graphs, MIT-licensed: https://github.com/TheVGLC/TheVGLC
**Use:** the source of most of Game Layout Data; go here for the games not imported (Lode Runner, Kid Icarus, Mega Man, Rainbow Islands, Super Mario Land, Doom 2)
**Combos:** Zelda - A Link to the Past, The Legend of Zelda - Dungeon Graphs (VGLC), Super Mario Bros (VGLC), Doom (VGLC)

### Watabou Generators (aka Watabou, One Page Dungeon)
Free online generators for cities, villages and one-page dungeons: https://watabou.github.io
**Use:** reference layouts to show an AI or trace from
**Combos:** Watabou - One Page Dungeon

### WaveFunctionCollapse Repo (aka Maxim Gumin)
Maxim Gumin's original WFC implementation and examples: https://github.com/mxgmn/WaveFunctionCollapse
**Use:** how WFC actually works
**Combos:** Wave Function Collapse

## Utilities

### Softlock Checker (aka softlock_check.py, Key-Aware Solvability Checker)
A small Python script (stdlib only, any engine) that runs Key-Aware Solvability Check on a level written as JSON and says SOLVABLE, SOFTLOCK (with the moves into a stuck state), UNSOLVABLE or TOO BIG.
**Use:** after laying out any Lock-and-Key graph: several key types counted apart, doors needing several things, tiered abilities, one-way drops and on/off switches like crystal blocks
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
**Combos:** Key-Aware Solvability Check, Lock-and-Key, Key Gate, Switch Gate, Ability Gate, Item Gate, One-Way Ledge, Commitment Drop, Shortcut Loop
