""" Safe Password """
name = input()
num = int(input())
if name == "H" and num == 4567:
    print("safe unlocked")
elif name == "H" and num != 4567:
    print("safe locked - change digit")
elif name != "H" and num == 4567:
    print("safe locked - change char")
else:
    print("safe locked")
