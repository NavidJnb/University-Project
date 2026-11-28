import math
import matplotlib.pyplot as plt

labels = ['A', 'B', 'C', 'D']
values = [4, 3, 5, 2]

angles = [0, math.pi / 2, math.pi, 3 * math.pi / 2]

angles.append(angles[0])
values.append(values[0])

plt.polar(angles, values)
plt.show()