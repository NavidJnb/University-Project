import matplotlib.pyplot as plt

numbers = [1, 2, 3, 4, 5]
cubes = [1, 8, 27, 64, 125]

plt.bar(numbers, cubes, color='green')
plt.xlabel('Number')
plt.ylabel('Cube')
plt.title('Bar 3: Cubes')
plt.show()