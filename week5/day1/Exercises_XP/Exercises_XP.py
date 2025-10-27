import numpy  as np

#ex1
array=np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(array)

#ex2
array2=np.array([3.14, 2.17, 0, 1, 2], dtype=int)
print(array2)
#ex3
array3=np.array([[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]])
print(array3)
#ex4
array4=np.array([[0.56, 0.85, 0.01, 0.42, 0.68],
       [0.22, 0.37, 0.73, 0.93, 0.39],
       [0.44, 0.03, 0.87, 0.02, 0.83],
       [0.78, 0.87, 0.98, 0.80, 0.46]])
print(array4)
#ex5
array5=np.array = np.array([[21,22,23,22,22],[20, 21, 22, 23, 24],[21,22,23,22,22]])
print(array5)

#ex6
array6 = np.arange(10)
reversed_arr = array6[::-1]
print(reversed_arr)

#ex7
array7=np.eye(4)
print(array7)

#ex8
print(np.sum(array))
print(np.average(array))

#ex9
arr = np.arange(1, 21)
matrix = arr.reshape(4, 5)

print(matrix)

#ex10

arr = np.arange(10)
odd_numbers = arr[arr % 2 != 0]

print(odd_numbers)


