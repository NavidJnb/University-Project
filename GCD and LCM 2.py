a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# GCD
for i in range(min(a, b), 0, -1):
    if a % i == 0 and b % i == 0:
        print("GCD =", i)
        break

# LCM
i = max(a, b)

while i % a != 0 or i % b != 0:
    i += 1

print("LCM =", i)
