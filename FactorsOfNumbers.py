no = int(input("Enter a number: "))

for i in range(1, no + 1):
    if no % i == 0:
        print(i)
        