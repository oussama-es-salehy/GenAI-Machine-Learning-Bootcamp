#ex1
rows = 3
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * i)

rows = 5
for i in range(1, rows + 1):
    print("*" * i)
for i in range(rows, 0, -1):
    print(" " * (rows - i) + "*" * i)


#ex2
my_list = [2, 12, 24, 354, 233]
for i in range(len(my_list) - 1):
    minimum = i
    for j in range( i + 1, len(my_list)):
        if(my_list[j] < my_list[minimum]):
            minimum = j
        if(minimum != i):
            my_list[i], my_list[minimum] = my_list[minimum], my_list[i]
print(my_list)