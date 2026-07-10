""" Elo rating system"""
ra = int(input())
rb = int(input())
string = input()
""" Calculate """
bet_ra = 1 / (1 + 10 ** ((rb - ra) / 400))
bet_rb = 1 / (1 + 10 ** ((ra - rb) / 400))
if string == "A":
    print(f"{bet_ra:.2f}")
else:
    print(f"{bet_rb:.2f}")
