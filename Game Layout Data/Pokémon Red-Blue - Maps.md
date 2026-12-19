---
type: game-layout-data
place: [overworld, route, town, cave, dungeon, interior]
context: [exploration, traversal, combat]
combos: ["[[Pokémon Red-Blue - Kanto]]", "[[Pokémon-Style Route]]", "[[Monster-Collector Region]]", "[[Ability Gate]]"]
---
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
