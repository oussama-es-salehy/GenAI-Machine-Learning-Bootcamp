
MATRIX_STR = '''
7ii
Tsx
h%?
i #
sM 
$a 
#t%'''    

matrix = [list(row) for row in MATRIX_STR.strip().split('\n')]
print(matrix)

rows = len(matrix)
cols = len(matrix[0])

col_read = []
for c in range(cols):
    for r in range(rows):
        col_read.append(matrix[r][c])



import re
raw_message = "".join(col_read)

decoded_message = re.sub(r'(?<=\w)[^a-zA-Z]+(?=\w)', ' ', raw_message)

print(decoded_message)