"""Find parent labels in a postorder-labeled perfect binary tree."""


def _parent_for(height, target):
    root = (1 << height) - 1
    if target == root:
        return -1

    while height > 1:
        left_root = root - (1 << (height - 1))
        right_root = root - 1

        if target == left_root or target == right_root:
            return root

        if target < left_root:
            root = left_root
        else:
            root = right_root
        height -= 1

    return -1


def solution(h, q):
    """Return the parent label for each queried node label."""
    return [_parent_for(h, node) for node in q]
