# Fuel Injection Perfection

## Problem

Given a positive integer as a decimal string, reduce it to `1` with the fewest
operations. The allowed operations are:

- Add `1`
- Subtract `1`
- Divide by `2` when the number is even

## Approach

Even numbers should always be halved. For odd numbers, choose the direction that
creates more trailing binary zeroes, because those zeroes turn into cheap divide
operations.

The one special case is `3`: subtracting is better than adding.

## Complexity

For a value with `b` bits:

- Time: `O(b)`
- Space: `O(1)`

## Example

```python
solution("15")
# 5
```
