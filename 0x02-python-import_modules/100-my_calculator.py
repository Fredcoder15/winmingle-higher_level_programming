#!/usr/bin/python3
"""A simple calculator taking in arguments from command line"""


import sys
from calculator_1 import add, sub, mul, div
if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: ./100-my_calculator a operator b")
        sys.exit(1)
    a = int(sys.argv[1])
    operator = sys.argv[2]
    b = int(sys.argv[3])

    if operator == "+":
        print("{} {} {} = {}".format(a, operator, b, add(a, b)))
    elif operator == "-":
        print("{} {} {} = {}".format(a, operator, b, sub(a, b)))
    elif operator == "*":
        print("{} {} {} = {}".format(a, operator,  b, mul(a, b)))
    elif operator == "/":
        print("{} {} {} = {}".format(a,operator, b, div(a, b)))
    else:
        print("Unknown operator. Available operator: +, -, * and /")
        sys.exit(1)
