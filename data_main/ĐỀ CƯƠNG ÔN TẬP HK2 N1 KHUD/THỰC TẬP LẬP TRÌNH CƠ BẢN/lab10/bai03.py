import modulesohoc
a=int(input("nhập số thứ nhất = "))
b=int(input("nhập số thứ hai = "))
n=int(input("nhập số cần tính tổng các ước = "))
print("ước chung lớn nhất của hai số a, b là ",modulesohoc.ucln(a,b))
print("bội chung nhỏ nhất của hai số a, b là ",modulesohoc.bcnn(a,b))
print("tổng các ước của",n,"là : ",modulesohoc.SumDivisor(n))