# ================================================
# EEE111 Python Survival Kit
# From zero-to-ready in one night
# ================================================

# 1️⃣ Python Basics (differences from Java/Dart)
print("=== BASICS ===")
x = 5
y = "Hello"
print(x, y)  # Output: 5 Hello

# Dynamic typing
x = "Now I'm a string"
print(x)

# Comments: # for single line, """...""" for multi-line docstring

"""
This is a
multi-line comment
"""

# ================================================
# 2️⃣ Control Flow & Loops
print("\n=== CONTROL FLOW ===")
num = 2
if num > 0:
    print("Positive")
elif num == 0:
    print("Zero")
else:
    print("Negative")

print("\nFor loop with range():")
for i in range(5):
    print(i)

print("\nFor loop over string:")
for char in "EEE111":
    print(char)

print("\nWhile loop:")
count = 0
while count < 3:
    print(count)
    count += 1

# ================================================
# 3️⃣ Data Structures
print("\n=== DATA STRUCTURES ===")

# List
nums = [1, 2, 3]
nums.append(4)
nums[0] = 10
print("List:", nums)

# Tuple
coords = (3, 4)
print("Tuple:", coords)

# Dictionary
student = {"name": "Juan", "age": 20}
print("Name from dict:", student["name"])

# Set
unique_vals = {1, 2, 3, 3}
print("Set:", unique_vals)

# ================================================
# 4️⃣ Functions
print("\n=== FUNCTIONS ===")


def add(a, b):
    return a + b

print("3 + 4 =", add(3, 4))

def greet(name="World"):
    print("Hello", name)

greet()
greet("UPD")

# ================================================
# 5️⃣ Engineering Math Tools
print("\n=== MATH & NUMPY ===")
import math
import numpy as np

print("Square root of 16:", math.sqrt(16))
print("sin(pi):", math.sin(math.pi))

arr = np.array([1, 2, 3])
print("Array doubled:", arr * 2)

# ================================================
# 6️⃣ Plotting (Matplotlib)
print("\n=== PLOTTING ===")
import matplotlib.pyplot as plt

x_vals = np.linspace(0, 10, 100)
y_vals = np.sin(x_vals)

plt.plot(x_vals, y_vals)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()

# ================================================
# 🛠️ Mini-Project: Ohm's Law Calculator
print("\n=== MINI-PROJECT: OHM's LAW ===")
# V = I * R

def ohms_law(voltage=None, current=None, resistance=None):
    if voltage is None:
        return current * resistance
    elif current is None:
        return voltage / resistance
    elif resistance is None:
        return voltage / current
    else:
        raise ValueError("Leave one parameter as None to calculate it.")

print("Voltage:", ohms_law(current=2, resistance=5), "V")
print("Current:", ohms_law(voltage=10, resistance=5), "A")
print("Resistance:", ohms_law(voltage=10, current=2), "Ω")

# ================================================
print("\n✅ Survival Kit Complete! You're ready for EEE111.")
