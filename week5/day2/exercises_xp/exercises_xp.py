import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Exercise 1
matrix_3x3 = np.array([[2, 3, 1], [4, 5, 6], [7, 8, 9]])
determinant = np.linalg.det(matrix_3x3)
inverse_matrix = np.linalg.inv(matrix_3x3) if determinant != 0 else None
print("Exercise 1:")
print("Determinant:", determinant)
print("Inverse:\n", inverse_matrix)
print()

# Exercise 2
data = np.random.rand(50)
mean_val = np.mean(data)
median_val = np.median(data)
std_val = np.std(data)
print("Exercise 2:")
print("Mean:", mean_val, "Median:", median_val, "Std:", std_val)
print()

# Exercise 3
dates = np.arange('2023-01-01', '2023-02-01', dtype='datetime64[D]')
formatted_dates = np.array([str(date).replace('-', '/') for date in dates])
print("Exercise 3:")
print(formatted_dates)
print()

# Exercise 4
df = pd.DataFrame(np.random.rand(5, 3), columns=['A', 'B', 'C'])
filtered_df = df[df['A'] > 0.5]
sum_df = df.sum()
avg_df = df.mean()
print("Exercise 4:")
print("Filtered:\n", filtered_df)
print("Sum:\n", sum_df)
print("Average:\n", avg_df)
print()

# Exercise 5
"""
In NumPy, images are represented as multi-dimensional arrays , 
basically grids of numbers that describe pixel colors.
Each element in the array corresponds to a pixel value in the image.
"""
image = np.random.randint(0, 256, (5, 5))
print("Exercise 5:")
print("5x5 Grayscale Image:\n", image)
print()

# Exercise 6
productivity_before = np.random.normal(loc=50, scale=10, size=30)
productivity_after = productivity_before + np.random.normal(loc=5, scale=3, size=30)
mean_diff = np.mean(productivity_after - productivity_before)
print("Exercise 6:")
print("Mean Improvement:", mean_diff)
print("Before Mean:", np.mean(productivity_before), "After Mean:", np.mean(productivity_after))
print()

# Exercise 7
array1 = np.random.rand(5)
array2 = np.random.rand(5)
comparison = array1 > array2
print("Exercise 7:")
print("Array1:", array1)
print("Array2:", array2)
print("Comparison:", comparison)
print()

# Exercise 8
time_series = pd.Series(np.random.randn(365), index=pd.date_range('2023-01-01', '2023-12-31'))
print("Exercise 8:")
print("Jan-Mar:\n", time_series['2023-01':'2023-03'])
print("Apr-Jun:\n", time_series['2023-04':'2023-06'])
print("Jul-Sep:\n", time_series['2023-07':'2023-09'])
print("Oct-Dec:\n", time_series['2023-10':'2023-12'])
print()

# Exercise 9
"""
Conversion dans les deux sens

NumPy → Pandas

On transforme un tableau brut (NumPy) en DataFrame.

Cela permet d'ajouter des noms de colonnes et de rendre le tableau plus lisible.

Exemple : de ["Alice", "HR"] ça devient une table avec colonne Name et Department.

Pandas → NumPy

On enlève les noms de colonnes et les étiquettes.

On récupère juste les données pures, sous forme simple.

C'est souvent utilisé pour envoyer les données à un modèle machine learning, car ces modèles acceptent des arrays NumPy.
"""

array_to_df = pd.DataFrame(np.random.rand(3, 3), columns=['A', 'B', 'C'])
df_to_array = array_to_df.values
print("Exercise 9:")
print("Array to DataFrame:\n", array_to_df)
print("DataFrame to Array:\n", df_to_array)
print()

# Exercise 10
x = np.arange(0, 10, 0.5)
y = np.random.rand(len(x))
plt.plot(x, y, marker='o')
plt.title("Exercise 10: Random Line Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
