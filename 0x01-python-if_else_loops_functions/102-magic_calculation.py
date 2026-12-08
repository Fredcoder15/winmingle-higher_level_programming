
#!/usr/bin/python3
"""Reproduce the given Python bytecode."""


def magic_calculation(a, b, c):
    if a < b:
        return c
    elif c > b:
        return a + b
    else:
        return a * b - c

