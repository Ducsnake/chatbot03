import math
def is_TamGiac(a,b,c):
    if a + b >= c and b + c >= a and a + c >= b:
        print("True")
    else:
        print("False")

def ChuViTamGiac(a,b,c):
    print("Chu vi Tam giac la: ",a+b+c)

def S_TamGiac(a,b,c):
    sinA = math.sqrt(1 - ((b*b+c*c-a*a)/(2*b*c))*((b*b+c*c-a*a)/(2*b*c)))
    print("Dien tich tam giac la: ",(b*c*sinA)/2)


