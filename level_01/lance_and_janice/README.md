# Lance and Janice

## Problem

Decode a message encrypted with an Atbash-style substitution cipher. Only
lowercase letters are transformed; all other characters stay exactly as they
are.

## Approach

For each lowercase character, compute its mirrored position in the alphabet:

```text
a <-> z
b <-> y
c <-> x
...
```

The mirror can be calculated directly with ASCII offsets, so no lookup table is
required.

## Complexity

- Time: `O(n)` for a message of length `n`
- Space: `O(n)` for the decoded output

## Example

```python
solution("wrw blf hvv ozhg mrtsg'h vkrhlwv?")
# "did you see last night's episode?"
```
