# Dodge the Lasers

## Problem

For a decimal string `n`, compute:

```text
floor(1 * sqrt(2)) + floor(2 * sqrt(2)) + ... + floor(n * sqrt(2))
```

The result must be returned as a string.

## Approach

The sequence is a Beatty sequence. For `r = sqrt(2)`, use the complementary
Beatty recurrence:

```text
m = floor((sqrt(2) - 1) * n)
S(n) = n*m + n*(n + 1)/2 - m*(m + 1)/2 - S(m)
```

The important implementation detail is avoiding floating-point arithmetic.
Because:

```text
floor(n * sqrt(2)) = isqrt(2 * n * n)
```

we can compute `m` exactly as `isqrt(2 * n * n) - n`.

## Complexity

Each recursive step shrinks `n` by about `sqrt(2) - 1`.

- Time: `O(log n)` recursive steps, with big-integer arithmetic
- Space: `O(log n)` recursion depth

## Example

```python
solution("5")
# "19"
```
