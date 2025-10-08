data = []

for _ in range(5):
    name, age, score = input("Enter Name, Age, Score (comma separated): ").split(",")
    data.append((name.strip(), age.strip(), score.strip()))

data.sort(key=lambda x: (x[0], int(x[1]), int(x[2])))

print(data)
