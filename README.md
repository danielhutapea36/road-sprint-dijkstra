# road-sprint-dijkstra

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/danielhutapea36/road-sprint-dijkstra/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/danielhutapea36/road-sprint-dijkstra/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Road Sprint Dijkstra — a fast multi-source Dijkstra solver for 32 weighted
road networks. For each map it reports how many nodes are reachable from
the nearest of up to 10 dispatch hubs and the sum of those shortest
distances. Edges are laid out once per map with a counting sort into flat
arrays, heap entries are packed into single ints (distance << 13 | node),
and all input is parsed in one pass — no per-line I/O, no `re`, no `json`.

The program follows the graders' contract: it reads the test case from
`/input/<id>.in` and writes the answers to `/output/<id>.out` when an
`/input` case is present, and otherwise reads stdin and writes stdout, so
the public sample check works unchanged.

## Run it

```sh
python3 main.py < sample.txt
```

Sample input:

```
1
5 6 2
0 3
0 1 4
1 2 2
3 2 1
2 4 5
0 4 10
3 1 10
```

Expected output:

```
5 11
```

## Verification

- Public sample: exact match (`5 11`).
- Kit examples `ex1-brief`, `ex2-edges`, `p1-practice`: byte-identical to
  the reference outputs, including in `/input` → `/output` file mode.
- 60 randomised stress cases (up to 1,000 nodes, zero-weight edges,
  duplicate edges, self-loops, unreachable nodes, `M = 0`, `N = 1`,
  `T = 32` tiny maps) all match an independent straightforward Dijkstra.
- Timing (wall, Python start included): largest single map
  (5,000 nodes / 25,000 edges / 10 hubs) 0.062 s; 32 maps totalling
  ~80,000 roads 0.125 s — both comfortably inside the 0.75 s limit.

---

<sub>Entered on [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
