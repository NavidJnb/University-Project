

import math
import matplotlib.pyplot as plt

labels = ['Math', 'Cntrol', 'Python', 'Electronic']
values = [16, 14, 19, 17]

angles = [0, math.pi / 2, math.pi, 3 * math.pi / 2]

angles.append(angles[0])
values.append(values[0])

plt.polar(angles, values, color='red')
plt.fill(angles, values, color='red', alpha=0.3)
plt.xticks(angles[:-1], labels)
plt.title('Radar 3')
plt.show()