def Ucln(a,b):
    for i in range(min(a,b),0,-1):
        if a%i==0 and b%i==0:
            return i
def Bcnn(a,b):
    for i in range(min(a,b),0,-1):
        if a%i==0 and b%i==0:
            x=int((a*b)/i)
            return x
def SumDivior(n):
    a=[]
    for i in range(1,n+1):
        if n%i==0:
            a.append(i)
    return sum(a)

                          

        