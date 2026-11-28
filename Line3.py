
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6, 7]
temp = [20, 22, 19, 25, 27, 24, 23]

plt.plot(days, temp, color='red', marker='s')
plt.xlabel('Day')
plt.ylabel('Temperature')
plt.title('Line 3: Temperature')
plt.grid(True)
plt.show()