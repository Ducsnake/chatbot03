def tinh_luy_thua (a,n):
   if n==0:
       return 1
   elif n%2==0:
       return tinh_luy_thua(a*a, n/2)
   else:
        return a * tinh_luy_thua(a*a, (n-1)/2)

a = int(input("Nhap so a: "))
n = int(input("Nhap so n: "))
print(tinh_luy_thua(a, n))