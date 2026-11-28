

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y1 = [1, 2, 3, 4, 5]
y2 = [1, 4, 9, 16, 25]

plt.plot(x, y1, label='x')
plt.plot(x, y2, label='x squared')
plt.legend()
plt.title('Line 4')
plt.show()