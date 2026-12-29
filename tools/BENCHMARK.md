# Benchmark, 26 December 2026

EU4 on nms, observer mode, top speed, 151 seconds per run, same start each time. "Mod" is Divided Colonies, "submod" is Divided Colonies with Uncommon Colonizers.

| Start | Version | Days per second | Against vanilla | Memory at most |
|---|---|---|---|---|
| 1444 | vanilla | 11.87 | | 2.04 GB |
| 1444 | mod | 9.40 | -21% | 2.79 GB |
| 1444 | submod | 7.90 | -33% | 3.97 GB |
| 1756 | vanilla (2 runs) | 8.97 | | 2.07 GB |
| 1756 | mod (5 runs) | 6.19 | -31% | 2.84 GB |
| 1756 | submod (2 runs) | 5.28 | -41% | 4.10 GB |

The five runs of the mod lie between 6.06 and 6.36 (one is listed as `x_crown2b` in benchmark.tsv: its name matched no change, so it ran the unchanged mod), so differences under about 5% mean nothing.

## What costs the time

The mod with one part taken out, 1756 start, one run each:

| Without | Days per second | Against the mod | Memory at most |
|---|---|---|---|
| map and colonial regions | 7.15 | +16% | 2.83 GB |
| defines | 6.99 | +13% | 2.81 GB |
| added nations, their decisions and missions | 6.53 | +5% | 2.26 GB |
| all events and on_actions | 6.41 | +4% | 2.67 GB |
| border events | 6.36 | +3% | 2.84 GB |
| triggered modifiers | 6.20 | 0% | 2.84 GB |
| history | 6.17 | 0% | 2.83 GB |
| daily events | 6.16 | 0% | 2.83 GB |
| missions | 6.14 | -1% | 2.83 GB |
| formable decisions | 6.10 | -1% | 2.83 GB |
| government reforms | 6.00 | -3% | 2.84 GB |

Then the two parts that stand out, taken apart (one run each):

| Change | Days per second | Against the mod |
|---|---|---|
| `MAX_CROWN_COLONIES = 4` (vanilla) | 7.23 | +17% |
| vanilla's 33 colonial regions instead of 75 | 7.07 | +14% |
| `MAX_CROWN_COLONIES = 2` | 6.80 | +10% |
| vanilla's map folder, the mod's regions kept | 5.75 | -7% |

So it is the colonial regions, not the map files, and `MAX_CROWN_COLONIES` accounts for all of what the defines cost. Both decide how many colonial nations there are and how early; that this is the reason is likely, but the nations were not counted.

## What could make it faster

1. **`MAX_CROWN_COLONIES` from 0 to 2 or 4**: +10% or +17% for one line. With 0 every colony gives rise to a colonial nation at once; higher values leave small colonies with the mother country for longer, which changes the early game.
2. **Merge the smallest colonial regions**: at most +14%, with all of them gone. Dividing the colonies is the point of the mod, so only where nobody would miss them.
3. **Keep Uncommon Colonizers separate**: it costs another 15% and 1.3 GB.
4. **Fewer added nations** saves memory (0.6 GB) rather than time.

Not worth doing for speed: events, missions, decisions, triggered modifiers, history, government reforms.

Limits: only the 1756 start was used for the parts, each change ran once, and 1 and 2 were not tried together. The change to `MAX_CROWN_COLONIES` was measured for about three game years from 1756, not over a whole game from 1444. The mod itself is unchanged.
