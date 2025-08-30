from math import sqrt

def hypotenuse(a,b):
    hyp = sqrt(a**2 + b**2)
    return hyp

print(hypotenuse(3,4))

def nth_root(num, root = 2):

    return num ** (1/root)

print(nth_root(4))
print(nth_root(27, 3))