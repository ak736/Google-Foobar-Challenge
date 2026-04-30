# Queue To Do

## Problem

Compute a checksum over a triangular slice of consecutive worker IDs. The first
row contributes `length` IDs, the second row contributes `length - 1`, and so on
until the final row contributes one ID.

## Approach

The checksum is an XOR. Consecutive XOR values repeat in a cycle of four:

```text
xor(0..n) = [n, 1, n + 1, 0][n % 4]
```

That lets each row be reduced in constant time as `xor(start..end)`. The final
answer XORs all row checksums together.

## Complexity

- Time: `O(length)`
- Space: `O(1)`

## Example

```python
solution(17, 4)
# 14
```
