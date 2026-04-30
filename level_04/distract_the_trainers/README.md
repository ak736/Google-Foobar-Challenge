# Distract the Trainers

## Problem

Pair trainers by banana counts. Some pairs enter an infinite game and stay
distracted; other pairs eventually finish. Return the fewest trainers left
undistracted after choosing the best set of pairs.

## Approach

Two trainers loop forever unless the normalized total banana count is a power of
two:

```text
(a + b) / gcd(a, b)
```

Build an undirected graph where an edge means that pair loops forever. The task
then becomes maximum matching in a general graph. Because the graph is not
guaranteed to be bipartite, this implementation uses Edmonds' blossom
algorithm.

## Complexity

For `n` trainers:

- Time: `O(n^3)` for blossom matching
- Space: `O(n^2)` for the graph

## Example

```python
solution([1, 7, 3, 21, 13, 19])
# 0
```
