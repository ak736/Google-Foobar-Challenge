# Ion Flux Relabeling

## Problem

A perfect binary tree is labeled in postorder, so each subtree root has the
largest label in that subtree. For each queried node label, return its parent
label, or `-1` if the queried node is the tree root.

## Approach

For a tree of height `h`, the root label is `2^h - 1`.

At any subtree:

- The left child root is `root - 2^(h - 1)`.
- The right child root is `root - 1`.

If the query matches either child root, the current root is its parent.
Otherwise, the label tells us whether to descend into the left or right subtree.

## Complexity

For `m` queries and tree height `h`:

- Time: `O(mh)`
- Space: `O(1)` besides the output list

## Example

```python
solution(3, [7, 3, 5, 1])
# [-1, 7, 6, 3]
```
