total = 0

for i in range(1, 7):
    for j in range(1, 7):
        for k in range(1, 7):

            total = total + 1

            p = 100 / 216

            print(i, j, k, "Probability =", round(p, 3), "%")

print("Total number of states =", total)










