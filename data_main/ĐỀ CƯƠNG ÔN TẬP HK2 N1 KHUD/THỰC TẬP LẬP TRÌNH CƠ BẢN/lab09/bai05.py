from itertools import permutations

n = int(input("Nhập số tự nhiên n: "))

perm = permutations(range(1, n+1))

for i in list(perm):
    print(i)