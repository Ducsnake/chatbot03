def loai(n):
    a=''
    for i in n:
        if '0'<=i<='9' or 'A'<=i<='F':
            a+=i
    return a
def phanloai(a):
    if a.isnumeric()==True:
        b=list(a)
        if max(b)>'7':
            return 'Chuỗi trên biểu diễn hệ cơ số 10 '
        elif max(b)>'1':
            return 'Chuỗi trên biểu diễn hệ cơ số 8 '
        else:
            return 'Chuỗi trên biểu diễn hệ cơ số 2 '
    else:
        return 'Chuỗi trên biểu diễn hệ cơ số 16 '
def hcs2_hcs10(a):
    s=0
    b=len(a)-1
    for i in a:   
        a=int(i)*(2**(b))
        s+=a
        b-=1
        if b<0:
            break
    return s
def hcs8_hcs10(a):
    s=0
    b=len(a)-1
    for i in a:   
        a=int(i)*(8**(b))
        s+=a
        b-=1
        if b<0:
            break
    return s
def hcs16_hcs10(a):
    x=['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
    y=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    s=0
    b=len(a)-1
    for i in a:
        a=y[x.index(i)]*(16**(b))
        s+=a
        b-=1
        if b<0:
            break
    return s