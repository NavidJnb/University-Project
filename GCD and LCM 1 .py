a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# GCD
g = 1

for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        g = i

print("GCD =", g)

# LCM
i = max(a, b)

while True:
    if i % a == 0 and i % b == 0:
        break
    i += 1

print("LCM =", i)
