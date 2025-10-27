import numpy as np

# Exercise 1
array_5x5 = np.random.rand(5,5)
min_val = np.min(array_5x5)
max_val = np.max(array_5x5)
print("Exercise 1:")
print("Min:", min_val, "Max:", max_val)
print()

# Exercise 2
matrix_3x3 = np.random.rand(3,3)
normalized_matrix = (matrix_3x3 - np.mean(matrix_3x3)) / np.std(matrix_3x3)
print("Exercise 2:")
print(normalized_matrix)
print()

# Exercise 3
array_1d = np.linspace(0, 10, 50)
print("Exercise 3:")
print(array_1d)
print()

# Exercise 4
matrix_5x3 = np.random.rand(5,3) * 10
matrix_3x2 = np.random.rand(3,2) * 10
result_5x2 = matrix_5x3 @ matrix_3x2
print("Exercise 4:")
print(result_5x2)
print()

# Exercise 5
A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([[7, 8], [9, 10], [11, 12]])
result = A @ B
print("Exercise 5:")
print(result)
