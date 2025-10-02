#ex1
print("Hello world\n"*4+"I love python\n"*4)

#ex2
Month = int(input("Enter the month number (1-12): "))
if  Month in [3, 4, 5]:
    Season = "Spring"
elif  Month in [6, 7, 8]:
    Season = "Summer"
elif  Month in [9, 10, 11]:
    Season = "Fall"
elif  Month in [12, 1, 2]:
    Season = "Winter"
else:
    Season = None

if Season: 
    print(f"The season is {Season}.")
else: 
    print("Invalid month number. Please enter a number from 1 to 12.")