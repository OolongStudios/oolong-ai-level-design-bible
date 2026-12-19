---
type: algorithm
place: [overworld]
context: [exploration, traversal]
aliases: [Perlin Noise, Simplex Noise, fBm, Fractal Noise]
combos: ["[[Voronoi]]", "[[Flood Fill]]"]
---
Layered smooth noise turned into terrain height; thresholds become water, land, hills and mountains.
**Use:** natural terrain, coastlines, biome masks
**Not for:** designed progression or roads → [[Graph Grammar]]
**Settings:** 4–6 octaves · each octave double the frequency, half the strength · multiply by a radial falloff for islands · pick thresholds by percentile, not raw value
