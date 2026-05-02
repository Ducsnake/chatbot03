def nhiphan(n):
    a=[]
    while n>0:
        du=int(n%2)
        a.append(du)
        n=(n-du)/2
    kq=''
    a.reverse()
    for i in a:
        kq+=str(i)
    return kq
def batphan(n):
    a=[]
    while n>0:
        du=int(n%8)
        a.append(du)
        n=(n-du)/8
    kq=''
    a.reverse()
    for i in a:
        kq+=str(i)
    return kq
def thaplucphan(n):
    a=[]
    while n>0:
        du=int(n%16)
        if du<10:
            a.append(du)
        elif du==10:
            a.append('A')
        elif du==11:
            a.append('B')
        elif du==12:
            a.append('C')
        elif du==13:
            a.append('D')
        elif du==14:
            a.append('E')
        elif du==15:
            a.append('F')
        n=(n-du)/16
    kq=''
    a.reverse()
    for i in a:
        kq+=str(i)
    return kq