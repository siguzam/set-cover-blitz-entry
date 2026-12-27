# Set Cover Blitz

[![Bounty](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![Rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/siguzam/set-cover-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![Reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/siguzam/set-cover-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

The solver encodes subsets as arbitrary-precision integer bitmasks, removes duplicate and dominated sets, and starts from a greedy cover. An exact branch-and-bound search uses gain and disjoint-candidate packing lower bounds, choosing the uncovered element with the fewest covering sets.

## Run

```sh
python3 main.py
```

The result is an exact optimum, deterministic, and uses only the Python standard library.
