#!/usr/bin/python3
"""Prints the numbers from 1 to 100 separated by a space.
For multiples of three print Fizz instead of the number and for multiples offive print Buzz.
For numbers which are multiples of both three and five print FizzBuzz."""
def fizzbuzz():
    for number in range(1,101):
        if number % 3 == 0:
            print("Fizz", end=" ")
        elif number % 5 == 0:
            print("Buzz", end=" ")
        elif number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz", end=" ")
        else:
            print("{:d}".format(number), end=" ")
