import math
import matplotlib.pyplot as plt

labels = ['Math', 'Control', 'Python', 'English']
values = [16, 14, 19, 17]

angles = [0, math.pi / 2, math.pi, 3 * math.pi / 2]

angles.append(angles[0])
values.append(values[0])

plt.polar(angles, values)
plt.xticks(angles[:-1], labels)
plt.title('Radar 2')
plt.show()