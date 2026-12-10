#!/usr/bin/python3
"""Prints number of command line arguements and the list of arguements passed to the terminal"""
import sys

if __name__ == "__main__":
    n = len(sys.argv) - 1
    if n == 0:
        print("{:d} arguments".format(n))
    elif n == 1:
        print("{:d} arguments".format(n))
    else:
        print("{:d} arguments".format(n))
    for i in range(1, len(sys.argv)):
        print("{:d}: {}".format(i, sys.argv[i]))
