# The Grandest Staircase of Them All

## Problem

Count how many staircases can be built from `n` bricks when each step must have
a distinct positive height and there must be at least two steps.

## Approach

This is the number of partitions of `n` into distinct positive parts, excluding
the single-step partition `[n]`.

The dynamic program processes possible step heights once. Iterating totals
backward ensures each height is used at most one time.

## Complexity

- Time: `O(n^2)`
- Space: `O(n)`

## Example

```python
solution(5)
# 2
```
