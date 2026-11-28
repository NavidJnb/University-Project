
A = [
    [4, 1, 0, 2, 1, 19],
    [1, 5, 1, 0, 2, 24],
    [0, 2, 6, 1, 1, 31],
    [2, 0, 1, 5, 1, 30],
    [1, 1, 0, 2, 7, 46],
]
n = len(A)

for i in range(n):
    if A[i][i] == 0:
        for r in range(i + 1, n):
            if A[r][i] != 0:
                A[i], A[r] = A[r], A[i]
                break

    for j in range(i + 1, n):
        m = A[j][i] / A[i][i]
        for k in range(i, n + 1):
            A[j][k] = A[j][k] - m * A[i][k]

x = [0] * n
for i in range(n - 1, -1, -1):
    s = 0
    for k in range(i + 1, n):
        s = s + A[i][k] * x[k]
    x[i] = (A[i][n] - s) / A[i][i]

for i in range(n):
    print('x' + str(i + 1) + ' =', round(x[i], 4))






