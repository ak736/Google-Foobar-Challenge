"""Decode lowercase letters with the Atbash cipher."""


def solution(x):
    """Return the decoded message.

    Lowercase ASCII letters are mirrored across the alphabet. Spaces,
    punctuation, uppercase letters, and digits are preserved.
    """
    decoded = []
    for char in x:
        if "a" <= char <= "z":
            decoded.append(chr(ord("z") - (ord(char) - ord("a"))))
        else:
            decoded.append(char)
    return "".join(decoded)
