

import matplotlib.pyplot as plt

values = [50, 30, 20]
labels = ['Truck', 'Car', 'Motorcycle']
colors = ['blue', 'green', 'orange']

plt.pie(values, labels=labels, colors=colors, autopct='%1.0f%%')
plt.title('Pie 4: My Day')
plt.show()

