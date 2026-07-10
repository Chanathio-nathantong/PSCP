""" Cyan's password generator """
name = input()
surname = input()
age = int(input())
if len(name) >= 5 and len(surname) >= 5:
    first = name[:2]
    sur = surname[-1]
    ag = str(age)[-1]
    PW = f"{first}{sur}{ag}"
    print(PW)
else:
    first = name[0]
    sur = surname[-1]
    PW = f"{first}{age}{sur}"
    print(PW)
