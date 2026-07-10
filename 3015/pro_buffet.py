""" Pro Buffet"""
x = int(input())
y = int(input())
a = int(input())
z = int(input())
group = z // x
scrap = z % x
total_cost = ((group * y) + scrap) * a
print(total_cost)
