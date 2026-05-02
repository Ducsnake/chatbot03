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
# Liệt kê n số nguyên tố đầu tiên
def ktra_lan_2(n):
    i=2
    count=0
    while count<n:
        if ktra_so_nt(i):
            print(f"{i}",end=" ")
            count+=1
        i+=1
k=int(input('Nhập số nguyên dương :'))
ktra_lan_2(k)