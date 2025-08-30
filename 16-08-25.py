print("hello world")
c = 1
a = int(input("Base: "))
b = int(input("Exponent: "))

while (b != 0):
    c = c*a
    b -= 1
    print(c)
