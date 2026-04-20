import math

# Read input
X, Y = map(int, input().split())

# Calculate hypotenuse
hypotenuse = math.sqrt(X*X + Y*Y)

# Print result with 2 decimal places
print(f"{hypotenuse:.2f}")
