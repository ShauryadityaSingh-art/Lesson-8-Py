n = int(input("Enter a number to keep as a Base: "))
power = int(input("Enter thr power: "))
num = 1

for i in range ( power):
    num = n*num
print(f"The number after Power calculation is = {num}" )

