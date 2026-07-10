""" Distance 3D"""
import math
m1 = int(input())
m2 = int(input())
m1 = []
m2 = []
d = math.sqrt(((m1[0]-m2[0])**2)+((m1[1]-m2[1])**2)+((m1[2]-m2[2])**2))
print(f"{d:.2f}")
