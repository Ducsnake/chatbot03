import random

n = int(input("Nhập số tự nhiên n: "))
m = n

A = list(range(1, n+1))
result = []

for i in range(n):
    j = random.randint(0, n-i-1)
    result.append(A[j])
    A.pop(j)

print("Hoán vị ngẫu nhiên của các số từ 1 đến", n, "là:", result)