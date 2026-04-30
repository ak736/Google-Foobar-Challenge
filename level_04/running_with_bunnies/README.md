# Running with Bunnies

## Problem

Given a weighted directed graph of rooms and a time limit, rescue the maximum
number of bunnies before reaching the bulkhead. Edge weights can be negative.

## Approach

First run Floyd-Warshall to compute the shortest travel time between every pair
of rooms.

If any diagonal entry becomes negative, the graph has a negative cycle and all
bunnies can be rescued. Otherwise, try bunny subsets from largest to smallest
and test every visit order for each subset. The first valid subset is returned,
which also gives the lexicographically smallest answer among maximum-size
rescues.

## Complexity

For `r` rooms and `b` bunnies:

- Floyd-Warshall: `O(r^3)`
- Search: `O(b! * b)` in the worst case, with Foobar's small bunny limit
- Space: `O(r^2)`

## Example

```python
solution(
    [
        [0, 2, 2, 2, -1],
        [9, 0, 2, 2, -1],
        [9, 3, 0, 2, -1],
        [9, 3, 2, 0, -1],
        [9, 3, 2, 2, 0],
    ],
    1,
)
# [1, 2]
```
