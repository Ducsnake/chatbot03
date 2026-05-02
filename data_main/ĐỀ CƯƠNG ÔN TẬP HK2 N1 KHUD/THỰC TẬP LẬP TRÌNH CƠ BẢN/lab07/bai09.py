import math
def ktra_so_nt(n):
    if n<2:
        return False
    bound=int(math.sqrt(n))
    i=2
    while i<= bound:
        if n%i==0:
            return False
        i+=1
    return True
k = int(input("Nhap so tu nhien : "))
A = set()
B = set()
for i in range(2, k+1):
    if ktra_so_nt(i) and k % i == 0:
        A.add(i)
    elif ktra_so_nt(i) and i < k:
        B.add(i)
print("Tap hop A:", A)
print("Tap hop B:", B)