"""This module demonstrate how 'PYLINT' works."""
 # pylint: disable=invalid-name

def add(number1, number2):
    """Docstring (document with 3 quotes) is necessary"""
    return number1 + number2

# desabilitar o pylint no inicio, implica em desabilitar no arq inteiro (inclusive pro nome do arq)
num1 = 4
NUM2 = 5

TOTAL = add(num1, NUM2)

print(f"The sum of {num1} and {NUM2} is {TOTAL}")
