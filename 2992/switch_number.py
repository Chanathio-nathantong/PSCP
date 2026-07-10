""" Switch Number """
num = int(input())
xor = input()
NUM1 = str(num)
num2 = NUM1[::-1]
num2 = int(num2)
if 10 <= num <= 99:
    if xor == "+":
        cal = num + num2
        print(f"{num} + {num2} = {cal}")
    elif xor == "*":
        cal = num *  num2
        print(f"{num} * {num2} = {cal}")
else:
    print("Error")
