""" Rabbit """
x, y, z = map(int, input().split())
price = int(input())
area = ((x+y)*2) * z
cost = area * price
print(area)
print(cost)
