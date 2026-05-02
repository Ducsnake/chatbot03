def max(a,b,c):
    m=a
    if m<b:m=b
    if m<c:m=c
    return m

a=float(input('Nhao so 1:'))
b=float(input('Nhao so 2:'))
c=float(input('Nhao so 3:'))
print('So lon nhat trong 3 so la:',max(a,b,c))