def kiem_tra_so_nguyen_to(n):
    if n<0:
        return False
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
def chia_het_cho_7(n):
    if n%7==0:
        return True
def tong_so_le(a):
    c=[i for i in a if i%2!=0]
    return sum(c)
def kiem_tra_so_chinh_phuong(n):
    check=False
    for i in range(1, n + 1 ):
        if (i**2 == n):
            check=True
    if check==True:
        return True
    else:
        return False
        
 