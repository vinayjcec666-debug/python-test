a = int(input("Enter a number: "))

# Find how many odd numbers to print
if a % 2 == 0:
    limit = a - 1    # if even, print one less
else:
    limit = a        # if odd, print all a

i = 1
count = 0

while count < limit:
    print(i)
    i = i + 2
    count = count + 1