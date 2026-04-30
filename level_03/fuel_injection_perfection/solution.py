"""Minimize operations needed to reduce a fuel pellet count to one."""


def solution(n):
    """Return the minimum operation count for the decimal string n."""
    pellets = int(n)
    operations = 0

    while pellets > 1:
        if pellets % 2 == 0:
            pellets //= 2
        elif pellets == 3 or pellets % 4 == 1:
            pellets -= 1
        else:
            pellets += 1
        operations += 1

    return operations
