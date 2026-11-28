import matplotlib.pyplot as plt

values = [10, 20, 30, 40]
labels = ['A', 'B', 'C', 'D']

plt.pie(values, labels=labels, autopct='%1.1f%%')
plt.title('Pie 3')
plt.show()