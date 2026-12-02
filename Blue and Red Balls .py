red = 12
blue = 8

total = red + blue

p1 = (red / total) * (blue / (total - 1))

p2 = (blue / total) * (red / (total - 1))

p = p1 + p2

print("Probability =", p)
print("Percentage =", p * 100)
