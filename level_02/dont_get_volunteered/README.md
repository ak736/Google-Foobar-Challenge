# Don't Get Volunteered

## Problem

Given two numbered squares on an 8x8 chessboard, return the fewest moves a
knight needs to travel from the source square to the destination square.

## Approach

The chessboard is an unweighted graph:

- Each square is a node.
- Each legal knight move is an edge.

Breadth-first search is the natural fit because the first time BFS reaches the
destination, it has used the minimum possible number of moves.

## Complexity

The board has a fixed 64 squares.

- Time: `O(1)` in practice, bounded by 64 nodes and 8 moves per node
- Space: `O(1)` in practice, bounded by the visited set and queue

## Example

```python
solution(19, 36)
# 1
```
