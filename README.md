# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Samot72/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Samot72/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry repo: `Samot72/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry` for the make.fun bounty above.

`main.py` reads the single case in `/input/<id>.in`, runs Dijkstra once per distinct query source with early stop once that source's targets are settled, reuses stamp arrays instead of reallocating distance lists, and writes exact integer answers to `/output/<id>.out` (-1 when unreachable, 0 for s = t). Verified against all four kit examples including the practice case.
