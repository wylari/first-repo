import numpy as np
import math as mt

def multiply(x: float, y: float) -> float:
    return x * y

a, b = map(float, input('Entrer deux nombres séparés par un espace : ').split())

print(multiply(a, b))
