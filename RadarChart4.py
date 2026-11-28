import math
import matplotlib.pyplot as plt

labels = ['Math', 'Control', 'Python', 'Instrumentation']
navid = [20, 18, 19, 17]
reza = [15, 18, 15, 15]

angles = [0, math.pi / 2, math.pi, 3 * math.pi / 2]

angles.append(angles[0])
navid.append(navid[0])
reza.append(reza[0])

plt.polar(angles, navid, label='Navid')
plt.polar(angles, reza, label='Reza')
plt.xticks(angles[:-1], labels)
plt.legend()
plt.title('Radar 4')
plt.show()