y = int(input("Yellow: "))
b = int(input("Blue: "))
r = int(input("Red: "))

total = y + b + r

for i in range(y + 1):
    for j in range(b + 1):
        for k in range(r + 1):

            if i + j + k == 3:

                if i <= 3 and j <= 3 and k <= 3:

                    p = 1

                    for x in range(i):
                        p = p * (y - x)

                    for x in range(j):
                        p = p * (b - x)

                    for x in range(k):
                        p = p * (r - x)

                    if i == 2:
                        p = p / 2

                    if j == 2:
                        p = p / 2

                    if k == 2:
                        p = p / 2

                    if i == 3 or j == 3 or k == 3:
                        p = p / 6

                    total_states = total * (total - 1) * (total - 2) / 6

                    probability = p / total_states * 100

                    print(i, "Yellow", j, "Blue", k, "Red")
                    print("Probability:", round(probability, 2), "%")