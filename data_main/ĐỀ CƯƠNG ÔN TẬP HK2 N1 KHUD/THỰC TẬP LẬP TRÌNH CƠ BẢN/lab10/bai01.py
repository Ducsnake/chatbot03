import modulebai1
a=int(input("nhập cạnh thứ 1 = "))
b=int(input("nhập cạnh thứ 2 = "))
c=int(input("nhập cạnh thứ 3 = "))
if modulebai1.is_TamGiac(a, b, c):
    print("tạo thành tam giác")
else:
    print("không tạo thành tam giác")
print("chu vi của tam giác là : ", modulebai1.ChuviTamGiac(a, b, c))
print("diện tích tam giác là : ",modulebai1.S_TamGiac(a, b, c))