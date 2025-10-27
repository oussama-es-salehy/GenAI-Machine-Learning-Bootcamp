import numpy as np

# Exercise 1
matrix_5x5 = np.random.rand(5,5)
matrix_5x5[np.unravel_index(np.argmax(matrix_5x5), matrix_5x5.shape)] = 0
print("Exercise 1:")
print(matrix_5x5)
print()

# Exercise 2
array1 = np.random.rand(5)
array2 = np.random.rand(5)
common_values = np.intersect1d(array1, array2)
print("Exercise 2:")
print(common_values)
print()

# Exercise 3
array_1d = np.random.rand(10)
ascending = np.sort(array_1d)
descending = ascending[::-1]
print("Exercise 3:")
print("Ascending:", ascending)
print("Descending:", descending)
print()

# Exercise 4
matrix_4x4 = np.random.rand(4,4)
rank = np.linalg.matrix_rank(matrix_4x4)
print("Exercise 4:")
print("Rank:", rank)
print()

# Exercise 5
border_array = np.ones((5,5))
border_array[1:-1,1:-1] = 0
print("Exercise 5:")
print(border_array)
