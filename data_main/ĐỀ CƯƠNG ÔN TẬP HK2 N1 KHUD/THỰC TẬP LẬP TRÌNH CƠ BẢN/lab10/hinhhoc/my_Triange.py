import math
def is_TamGiac(a,b,c):
    if (a+b>c or a+c>b or b+c>c) and (a>0 and b>0 and c>0):
        return True
    else:
        return False
def Chuvitamgiac(a,b,c):
    p=a+b+c
    return p
def S_TamGiac(a,b,c):
    s=math.sqrt(Chuvitamgiac(a,b,c)/2*(Chuvitamgiac(a,b,c)/2-a)*(Chuvitamgiac(a,b,c)/2-b)*(Chuvitamgiac(a,b,c)/2-c))
    return s