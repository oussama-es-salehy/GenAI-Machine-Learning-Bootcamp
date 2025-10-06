import random

list_of_numbers = [random.randint(0, 10000) for _ in range(20000)]
target_number = 3728

seen = set()
pairs = set()

for num in list_of_numbers:
    complement = target_number - num
    if complement in seen:
        pairs.add(tuple(sorted((num, complement))))
    seen.add(num)

for a, b in pairs:
    print(a, "and", b, "sum to", target_number)

