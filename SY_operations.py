a = int(input("Enter num1: "))
b = int(input("Enter num2: "))

sum = a+b
difference = a-b
product = a*b
quotient, remainder = a//b, a%b

print("sum:", sum)
print("difference:", difference)
print("product:", product)
print("Quotient:" + str(quotient) + ", Remainder: " + str(remainder))