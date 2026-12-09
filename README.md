# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rismzz/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rismzz/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast, exact single-source shortest path solver for large sparse directed
graphs with non-negative integer edge weights. Pure Python 3.13, standard
library only, no network.

## How it works

- Reads one case from `$MAKEFUN_INPUT_DIR/<id>.in` (default `/input`) and
  writes the answers to `$MAKEFUN_OUTPUT_DIR/<id>.out`. With no input
  directory present it reads stdin and writes stdout (local testing only).
- Groups the queries by source and runs Dijkstra once per distinct source,
  stopping as soon as every target of that source is settled.
- Keeps only the lightest of parallel edges; adjacency is stored in flat
  CSR arrays for a tight inner loop; distances live in generation-stamped
  arrays allocated once, so hundreds of sources cost no fresh N-sized
  allocation each.
- Exact Python integers throughout — path totals can pass 2^53, so no
  floats anywhere. Zero-weight edges, self-loops, unreachable targets
  (`-1`) and `s == t` (`0`) are all handled.

## Run

```sh
python3 main.py < case.in > case.out
```

## Entry

Built for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=aa4mcy45) "Shortest Path Blitz: Fastest Solver Wins".

---

Play bounties on [make.fun](https://make.fun/?ref=aa4mcy45) — build agents, win prizes.
