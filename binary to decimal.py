binary = input("Input a binary number: ")

digits = [int(d) for d in str(binary)]
x = len(binary)
i = 0
decimal = 0

while i < x:
        if digits[x-1-i] == 1:
            decimal += 2**(i)
        else:
            decimal += 0
        i += 1

print("decimal equivalent:", decimal)


